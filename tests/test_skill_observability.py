"""Finite conformance evidence for OBS-01..11/TF-01..04; not a refinement proof.

DirectedMultigraph-source/target: exact edge identities and endpoint membership.
sequence-concatenation: event append preserves record order and repeated attempts.
Other assertions test engineering contracts, not additional catalog laws.
"""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import assurance as A
import skill_observability as O
import skill_observability_capture as C
import skill_observability_archify as R

SKILL = 'ai/skills/mathematical-tests/SKILL.md'


class ObservabilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name); self.task = self.base / 'task'; self.task.mkdir()
        (self.task / 'spec.md').write_text('R1: fixture requirement; no universal software claim.\n')
        (self.task / 'checker.py').write_text("print('fixture checked')\n")
        self.ledger = self.task / 'ledger.json'
        self.doc = {'schemaVersion': 1, 'name': 'telemetry fixture', 'dependencyGraphComplete': False, 'decisions': [],
                    'artifacts': [{'id': 'spec', 'path': 'spec.md', 'role': 'requirement'},
                                  {'id': 'checker', 'path': 'checker.py', 'role': 'checker'}],
                    'requirements': [{'id': 'R1', 'statement': 'record selected check', 'origin': 'proposal',
                                      'source': 'spec', 'locator': 'R1', 'validation': {'status': 'accepted',
                                      'reviewer': 'fixture author', 'rationale': 'mechanics only; not independent'}}],
                    'obligations': [{'id': 'O1', 'statement': 'fixture execution', 'requirements': ['R1'],
                                     'artifacts': ['spec', 'checker'], 'dependsOn': [], 'assumptions': [],
                                     'catalog': [{'id': 'urn:csabs:concept/Sequence', 'mapping': {
                                         k: 'Fixture mechanism only; semantic conformance not asserted.' for k in A.MAPPING}}],
                                     'evidenceRequired': ['test'], 'checks': [{'id': 'check', 'kind': 'test',
                                         'scope': 'finite fixture', 'argv': [sys.executable, 'checker.py']}]}]}
        self.save()
        # Unit fixtures isolate metadata behavior, not catalog retrieval or mathematics.
        mock = patch.object(A, 'catalog_record', side_effect=lambda i: {'id': i, 'dependsOn': []})
        mock.start(); self.addCleanup(mock.stop)

    def save(self):
        self.ledger.write_text(json.dumps(self.doc))

    def hashes(self):
        return {str(p.relative_to(self.task)): A.file_hash(p) for p in self.task.rglob('*') if p.is_file()}

    def authoring_map(self):
        (self.task / 'functions.py').write_text('def inc(n):\n    return n + 1\n')
        (self.task / 'test_functions.py').write_text('class Arithmetic:\n    def test_inc(self):\n        assert True\n')
        entities = []
        for ident, kind, path, symbol in [('inc', 'function', 'functions.py', 'inc'),
                                         ('test-inc', 'test', 'test_functions.py', 'Arithmetic.test_inc')]:
            entities.append({'id': ident, 'kind': kind, 'symbol': symbol,
                'source': {'path': path, 'sha256': A.file_hash(self.task / path)},
                'origin': 'agent-declared', 'rationale': 'Finite traceability fixture only',
                'requirements': ['R1'], 'testsFunctions': ['inc'] if kind == 'test' else [],
                'catalog': [{'id': 'urn:csabs:concept/DirectedMultigraph', 'rationale': 'Typed endpoint identity',
                             'mapping': {k: 'Metadata fixture; not arithmetic conformance' for k in A.MAPPING}}]})
        doc = {'schemaVersion': 1, 'entities': entities}
        O.write(self.task / 'observability-map.json', doc)
        return doc

    def test_authoring_typed_links_and_no_inherited_test_requirements(self):
        """AU01..04 / DirectedMultigraph endpoints: test mappings are independent of function mappings."""
        doc = self.authoring_map(); doc['entities'][1]['requirements'] = []
        O.write(self.task / 'observability-map.json', doc)
        with patch.object(A, 'catalog_record', return_value={'id': 'urn:csabs:concept/DirectedMultigraph', 'type': 'Concept', 'shortForm': 'DirectedMultigraph'}):
            before = self.hashes(); snapshot = O.collect(self.task)
        self.assertEqual(before, self.hashes())
        O.validate_snapshot(snapshot)
        self.assertEqual(snapshot['functions'][0]['source']['startLine'], 1)
        self.assertEqual(snapshot['tests'][0]['symbol'], 'Arithmetic.test_inc')
        definition = O.ROOT / 'concepts/DirectedMultigraph.md'
        self.assertEqual(snapshot['concepts'][0]['source']['absolutePath'], str(definition))
        self.assertEqual(snapshot['concepts'][0]['source']['sha256'], A.file_hash(definition))
        self.assertEqual(snapshot['concepts'][0]['source']['status'], 'available')
        self.assertTrue(any(e['from'] == 'inc' and e['relation'] == 'implements' for e in snapshot['authoringLinks']))
        self.assertFalse(any(e['from'] == 'test-inc' and e['toSection'] == 'requirements' for e in snapshot['authoringLinks']))
        self.assertTrue(any(e['relation'] == 'tests-function' for e in snapshot['authoringLinks']))
        linked = O.page(snapshot, 'authoringLinks', related='functions:inc', max_chars=12000)
        self.assertTrue(any(e['from'] == 'test-inc' for e in linked['records']))
        self.assertFalse(O.page(snapshot, 'authoringLinks', related='tests:inc')['records'])
        self.assertEqual(len([e for e in snapshot['authoringLinks'] if e['relation'] == 'uses-concept']), 2)
        self.assertEqual(snapshot['assurance']['result'], A.assess(self.doc, self.task, self.ledger))

    def test_authoring_stale_missing_unpinned_and_ambiguous_symbols(self):
        """AU freshness is byte/location evidence, never proof of concept consultation."""
        self.authoring_map()
        with (self.task / 'functions.py').open('a') as out: out.write('\n# changed\n')
        (self.task / 'test_functions.py').unlink()
        snapshot = O.collect(self.task)
        self.assertEqual(snapshot['functions'][0]['status'], 'stale')
        self.assertEqual(snapshot['tests'][0]['status'], 'unavailable')
        self.assertTrue(snapshot['authoringLinks'])  # retain declared, visibly stale links
        doc = self.authoring_map(); doc['entities'][0]['source'].pop('sha256')
        O.write(self.task / 'observability-map.json', doc)
        self.assertEqual(O.collect(self.task)['functions'][0]['status'], 'unpinned')
        (self.task / 'functions.py').write_text('def inc(n): return n\ndef inc(n): return n+1\n')
        self.assertIn('ambiguous', O.collect(self.task)['functions'][0]['source']['error'])

    def test_authoring_malformed_paths_and_conflicts_preserve_admission(self):
        """AU malformed declarations cannot change runner authority or escape declared roots."""
        expected = A.assess(self.doc, self.task, self.ledger)
        for mutation in ('escape', 'conflict', 'bad-mapping'):
            doc = self.authoring_map()
            if mutation == 'escape': doc['entities'][0]['source']['path'] = '../secret.py'
            if mutation == 'conflict': doc['requirements'] = [{'id': 'R1', 'statement': 'changed', 'source': 'x', 'locator': 'x'}]
            if mutation == 'bad-mapping': doc['entities'][0]['catalog'][0].pop('mapping')
            O.write(self.task / 'observability-map.json', doc)
            snapshot = O.collect(self.task)
            self.assertEqual(snapshot['authoring']['state'], 'error')
            self.assertEqual(snapshot['functions'], [])
            self.assertEqual(snapshot['assurance']['result'], expected)

    def test_authoring_ledger_free_and_legacy_consumers(self):
        """AU independent requirements and version-1 optional extension compatibility."""
        doc = self.authoring_map(); self.ledger.unlink()
        doc['requirements'] = [{'id': 'R1', 'statement': 'Fixture direct requirement', 'source': 'spec.md', 'locator': 'R1'}]
        O.write(self.task / 'observability-map.json', doc)
        snapshot = O.collect(self.task)
        self.assertEqual(snapshot['assurance']['state'], 'ledger-free')
        self.assertEqual(snapshot['requirements'][0]['id'], 'R1')
        self.assertEqual(len(O.page(snapshot, 'functions')['records']), 1)
        for section in ('functions', 'tests', 'concepts', 'authoringLinks'): snapshot.pop(section)
        snapshot.pop('authoring')
        self.assertEqual(O.validate_snapshot(snapshot)['functions'], [])
        O.navigate(snapshot, self.base / 'legacy.html')

    def test_authoring_parallel_links_broken_endpoints_and_catalog_failure(self):
        """DirectedMultigraph: preserve parallel identities; invalid references are explicit gaps."""
        doc = self.authoring_map(); doc['entities'][0]['requirements'] = ['R1', 'R1', 'missing', 'other']
        O.write(self.task / 'observability-map.json', doc)
        with patch.object(A, 'catalog_record', side_effect=ValueError('unavailable catalog fixture')):
            snapshot = O.collect(self.task)
        O.validate_snapshot(snapshot)
        edges = [e for e in snapshot['authoringLinks'] if e['from'] == 'inc' and e['relation'] == 'implements']
        self.assertEqual(len(edges), 2); self.assertNotEqual(edges[0]['id'], edges[1]['id'])
        self.assertEqual(snapshot['concepts'][0]['status'], 'unavailable')
        self.assertEqual(len({r['id'] for r in snapshot['gaps']}), len(snapshot['gaps']))

    def test_authoring_ranges_and_root_validation(self):
        """AU language-neutral ranges: defined bounds and explicit root, with no code execution."""
        doc = self.authoring_map(); doc['entities'][0]['source'] = {'path': 'sample.lean', 'startLine': 1, 'endLine': 1}
        (self.task / 'sample.lean').write_text('def value := 1\n')
        O.write(self.task / 'observability-map.json', doc)
        snapshot = O.collect(self.task)
        self.assertEqual(snapshot['functions'][0]['status'], 'unpinned')
        doc['entities'][0]['source']['endLine'] = 2
        O.write(self.task / 'observability-map.json', doc)
        self.assertEqual(O.collect(self.task)['functions'][0]['status'], 'unavailable')

    def test_snapshot_read_only_status_equality_and_repeat(self):
        """OBS01/03: collect never executes; raw authority/status/kind/scope preserved."""
        A.run_check(self.doc, self.task, self.ledger, 'O1', 'check')
        before = self.hashes()
        with patch.object(A, 'run_check', side_effect=AssertionError('export executed a task')):
            first = O.export(self.task, self.base / 'one.json')
            second = O.export(self.task, self.base / 'two.json')
        self.assertEqual(self.hashes(), before)
        self.assertEqual(first['assurance']['result'], A.assess(self.doc, self.task, self.ledger))
        for d in (first, second):
            del d['createdAt']; del d['collectionSeconds']
        self.assertEqual(first, second)
        self.assertEqual(first['checks'][0]['status'], 'passed')
        self.assertEqual(first['capture']['state'], 'unavailable')

    def test_no_ledger_missing_malformed_blocked_and_tooling_error(self):
        """OBS01: distinguish absent/missing/invalid/gate/tooling states."""
        self.ledger.unlink()
        self.assertEqual(O.collect(self.task)['assurance']['state'], 'ledger-free')
        self.assertEqual(O.collect(self.task, self.ledger)['assurance']['state'], 'missing-ledger')
        self.ledger.write_text('{partial')
        self.assertEqual(O.collect(self.task)['assurance']['state'], 'malformed-ledger')
        self.save()
        self.assertFalse(O.collect(self.task)['assurance']['result']['admitted'])
        with patch.object(A, 'assess', side_effect=OSError('checker unavailable')):
            self.assertEqual(O.collect(self.task)['assurance']['state'], 'tooling-error')
        self.doc['obligations'][0]['requirements'] = ['unknown']; self.save()
        d = O.collect(self.task)
        self.assertEqual(d['assurance']['state'], 'malformed-ledger')
        self.assertTrue(any(g['id'] == 'ledger-invalid' and g['question'] for g in d['gaps']))

    def test_expected_multigraph_and_drift(self):
        """OBS02; DirectedMultigraph identities, parallel endpoints and total source/target."""
        skills, edges, sources = O.routing(ROOT)
        contract = O.read(ROOT / 'ai/skill-consistency/contract.json')
        self.assertEqual([s['id'] for s in skills], contract['skills'])
        self.assertEqual(len(edges), len(contract['handoffs']))
        self.assertEqual(len({e['id'] for e in edges}), len(edges))
        self.assertLess(len({(e['from'], e['to']) for e in edges}), len(edges))
        self.assertEqual([{k: e[k] for k in ('from', 'to', 'artifact', 'clause')} for e in edges], contract['handoffs'])
        ids = {s['id'] for s in skills}
        self.assertTrue(all(e['from'] in ids and e['to'] in ids and e['origin'] == 'expected' for e in edges))
        self.assertTrue(all('headSha256' in s for s in sources))
        fake = self.base / 'repo'; (fake / 'ai/skill-consistency').mkdir(parents=True)
        contract['sourceHashes'] = {'source.md': '0' * 64}; (fake / 'source.md').write_text('changed')
        O.write(fake / 'ai/skill-consistency/contract.json', contract)
        self.assertTrue(O.routing(fake)[2][0]['drift'])

    def test_structured_staleness_and_conservative_inputs(self):
        """OBS04: contract, environment, inventory, source, executable diagnostics; no gate weakening."""
        A.run_check(self.doc, self.task, self.ledger, 'O1', 'check')
        for name in ('spec.md', 'new.cfg'):
            path = self.task / name; prior = path.read_bytes() if path.exists() else None
            path.write_text('changed')
            d = O.collect(self.task); self.assertEqual(d['checks'][0]['status'], 'stale')
            fields = [r['field'] for r in d['checks'][0]['differences']]
            self.assertTrue(any('/inputs/' in f for f in fields), fields)
            path.write_bytes(prior) if prior is not None else path.unlink()
        self.doc['decisions'] = ['review pending']; self.save()
        self.assertTrue(any('/inputs/contract' == r['field'] for r in O.collect(self.task)['checks'][0]['differences']))
        self.doc['decisions'] = []; self.save()
        actual = A.executable([sys.executable], self.task)
        with patch.object(A, 'executable', return_value={**actual, 'sha256': 'changed'}):
            d = O.collect(self.task)
            self.assertTrue(any(r['field'] == '/executable/sha256' for r in d['checks'][0]['differences']))
        with patch.object(A, 'snapshot', side_effect=ValueError('unmodeled environment')):
            self.assertEqual(O.collect(self.task)['assurance']['state'], 'tooling-error')
        # Existing authority conservatively includes all obligations when incomplete.
        second = copy.deepcopy(self.doc['obligations'][0]); second['id'] = 'O2'
        second['artifacts'] = ['spec']; self.doc['obligations'].append(second); self.save()
        A.run_check(self.doc, self.task, self.ledger, 'O1', 'check')
        self.doc['obligations'][1]['statement'] += ' revised'; self.save()
        self.assertEqual(O.collect(self.task)['checks'][0]['status'], 'stale')

    def test_atomic_pagination_cursor_and_budget(self):
        """TF02/Sequence: concatenate pages to original order, no clipped records."""
        d = O.collect(self.task); cursor = None; rows = []
        while True:
            page = O.page(d, 'handoffs', limit=3, max_chars=9000, cursor=cursor)
            rows.extend(page['records']); cursor = page['nextCursor']
            if not cursor: break
        self.assertEqual(rows, d['handoffs'])
        d['gaps'] = [{'id': 'big', 'question': 'x' * 10000}]
        page = O.page(d, 'gaps', max_chars=1000)
        self.assertTrue(page['needsLargerBudget']); self.assertFalse(page['records'])
        full = O.page(d, 'gaps', max_chars=page['requiredChars'])
        self.assertEqual(full['records'], d['gaps'])
        self.assertEqual(O.page(d, 'gaps', ident='absent')['total'], 0)
        cursor = O.page(d, 'handoffs', limit=1)['nextCursor']; d['gaps'][0]['question'] += 'changed'
        with self.assertRaises(ValueError): O.page(d, 'handoffs', cursor=cursor)

    def test_declared_nested_partial_and_malformed_events(self):
        """OBS05/07; Sequence concatenation: preserve entered order, repeats and unknown duration."""
        parent = C.declare(self.task, SKILL, 'enter')
        child = C.declare(self.task, SKILL, 'enter', run_id=parent['runId'], parent=parent['spanId'])
        C.declare(self.task, SKILL, 'exit', outcome='skipped', reason='fixture intentionally skips',
                  run_id=child['runId'], span_id=child['spanId'], parent=parent['spanId'])
        d = O.collect(self.task)
        self.assertEqual([s['status'] for s in d['spans']], ['incomplete', 'skipped'])
        self.assertTrue(all(s['expectedSkill'] == 'mathematical-tests' for s in d['spans']))
        self.assertTrue(all(s['expectedHandoffs'] for s in d['spans']))
        self.assertTrue(all(s['durationSeconds'] is None and s['origin'] == 'agent-declared' for s in d['spans']))
        self.assertEqual([e['id'] for e in d['events'][:2]], [parent['event'], child['event']])
        with self.assertRaises(ValueError): C.declare(self.task, SKILL, 'note', outcome='blocked')
        path = C.directory(self.task) / 'events.jsonl'
        with path.open('a') as stream: stream.write('{"schemaVersion":99}\n{partial\n')
        d = O.collect(self.task); self.assertEqual(d['capture']['state'], 'partial')
        self.assertEqual(len(d['events']), 3)
        self.assertEqual(len([g for g in d['gaps'] if g['id'].startswith('event-line:')]), 2)
        row = C.make_event(self.task, SKILL, 'note', 'completed', origin='reconstructed')
        self.assertEqual(C.validate_event(row)['origin'], 'reconstructed')
        self.assertEqual(C.spans([row]), [])

    def test_pass_fail_pass_archive_and_latest_authority(self):
        """OBS06/08: actual runner receipts, retry identities and supersession retain order."""
        attempts = []
        for source, expected in [("print('pass')", 0), ("raise SystemExit(3)", 1), ("print('recover')", 0)]:
            (self.task / 'checker.py').write_text(source)
            result, code = C.execute(self.ledger, 'O1', 'check'); attempts.append(result['attemptId'])
            self.assertEqual(code, expected); self.assertEqual(result['telemetryErrors'], [])
            self.assertEqual(A.assess(self.doc, self.task, self.ledger)['admitted'], expected == 0)
        d = O.collect(self.task)
        self.assertEqual([r['id'] for r in d['attempts']], attempts)
        self.assertEqual([r['supersedes'] for r in d['attempts']], [None, attempts[0], attempts[1]])
        self.assertEqual(len(d['events']), 6); self.assertEqual(len(d['spans']), 3)
        self.assertTrue(all(s['durationSeconds'] >= 0 for s in d['spans']))
        self.assertEqual([s['status'] for s in d['spans']], ['passed', 'failed', 'passed'])
        self.assertEqual(len(d['bodies']), 3)  # current receipt reused rather than duplicated
        self.assertEqual(d['checks'][0]['status'], 'passed')

    def test_telemetry_failure_preserves_check_outcome_and_large_log_summary(self):
        """OBS06/TF01/03: failed telemetry cannot convert a check result; output retained once."""
        (self.task / 'checker.py').write_text("print('x' * 100000)")
        with patch.object(C, 'append_unlocked', side_effect=OSError('telemetry disk full')):
            result, code = C.execute(self.ledger, 'O1', 'check')
        self.assertEqual(code, 0); self.assertEqual(result['outcome'], 'passed')
        self.assertTrue(result['telemetryErrors']); self.assertLess(len(json.dumps(result)), 1500)
        receipt = O.read(result['receipt']); self.assertGreater(len(receipt['output']), 100000)
        compact = A.compact_result(receipt, self.ledger)
        self.assertLess(len(json.dumps(compact)), 1000); self.assertNotIn('output', compact)
        summary = O.summary(O.collect(self.task)); self.assertLess(len(json.dumps(summary)), 1500)
        self.assertEqual(summary['checks']['passed'], 1)

    def test_traceability_and_review_limits(self):
        """OBS09: broken refs/orphans are questions; validation and identity copied, not upgraded."""
        doc = copy.deepcopy(self.doc); doc['requirements'].append({**doc['requirements'][0], 'id': 'R2'})
        doc['obligations'][0]['artifacts'].append('missing')
        doc['artifacts'].append({'id': 'unused', 'path': 'x', 'role': 'checker'})
        rows, gaps = O.traceability(doc)
        self.assertTrue(any(g['id'] == 'orphan:R2' for g in gaps))
        self.assertTrue(any(g['id'] == 'unlinked:unused' for g in gaps))
        self.assertEqual(rows[0]['validation'], doc['requirements'][0]['validation'])
        self.assertNotIn('independent', rows[0])

    def test_schema_output_paths_and_offline_navigator(self):
        """OBS01/03/10: no renderer needed; embedded source text cannot inject script markup."""
        d = O.collect(self.task)
        for value in ({}, {**d, 'schemaVersion': 99}, {**d, 'skills': 'bad'}):
            with self.assertRaises(ValueError): O.validate_snapshot(value)
        with self.assertRaises(ValueError): O.export(self.task, self.task / 'out.json')
        d['gaps'] = [{'id': 'html', 'question': '</script><script>alert(1)</script>'}]
        html = self.base / 'view.html'; O.navigate(d, html)
        self.assertNotIn('</script><script>alert(1)', html.read_text())
        self.assertNotIn('https://', html.read_text())
        with self.assertRaises(ValueError): O.navigate(d, html)
        d['handoffs'][0]['from'] = 'unknown'
        with self.assertRaises(ValueError): O.validate_snapshot(d)

    def test_summary_cli_compatibility_and_error_codes(self):
        """TF04: presentation cannot alter legacy JSON, gate codes or receipt output."""
        from contextlib import redirect_stdout, redirect_stderr
        import io
        for mode in ('missing', 'passed', 'stale', 'failed', 'tooling'):
            if mode == 'passed': A.run_check(self.doc, self.task, self.ledger, 'O1', 'check')
            if mode == 'stale': (self.task / 'spec.md').write_text('changed')
            if mode == 'failed':
                (self.task / 'checker.py').write_text('raise SystemExit(7)')
                A.run_check(self.doc, self.task, self.ledger, 'O1', 'check')
            if mode == 'tooling': self.ledger.write_text('{broken')
            results = []
            for summary in (False, True):
                out, err = io.StringIO(), io.StringIO()
                argv = ['assurance.py', 'check', str(self.ledger)] + (['--summary'] if summary else [])
                with patch.object(sys, 'argv', argv), redirect_stdout(out), redirect_stderr(err):
                    code = A.main()
                results.append((code, json.loads(out.getvalue() or err.getvalue())))
            self.assertEqual(results[0][0], results[1][0])
            self.assertEqual(results[0][1]['admitted'], results[1][1]['admitted'])
            if mode != 'tooling':
                self.assertIn('checks', results[0][1]); self.assertIn('statusCounts', results[1][1])
        self.assertEqual(results[0][0], 2)

    def test_archive_failure_interruption_and_symlink_boundaries(self):
        """OBS06/08: archive failures stay telemetry errors; interrupted starts remain honest."""
        with patch.object(C, 'archive_unlocked', side_effect=OSError('archive unavailable')):
            result, code = C.execute(self.ledger, 'O1', 'check')
        self.assertEqual(code, 0); self.assertTrue(result['telemetryErrors'])
        with patch.object(A, 'run_check', side_effect=KeyboardInterrupt()):
            result, code = C.execute(self.ledger, 'O1', 'check')
        self.assertEqual(code, 130); self.assertEqual(result['outcome'], 'interrupted')
        with patch.object(A, 'run_check', side_effect=SystemExit(137)):
            with self.assertRaises(SystemExit): C.execute(self.ledger, 'O1', 'check')
        self.assertEqual(C.load(self.task)[1][-1]['status'], 'incomplete')
        C.directory(self.task).rename(self.task / '.assurance/previous')
        C.directory(self.task).symlink_to(self.base, target_is_directory=True)
        with self.assertRaises(ValueError): C.declare(self.task, SKILL, 'enter')


    def test_optional_renderer_failure_retains_diagnostics(self):
        """OBS10: unavailable renderer does not change core; CLI failures retain sidecar logs."""
        snapshot = self.base / 'snapshot.json'; O.export(self.task, snapshot)
        with self.assertRaises(ValueError): R.render(snapshot, self.base / 'absent', self.base / 'render')
        fake = self.base / 'renderer'; (fake / 'archify/bin').mkdir(parents=True)
        (fake / 'archify/bin/archify.mjs').write_text('fixture')
        original = subprocess.run
        with patch.object(R.subprocess, 'run', wraps=original) as run:
            # Only renderer CLI execution fails; local Git provenance calls still work.
            def fail(argv, **kwargs):
                if argv[0] == 'node':
                    self.assertEqual(kwargs['env']['ARCHIFY_UPDATE_CHECK_DISABLED'], '1')
                    return subprocess.CompletedProcess(argv, 2, '{"error":"fixture"}', '')
                return original(argv, **kwargs)
            run.side_effect = fail
            result = R.render(snapshot, fake, self.base / 'render')
        self.assertFalse(result['passed']); self.assertTrue(Path(result['receipt']).exists())
        self.assertIn('fixture', (self.base / 'render/schema.log').read_text())


if __name__ == '__main__':
    unittest.main()
