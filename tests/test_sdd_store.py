"""Exercise record reuse, drift, revisions, and conservative invalidation."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('sdd_store', Path(__file__).resolve().parents[1] / 'scripts/sdd_store.py')
store = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(store)


class StoreTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'src').mkdir()
        (self.root / 'src/a.py').write_text('x = 1\n')
        (self.root / 'sdd-docs/tests').mkdir(parents=True)
        (self.root / 'sdd-docs/tests/result.md').write_text('The check passed.\n')
        self.db = {'schemaVersion': 1, 'includes': ['src'], 'records': [],
                   'baselines': [{'change': 'initial', 'files': store.inventory(self.root, ['src'])}]}

    def record(self, rid='R', deps=(), complete=True):
        return dict(id=rid, kind='outcome', stage='sdd-test', artifact='sdd-docs/tests/result.md',
                    inputs=['src/a.py'], dependsOn=list(deps), dependencyComplete=complete,
                    status='complete', summary='The check passed.', assumedRequirements=[],
                    suppliedRequirements=[], gaps=[], next='sdd-review')

    def test_unchanged_then_modified_input_and_transitive_consumers(self):
        store.add(self.root, self.db, self.record())
        store.add(self.root, self.db, self.record('T', ['R']))
        self.assertEqual(store.inspect(self.root, self.db)['stale'], [])
        (self.root / 'src/a.py').write_text('x = 2\n')
        self.assertEqual(store.inspect(self.root, self.db)['stale'], ['R', 'T'])

    def test_added_and_removed_files_with_incomplete_coverage(self):
        store.add(self.root, self.db, self.record(complete=False))
        (self.root / 'src/b.py').write_text('new')
        self.assertIn('src/b.py', store.inspect(self.root, self.db)['drift'])
        self.assertEqual(store.inspect(self.root, self.db)['stale'], ['R'])
        (self.root / 'src/a.py').unlink()
        self.assertIn('src/a.py', store.inspect(self.root, self.db)['drift'])

    def test_revised_requirement_invalidates_consumer_without_code_change(self):
        store.add(self.root, self.db, self.record())
        store.add(self.root, self.db, self.record('T', ['R']))
        store.add(self.root, self.db, self.record())
        self.assertEqual(store.inspect(self.root, self.db)['stale'], ['T'])
        self.assertEqual(len(self.db['records']), 3)

    def test_baseline_cannot_refresh_invalidated_evidence(self):
        path = self.root / 'sdd-docs/database/project.json'
        store.add(self.root, self.db, self.record(complete=False))
        change = self.record('C'); change['kind'] = 'change'
        store.add(self.root, self.db, change)
        (self.root / 'src/new.py').write_text('new')
        store.save(path, self.db)
        self.assertEqual(store.main(['--project', str(self.root), 'baseline', '--change', 'C']), 0)
        db = json.loads(path.read_text())
        self.assertIn('R', store.inspect(self.root, db)['stale'])
        store.add(self.root, db, self.record(complete=False))
        self.assertNotIn('R', store.inspect(self.root, db)['stale'])

    def test_missing_artifacts_unknown_edges_cycles_and_escape_rejected(self):
        for update in [dict(artifact='missing'), dict(dependsOn=['absent']),
                       dict(inputs=['../escape']), dict(dependsOn=['R'])]:
            rec = self.record(); rec.update(update)
            with self.assertRaises(ValueError): store.add(self.root, self.db, rec)
        store.add(self.root, self.db, self.record())
        store.add(self.root, self.db, self.record('T', ['R']))
        with self.assertRaises(ValueError): store.add(self.root, self.db, self.record('R', ['T']))

    def test_artifact_and_checker_changes_stale_evidence(self):
        (self.root / 'checker.py').write_text('check v1')
        rec = self.record(); rec['inputs'].append('checker.py')
        store.add(self.root, self.db, rec)
        (self.root / 'checker.py').write_text('check v2')
        self.assertEqual(store.inspect(self.root, self.db)['stale'], ['R'])
        store.add(self.root, self.db, rec)
        (self.root / 'sdd-docs/tests/result.md').write_text('Changed result.')
        self.assertEqual(store.inspect(self.root, self.db)['stale'], ['R'])

    def test_symlink_and_missing_inventory_root(self):
        (self.root / 'src/link').symlink_to('/tmp')
        with self.assertRaises(ValueError): store.inventory(self.root, ['src'])

    def test_cli_round_trip_preserves_history(self):
        args = ['--project', str(self.root)]
        self.assertEqual(store.main(args + ['init', '--include', 'src']), 0)
        record = self.root / 'record.json'; record.write_text(json.dumps(self.record()))
        self.assertEqual(store.main(args + ['record', str(record)]), 0)
        self.assertEqual(store.main(args + ['status']), 0)
        self.assertEqual(store.main(args + ['query', 'R']), 0)
        (self.root / 'src/a.py').write_text('changed')
        self.assertEqual(store.main(args + ['status']), 1)


class RequirementGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        store.subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        (self.root / 'spec.md').write_text('Old requirements')
        (self.root / 'code.py').write_text('old code')
        (self.root / 'other.md').write_text('old document')
        store.requirement_gate(self.root, 'begin', 'C', ['spec.md'])

    def specify(self):
        (self.root / 'spec.md').write_text('Revised requirements')
        store.requirement_gate(self.root, 'spec-ready', 'C')

    def validate(self, **changes):
        (self.root / 'evidence.md').write_text('Explicit whole-set argument with required inputs.')
        receipt = dict(result='consistent', scope='complete-revised-set',
                       specHashes={'spec.md': store.digest(self.root / 'spec.md')},
                       method='Documentary argument', evidence=['evidence.md'], blockingGaps=[])
        receipt.update(changes)
        (self.root / 'receipt.json').write_text(json.dumps(receipt))
        return store.requirement_gate(self.root, 'validate', 'C', receipt='receipt.json')

    def test_unchanged_specification_blocks(self):
        with self.assertRaises(ValueError):
            store.requirement_gate(self.root, 'spec-ready', 'C')

    def test_code_and_other_document_changes_before_specification_block(self):
        for name in ['code.py', 'other.md', 'new.md']:
            with self.subTest(name=name):
                p = self.root / name
                old = p.read_text() if p.exists() else None
                p.write_text('premature change')
                (self.root / 'spec.md').write_text('Revised requirements')
                with self.assertRaises(ValueError):
                    store.requirement_gate(self.root, 'spec-ready', 'C')
                if old is None: p.unlink()
                else: p.write_text(old)

    def test_consistency_required_and_unsuccessful_results_block(self):
        self.specify()
        with self.assertRaises(ValueError): store.requirement_gate(self.root, 'check', 'C')
        for result in ['inconclusive', 'failed', 'blocked']:
            with self.subTest(result=result), self.assertRaises(ValueError):
                self.validate(result=result)
        with self.assertRaises(ValueError): self.validate(blockingGaps=['unresolved clause'])
        with self.assertRaises(ValueError): self.validate(scope='changed-clauses-only')
        with self.assertRaises(ValueError): self.validate(evidence=['missing'])

    def test_validated_specification_permits_work_but_revision_blocks(self):
        self.specify(); self.validate()
        (self.root / 'code.py').write_text('new code')
        self.assertEqual(store.requirement_gate(self.root, 'check', 'C')['state'], 'validated')
        (self.root / 'spec.md').write_text('Another requirement revision')
        with self.assertRaises(ValueError): store.requirement_gate(self.root, 'check', 'C')

    def test_changed_evidence_blocks_and_gate_history_cannot_be_overwritten(self):
        self.specify(); self.validate()
        (self.root / 'evidence.md').write_text('changed argument')
        with self.assertRaises(ValueError): store.requirement_gate(self.root, 'check', 'C')
        with self.assertRaises(ValueError):
            store.requirement_gate(self.root, 'begin', 'C', ['spec.md'])

    def test_preexisting_unrelated_changes_are_retained(self):
        (self.root / 'code.py').write_text('unrelated edit')
        store.requirement_gate(self.root, 'begin', 'D', ['spec.md'])
        (self.root / 'spec.md').write_text('Revised requirements')
        self.assertEqual(store.requirement_gate(self.root, 'spec-ready', 'D')['state'], 'specified')

    def test_sdd_document_changes_and_deletions_are_not_excluded(self):
        (self.root / 'sdd-docs/plans').mkdir(parents=True)
        (self.root / 'sdd-docs/plans/task.md').write_text('premature plan')
        (self.root / 'spec.md').write_text('Revised requirements')
        with self.assertRaises(ValueError): store.requirement_gate(self.root, 'spec-ready', 'C')
        (self.root / 'sdd-docs/plans/task.md').unlink()
        (self.root / 'other.md').unlink()
        with self.assertRaises(ValueError): store.requirement_gate(self.root, 'spec-ready', 'C')


    def test_design_or_code_before_validation_blocks(self):
        self.specify()
        (self.root / 'code.py').write_text('premature implementation')
        with self.assertRaises(ValueError): self.validate()
