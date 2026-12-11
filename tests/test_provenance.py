"""P1–P3: attribution must not be inferred from owners or proof sources."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from provenance import sources, usage, audit


class ProvenanceTests(unittest.TestCase):
    def setUp(self):
        # Synthetic metadata contract; these IDs make no mathematical claims.
        records = [
            {'id': 'c', 'type': 'Concept', 'shortForm': 'Example', 'fullName': 'Example concept',
             'synonyms': ['Sample'], 'hasOperation': ['op'], 'hasLaw': ['law'],
             'source': ['s'], 'sourceLocator': 'Section 2', 'sourceNote': 'Definition',
             'provenanceKind': 'direct'},
            {'id': 'op', 'type': 'Operation', 'concept': 'c', 'formulationSource': ['lean']},
            {'id': 'law', 'type': 'Law', 'appliesTo': ['c'], 'source': ['s'],
             'sourceLocator': 'Proposition 3', 'sourceNote': 'Specialized',
             'provenanceKind': 'derived', 'dependsOn': ['axiom']},
            {'id': 'axiom', 'type': 'Axiom', 'provenanceStatus': 'legacy-source-missing',
             'dependsOn': ['law']},
            {'id': 's', 'type': 'Source', 'label': 'Reference', 'citation': 'Test bibliography',
             'accessedOn': '2026-12-11', 'sourceRole': 'primary'},
            {'id': 'lean', 'type': 'Source', 'label': 'Local model', 'path': 'lean/Model.lean'},
        ]
        self.index = {n['id']: n for n in records}

    def test_direct_and_contextual_sources_remain_distinct(self):
        report = sources(self.index, 'op')['records'][0]
        self.assertEqual(report['citationStatus'], 'missing')
        self.assertEqual(report['sources'], [])
        self.assertEqual(report['formulationSources'][0]['id'], 'lean')
        self.assertEqual(report['conceptReferences'][0]['sources'][0]['id'], 's')
        concept = sources(self.index, 'Sample')['records'][0]
        self.assertEqual(concept['citationStatus'], 'recorded')
        self.assertEqual(concept['sourceLocator'], 'Section 2')
        self.assertEqual(concept['sources'][0], self.index['s'])

    def test_members_premises_and_cycles_with_pagination(self):
        first = sources(self.index, 'Example', members=True, premises=True, limit=2)
        second = sources(self.index, 'c', members=True, premises=True, offset=first['nextOffset'], limit=2)
        self.assertEqual(first['total'], 4)
        self.assertTrue(first['truncated'])
        self.assertFalse(second['truncated'])
        self.assertIsNone(second['nextOffset'])
        self.assertEqual([r['id'] for r in first['records'] + second['records']], ['axiom', 'c', 'law', 'op'])
        self.assertEqual(sources(self.index, 'c')['total'], 1)

    def test_reverse_lookup_distinguishes_formulation_links(self):
        self.assertEqual([r['id'] for r in usage(self.index, 's')['records']], ['c', 'law'])
        self.assertEqual(usage(self.index, 'lean')['records'][0]['relations'], ['formulationSource'])
        with self.assertRaisesRegex(ValueError, 'Source ID'):
            usage(self.index, 'c')

    def test_audit_missing_incomplete_and_dangling_sources(self):
        self.index['law']['source'] = ['absent']
        report = audit(self.index, missing=True)
        self.assertEqual(report['counts'], {'missing': 2, 'recorded': 1, 'incomplete': 1})
        self.assertEqual(report['total'], 3)
        law = next(r for r in report['records'] if r['id'] == 'law')
        self.assertIn('absent: missing-source-record', law['missingFields'])
        self.assertEqual(audit(self.index, kind='Operation')['total'], 1)
        self.assertEqual(sources(self.index, 'axiom')['records'][0]['provenanceStatus'], 'legacy-source-missing')
        self.index['law']['source'] = ['lean']
        self.assertIn('lean: accessedOn', sources(self.index, 'law')['records'][0]['missingFields'])
        self.index['law']['source'] = ['c']
        self.assertEqual(sources(self.index, 'law')['records'][0]['citationStatus'], 'incomplete')

    def test_bounds_unknown_names_and_empty_pages(self):
        for offset, limit in [(-1, 20), (0, 0), (0, 1001)]:
            with self.assertRaises(ValueError):
                sources(self.index, 'c', offset=offset, limit=limit)
        with self.assertRaises(ValueError):
            sources(self.index, 'unknown')
        self.assertEqual(audit(self.index, offset=999)['records'], [])

    def test_cli_uses_same_metadata_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'fixture.json'
            path.write_text(json.dumps({'@graph': list(self.index.values())}))
            def cli(*args):
                return subprocess.run([sys.executable, 'scripts/catalog.py', '--file', str(path), *args],
                                      cwd=ROOT, capture_output=True, text=True)
            result = cli('sources', 'Sample', '--members', '--limit', '1')
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(json.loads(result.stdout)['truncated'])
            self.assertEqual(json.loads(cli('provenance', '--missing', '--type', 'Operation').stdout)['total'], 1)
            self.assertEqual(json.loads(cli('source-usage', 's').stdout)['total'], 2)
            self.assertNotEqual(cli('sources', 'unknown').returncode, 0)
            self.assertNotEqual(cli('provenance', '--limit', '0').returncode, 0)


if __name__ == '__main__':
    unittest.main()
