"""Sealed-after-freeze functional evaluation; not an LLM efficacy study."""
import hashlib
import json
import random
from pathlib import Path
from analyzer import analyze, check, concrete, solve


def counter(start, stop, limit):
    return {'initial': {'x': [start, start]}, 'entry': 'guard', 'nodes': {
        'guard': {'op': 'branch', 'var': 'x', 'bound': stop - 1, 'yes': 'inc', 'no': 'test'},
        'inc': {'op': 'assign', 'var': 'x', 'expr': ['add', 'x', 1], 'next': 'guard'},
        'test': {'op': 'assert', 'var': 'x', 'bound': limit, 'next': 'end'},
        'end': {'op': 'halt'}}}


def main():
    # This seed and these expected results are evaluator-only material.
    rng = random.Random(739031)
    results = []
    for i in range(40):
        start = rng.randint(-20, 10)
        stop = start + rng.randint(1, 15)
        buggy = i % 2 == 1
        p = counter(start, stop, stop - int(buggy))
        result = analyze(p)
        expected = 'concrete-defect' if buggy else 'safe'
        assert result['status'] == expected, (i, result)
        # Replay concrete witness via a separate arithmetic oracle.
        if buggy:
            assert result['execution']['input'] == {'x': start}
            assert result['execution']['trace'][-1] == ['test', {'x': stop}]
        results.append({'id': i, 'expected': expected, 'actual': result['status']})
    # A stride-two loop reaches a concrete failing assertion.
    p = counter(0, 2, 2)
    p['nodes']['inc']['expr'] = ['add', 'x', 2]
    p['nodes']['test']['bound'] = 1
    assert analyze(p)['status'] == 'concrete-defect'
    # Nontermination is compatible with safety, but not a termination claim.
    p = {'initial': {'x': [0, 0]}, 'entry': 's', 'nodes': {
        's': {'op': 'assign', 'var': 'x', 'expr': ['add', 'x', 1], 'next': 's'}}}
    assert analyze(p, 3)['status'] == 'possible-defect'
    assert concrete(p, steps=3)['status'] == 'incomplete'
    assert check(p, {'s': {'x': [0, None]}})['accepted']
    frozen = hashlib.sha256(Path(__file__).with_name('analyzer.py').read_bytes()).hexdigest()
    print(json.dumps({'analyzerSHA256': frozen, 'cases': results,
                      'additional_checks': 4, 'scope': 'same-author held-out functional cases; no agent comparison'}, indent=2))


if __name__ == '__main__':
    main()
