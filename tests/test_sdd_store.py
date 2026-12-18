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
