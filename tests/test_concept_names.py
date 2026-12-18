"""Discovery must reuse stable identities and retain ambiguity for review."""
import copy
import json
import re
import shutil
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from concept_names import name_collisions, resolve_concept
from markdown_graph import load_graph
from validate_graph import validate
from agent_query import resolve


class ConceptNameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = load_graph()
        cls.concepts = [n for n in cls.doc['@graph'] if n['type'] == 'Concept']

    def test_all_current_concepts_have_names_and_no_shared_normalized_name(self):
        self.assertTrue(all(n.get('synonyms') for n in self.concepts))
        self.assertEqual(name_collisions(self.concepts), {})

    def test_alias_resolution_preserves_catalog_identity(self):
        for name, expected in [('GALOIS-field', 'FiniteField'), ('Union find', 'DisjointSet'),
                               ('ObservationalRefinement', 'BehaviorRefinement'),
                               ('average', 'ArithmeticMean'), ('frequency argmax', 'Mode'),
                               ('midpoint median', 'Median'),
                               ('Mathematical integer', 'MathematicalInteger'), ('Bignum', 'ArbitraryPrecisionInteger')]:
            with self.subTest(name=name):
                ident = 'urn:csabs:concept/' + expected
                self.assertEqual(resolve_concept(self.concepts, name)['id'], ident)
                self.assertEqual(resolve({n['id']: n for n in self.concepts}, name), ident)

    def test_cli_search_and_get_synonym(self):
        def cli(*args):
            return json.loads(subprocess.check_output([sys.executable, 'scripts/catalog.py', *args], cwd=ROOT, text=True))
        self.assertEqual([n['shortForm'] for n in cli('list', '--search', 'Galois-field')], ['FiniteField'])
        self.assertEqual(cli('get', 'Bignum')['shortForm'], 'ArbitraryPrecisionInteger')
        self.assertIn('Galois field', cli('list', '--search', 'Galois-field')[0]['synonyms'])

    def test_ambiguous_names_report_candidates_but_ids_still_resolve(self):
        records = copy.deepcopy(self.concepts[:2])
        for n in records: n['synonyms'] = ['Shared name']
        ids = sorted(n['id'] for n in records)
        self.assertEqual(name_collisions(records)['sharedname'], ids)
        with self.assertRaisesRegex(ValueError, 'ambiguous') as caught:
            resolve_concept(records, 'shared-name')
        self.assertTrue(all(ident in str(caught.exception) for ident in ids))
        self.assertEqual(resolve_concept(records, ids[0])['id'], ids[0])

    def test_invalid_synonyms_rejected(self):
        for names in [None, [], 'alias', [''], ['  '], [' trailing '], [3], ['Some Name', 'some-name']]:
            with self.subTest(names=names):
                doc = copy.deepcopy(self.doc)
                n = next(n for n in doc['@graph'] if n['type'] == 'Concept')
                n['synonyms'] = names
                self.assertTrue(any('synonyms' in e for e in validate(doc)))

    @unittest.skipUnless(shutil.which('node'), 'Node is required for viewer search behavior')
    def test_viewer_search_finds_synonyms_and_keeps_canonical_selection(self):
        source = (ROOT / 'visualization/app.js').read_text()
        normalize = re.search(r'function normalizeConceptName\(text\) \{.*?\n\}', source, re.S)[0]
        options = re.search(r'function options\(\) \{.*?\n\}', source, re.S)[0]
        harness = '''
const assert = require('node:assert/strict');
const concepts = RECORDS;
let pinned = null;
let query = '';
class Option { constructor(label, value) { this.label = label; this.value = value; } }
const select = {options: [], replaceChildren(o) { this.options = [o]; }, add(o) { this.options.push(o); }};
const $ = id => id === 'search' ? {value: query} : select;
FUNCTIONS
query = 'galois-field'; options();
assert.deepEqual(select.options.slice(1).map(o => o.value), ['urn:csabs:concept/FiniteField']);
query = 'bignum'; options();
assert.deepEqual(select.options.slice(1).map(o => o.value), ['urn:csabs:concept/ArbitraryPrecisionInteger']);
query = ''; options(); assert.equal(select.options.length, concepts.length + 1);
'''.replace('RECORDS', json.dumps([{k: n[k] for k in ('id', 'shortForm', 'fullName', 'synonyms')} for n in self.concepts])).replace('FUNCTIONS', normalize + '\n' + options)
        subprocess.run(['node', '-e', harness], check=True, capture_output=True, text=True)
