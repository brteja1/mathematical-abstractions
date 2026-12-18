"""Bounded Python/Lean certificate comparison; not a source refinement proof."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

import analyzer


def endpoint(x):
    return 'none' if x is None else f'(some ({x}))'


def box(a, var):
    if a is None:
        raise analyzer.Unsupported('pilot adapter excludes bottom certificates')
    l, u = analyzer.interval(a[var])
    return f'({endpoint(l)}, {endpoint(u)})'


def encode(p, cert, index):
    init = analyzer.validate(p)
    expected = analyzer.check(p, cert)['accepted']  # Also validate certificate shape.
    if len(init) != 1:
        raise analyzer.Unsupported('pilot adapter requires exactly one variable')
    var = next(iter(init))
    names = list(p['nodes'])
    nodes = []
    for node in p['nodes'].values():
        op = node['op']
        if op == 'halt':
            out = '.halt'
        elif op == 'assign':
            expr = node['expr']
            out = (f'.const 0 ({expr[1]})' if expr[0] == 'const'
                   else f'.add 0 0 ({expr[2]})') + f" {names.index(node['next'])}"
        elif op == 'assert':
            out = f".assert 0 ({node['bound']}) {names.index(node['next'])}"
        else:
            out = (f".branch 0 ({node['bound']}) {names.index(node['yes'])} "
                   f"{names.index(node['no'])}")
        nodes.append(out)
    # Numeric indices are generated locally. Source names never enter Lean code.
    program = '\n'.join(f'  | {i} => {node}' for i, node in enumerate(nodes[:-1]))
    program += f'\n  | _ => {nodes[-1]}'
    boxes = [box(cert[name], var) for name in names]
    inv = '\n'.join(f'  | {i} => {b}' for i, b in enumerate(boxes[:-1]))
    inv += f'\n  | _ => {boxes[-1]}'
    source = f'''
def program{index} : Fin {len(names)} → Node 1 {len(names)} := fun pc => match pc.val with
{program}
def cert{index} : Fin {len(names)} → Box 1 := fun pc _ => match pc.val with
{inv}
example : check program{index} {names.index(p['entry'])}
    (fun _ => {box(init, var)}) cert{index} = {str(expected).lower()} := by decide
'''
    return source, expected


def cases():
    for n in range(1, 13):
        for variant in ('valid', 'initial', 'closure', 'assertion', 'const'):
            p = {'initial': {'x': [0, 0]}, 'entry': 'loop', 'nodes': {
                'loop': {'op': 'branch', 'var': 'x', 'bound': n-1, 'yes': 'body', 'no': 'test'},
                'body': {'op': 'assign', 'var': 'x', 'expr': ['add', 'x', 1], 'next': 'loop'},
                'test': {'op': 'assert', 'var': 'x', 'bound': n, 'next': 'end'},
                'end': {'op': 'halt'}}}
            cert = {'loop': {'x': [0, n]}, 'body': {'x': [0, n-1]},
                    'test': {'x': [n, n]}, 'end': {'x': [n, n]}}
            if variant == 'initial':
                p['initial']['x'] = [-1, 0]
            elif variant == 'closure':
                cert['loop']['x'] = [0, n-1]
            elif variant == 'assertion':
                p['nodes']['test']['bound'] = n-1
            elif variant == 'const':
                p['nodes']['body']['expr'] = ['const', n]
            yield f'{variant}-{n}', p, cert
    for k in (-3, 0, 5):
        p = {'initial': {'x': [0, 0]}, 'entry': 'loop', 'nodes': {
            'loop': {'op': 'assign', 'var': 'x', 'expr': ['add', 'x', k], 'next': 'loop'}}}
        yield f'unbounded-{k}', p, {'loop': {'x': [None, None]}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    output = args.output or Path(tempfile.mkdtemp(prefix='ai-checker-comparison-'))
    output.mkdir(parents=True, exist_ok=True)
    here = Path(__file__).resolve().parent
    root = here.parents[1]
    checker = here / 'Checker.lean'
    text = checker.read_text() + '\nopen IntervalChecker\n'
    results = []
    for i, (name, p, cert) in enumerate(cases()):
        fragment, accepted = encode(p, cert, i)
        text += fragment
        results.append({'id': name, 'program': p, 'certificate': cert,
                        'pythonAccepted': accepted})
    source = output / 'Comparison.lean'
    source.write_text(text)
    command = ['lake', 'env', 'lean', '-DwarningAsError=true', str(source.resolve())]
    with (output / 'lean.log').open('w') as log:
        run = subprocess.run(command, cwd=root / 'lean', stdout=log, stderr=subprocess.STDOUT)
    raw = (output / 'lean.log').read_text()
    # Catalog.Audit rejects unapproved transitive axioms. Require its soundness audit.
    audited = any(line.startswith('CATALOG_WITNESS IntervalChecker.checker_sound |') for line in raw.splitlines()) and 'sorryAx' not in raw
    ok = run.returncode == 0 and audited
    files = [here / 'analyzer.py', here / 'compare_checkers.py', checker,
             root / 'lean/lean-toolchain', root / 'lean/lake-manifest.json',
             root / 'lean/Catalog/Audit.lean']
    receipt = {'command': command, 'exitCode': run.returncode, 'auditSeen': audited,
               'cases': results, 'count': len(results), 'passed': ok,
               'inputs': {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in files},
               'scope': 'Bounded decision agreement, one variable, no bottom certificates; no Python refinement or LLM efficacy.'}
    (output / 'results.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({'passed': ok, 'count': len(results), 'evidence': str(output)}))
    raise SystemExit(0 if ok else 1)


if __name__ == '__main__':
    main()
