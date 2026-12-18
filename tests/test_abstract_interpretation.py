"""AI-P1: IntervalDomain add/join; AI-P2: sound-transfer certificate checks.
Concrete enumeration is an independent bounded oracle, not a soundness proof.
"""
import importlib.util
import itertools
from pathlib import Path
import random
import sys
from unittest.mock import patch
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('ai_pilot', ROOT / 'examples/abstract-interpretation/analyzer.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)


def program(bound=10):
    return {'initial': {'x': [0, 0]}, 'entry': 'g', 'nodes': {
        'g': {'op': 'branch', 'var': 'x', 'bound': 9, 'yes': 'i', 'no': 'a'},
        'i': {'op': 'assign', 'var': 'x', 'expr': ['add', 'x', 1], 'next': 'g'},
        'a': {'op': 'assert', 'var': 'x', 'bound': bound, 'next': 'e'},
        'e': {'op': 'halt'}}}


class PilotTests(unittest.TestCase):
    def test_safe_and_counterexample(self):
        # AI-P2 / AbstractInterpretation-transfer: actual closure and fault observations.
        self.assertEqual(a.analyze(program())['status'], 'safe')
        r = a.analyze(program(9))
        self.assertEqual(r['status'], 'concrete-defect')
        self.assertEqual(r['execution']['trace'][-1], ['a', {'x': 10}])

    def test_reject_forged_certificate(self):
        # AI-P2: initial coverage, edge closure, assertion safety are separate obligations.
        p = program()
        c = a.solve(p)
        c['g'] = {'x': [1, 10]}
        self.assertIn('initial coverage', a.check(p, c)['errors'])
        c = a.solve(p)
        c['i'] = None
        self.assertFalse(a.check(p, c)['accepted'])
        c = a.solve(p)
        c['a'] = {'x': [10, 11]}
        self.assertIn('assertion at a', a.check(p, c)['errors'])

    def test_unbounded_certificate_and_limit(self):
        # AI-P2: cap exhaustion cannot certify a growing chain.
        p = {'initial': {'x': [0, 0]}, 'entry': 's', 'nodes': {
            's': {'op': 'assign', 'var': 'x', 'expr': ['add', 'x', 1], 'next': 's'}}}
        self.assertEqual(a.analyze(p, 2)['status'], 'possible-defect')
        self.assertTrue(a.check(p, {'s': {'x': [0, None]}})['accepted'])
        self.assertEqual(a.concrete(p, 2)['status'], 'incomplete')

    def test_unreachable_and_empty_inputs(self):
        # AI-P1: semantic bottom is distinct from unbounded top.
        p = program()
        p['nodes']['g']['bound'] = -1
        self.assertEqual(a.analyze(p)['status'], 'safe')
        p['initial']['x'] = [1, 0]
        self.assertEqual(a.analyze(p)['status'], 'unsupported')

    def test_unsupported_semantics(self):
        p = program()
        p['nodes']['i']['expr'] = ['mul', 'x', 2]
        self.assertEqual(a.analyze(p)['status'], 'unsupported')
        p = program()
        p['initial']['x'] = [True, 3]
        self.assertEqual(a.analyze(p)['status'], 'unsupported')

    def test_join_and_transfer_bounded_oracle(self):
        # AI-P1 / IntervalDomain-join,add: enumerate represented concrete integers.
        rng = random.Random(191)
        for _ in range(300):
            l, u = sorted(rng.sample(range(-10, 11), 2))
            k = rng.randint(-10, 10)
            state = {'x': (l, u)}
            node = {'op': 'assign', 'var': 'x', 'expr': ['add', 'x', k], 'next': 'e'}
            out = a.transfer(node, state)[0][1]['x']
            self.assertTrue(all(out[0] <= x + k <= out[1] for x in range(l, u + 1)))
            hull = a.join(state, {'x': (k, k)})['x']
            self.assertTrue(all(hull[0] <= x <= hull[1] for x in list(range(l, u + 1)) + [k]))
            for yes in (True, False):
                narrowed = a.restrict(state, 'x', k, yes)
                actual = [x for x in range(l, u + 1) if (x <= k) == yes]
                self.assertEqual(actual, [] if narrowed is None else list(range(narrowed['x'][0], narrowed['x'][1] + 1)))

    def test_certificate_shapes(self):
        p = program()
        with self.assertRaises(a.Unsupported):
            a.check(p, {})
        c = a.solve(p)
        c['g'] = {'y': [0, 10]}
        with self.assertRaises(a.Unsupported):
            a.check(p, c)


class AdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location(
            'ai_compare', ROOT / 'examples/abstract-interpretation/compare_checkers.py')
        cls.adapter = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {'analyzer': a}):
            spec.loader.exec_module(cls.adapter)

    def test_mutations_have_distinct_expected_decisions(self):
        # AI-LA-PILOT: catalog sound-transfer initial/closure/safety obligations.
        results = {}
        for i, (name, p, cert) in enumerate(self.adapter.cases()):
            _, result = self.adapter.encode(p, cert, i)
            results[name] = result
        self.assertEqual(len(results), 63)
        for name, result in results.items():
            self.assertEqual(result, name.startswith(('valid-', 'const-', 'unbounded-')))

    def test_adapter_rejects_unmapped_bottom_and_multiple_variables(self):
        # AI-LA-MAP: no silent change of the represented state carrier.
        p = program()
        cert = a.solve(p)
        cert['i'] = None
        with self.assertRaisesRegex(a.Unsupported, 'bottom'):
            self.adapter.encode(p, cert, 0)
        p = program()
        p['initial']['y'] = [0, 0]
        with self.assertRaisesRegex(a.Unsupported, 'one variable'):
            self.adapter.encode(p, a.solve(p), 0)

    def test_adapter_validates_numeric_encoding(self):
        # AI-LA-MAP / IntervalDomain-concretize: bool is not an integer bound.
        p = program()
        cert = a.solve(p)
        cert['g']['x'] = [False, 10]
        with self.assertRaises(a.Unsupported):
            self.adapter.encode(p, cert, 0)


if __name__ == '__main__':
    unittest.main()
