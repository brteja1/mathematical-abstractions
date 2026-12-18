"""Small integer CFG analyzer. No eval, widening, or host-source translation."""
import argparse
import itertools
import json


class Unsupported(ValueError):
    pass


def integer(x):
    return type(x) is int


def interval(x):
    if not isinstance(x, (list, tuple)) or len(x) != 2:
        raise Unsupported('interval must be [lower, upper]; null means infinity')
    l, u = x
    if any(v is not None and not integer(v) for v in x):
        raise Unsupported('bounds must be integers or null')
    if l is not None and u is not None and l > u:
        raise Unsupported('empty input interval')
    return tuple(x)


def validate(p):
    if set(p) != {'initial', 'entry', 'nodes'} or not p['initial'] or not p['nodes']:
        raise Unsupported('expected initial, entry, nodes')
    vs = set(p['initial'])
    if not all(isinstance(v, str) for v in vs):
        raise Unsupported('variable names must be strings')
    for a in p['initial'].values():
        interval(a)
    ns = p['nodes']
    if p['entry'] not in ns:
        raise Unsupported('missing entry')
    for n in ns.values():
        op = n.get('op')
        fields = {'assign': {'op', 'var', 'expr', 'next'},
                  'branch': {'op', 'var', 'bound', 'yes', 'no'},
                  'assert': {'op', 'var', 'bound', 'next'},
                  'halt': {'op'}}
        if op not in fields or set(n) != fields[op]:
            raise Unsupported('unsupported node or fields')
        if op != 'halt' and n['var'] not in vs:
            raise Unsupported('undeclared variable')
        if op in ('branch', 'assert') and not integer(n['bound']):
            raise Unsupported('only variable <= integer comparisons')
        if op == 'assign':
            e = n['expr']
            if not isinstance(e, list) or not e or e[0] not in ('const', 'add'):
                raise Unsupported('only const and variable-plus-constant assignments')
            if e[0] == 'const' and (len(e) != 2 or not integer(e[1])):
                raise Unsupported('invalid constant')
            if e[0] == 'add' and (len(e) != 3 or e[1] not in vs or not integer(e[2])):
                raise Unsupported('invalid addition')
        for k in ('next', 'yes', 'no'):
            if k in n and n[k] not in ns:
                raise Unsupported('missing successor')
    return {v: interval(a) for v, a in p['initial'].items()}


def subset(a, b):
    if a is None:
        return True
    if b is None:
        return False
    return all((bl is None or al is not None and bl <= al) and
               (bu is None or au is not None and au <= bu)
               for v, (al, au) in a.items() for bl, bu in [b[v]])


def join(a, b):
    if a is None:
        return b
    if b is None:
        return a
    return {v: (None if a[v][0] is None or b[v][0] is None else min(a[v][0], b[v][0]),
                None if a[v][1] is None or b[v][1] is None else max(a[v][1], b[v][1])) for v in a}


def restrict(a, v, k, yes):
    if a is None:
        return None
    l, u = a[v]
    if yes:
        u = k if u is None else min(u, k)
    else:
        l = k + 1 if l is None else max(l, k + 1)
    if l is not None and u is not None and l > u:
        return None
    return dict(a, **{v: (l, u)})


def transfer(n, a):
    if a is None or n['op'] == 'halt':
        return []
    if n['op'] == 'branch':
        return [(n['yes'], restrict(a, n['var'], n['bound'], True)),
                (n['no'], restrict(a, n['var'], n['bound'], False))]
    if n['op'] == 'assert':
        return [(n['next'], restrict(a, n['var'], n['bound'], True))]
    e = n['expr']
    if e[0] == 'const':
        val = (e[1], e[1])
    else:
        val = tuple(None if b is None else b + e[2] for b in a[e[1]])
    return [(n['next'], dict(a, **{n['var']: val}))]


def check(p, cert):
    """Check a supplied certificate without trusting solver convergence."""
    init = validate(p)
    if set(cert) != set(p['nodes']):
        raise Unsupported('certificate must cover every node')
    states = {}
    for pc, a in cert.items():
        if a is not None and (not isinstance(a, dict) or set(a) != set(init)):
            raise Unsupported('certificate variable mismatch')
        states[pc] = None if a is None else {v: interval(x) for v, x in a.items()}
    errors = []
    if not subset(init, states[p['entry']]):
        errors.append('initial coverage')
    for pc, n in p['nodes'].items():
        a = states[pc]
        if n['op'] == 'assert' and a is not None:
            u = a[n['var']][1]
            if u is None or u > n['bound']:
                errors.append('assertion at ' + pc)
        for dst, out in transfer(n, a):
            if not subset(out, states[dst]):
                errors.append('closure ' + pc + ' -> ' + dst)
    return {'accepted': not errors, 'errors': errors}


def solve(p, rounds=100):
    init = validate(p)
    states = dict.fromkeys(p['nodes'])  # None is semantic bottom, never top.
    states[p['entry']] = init
    for _ in range(rounds):
        old = states.copy()
        for pc, n in p['nodes'].items():
            for dst, out in transfer(n, old[pc]):
                states[dst] = join(states[dst], out)
        if old == states:
            break
    return states


def concrete(p, steps=100, state_limit=1000):
    """Bounded integer interpreter, with no interval-transfer calls."""
    init = validate(p)
    domains = []
    count = 1
    for l, u in init.values():
        if l is None or u is None:
            return {'status': 'incomplete', 'reason': 'unbounded inputs'}
        count *= u - l + 1
        if count > state_limit:
            return {'status': 'incomplete', 'reason': 'input limit'}
        domains.append(range(l, u + 1))
    exhausted = False
    for values in itertools.product(*domains):
        s = dict(zip(init, values))
        original = s.copy()
        pc = p['entry']
        trace = []
        for _ in range(steps):
            n = p['nodes'][pc]
            trace.append([pc, s.copy()])
            op = n['op']
            if op == 'halt':
                break
            if op == 'assert' and s[n['var']] > n['bound']:
                return {'status': 'defect', 'input': original, 'trace': trace}
            if op == 'branch':
                pc = n['yes'] if s[n['var']] <= n['bound'] else n['no']
                continue
            if op == 'assign':
                e = n['expr']
                s[n['var']] = e[1] if e[0] == 'const' else s[e[1]] + e[2]
            pc = n['next']
        else:
            exhausted = True
    return {'status': 'incomplete' if exhausted else 'bounded-pass'}


def analyze(p, rounds=100):
    try:
        cert = solve(p, rounds)
        verdict = check(p, cert)
        if verdict['accepted']:
            return {'status': 'safe', 'certificate': cert, 'check': verdict}
        run = concrete(p)
        return {'status': 'concrete-defect' if run['status'] == 'defect' else 'possible-defect',
                'certificate': cert, 'check': verdict, 'execution': run}
    except (Unsupported, TypeError, KeyError) as e:
        return {'status': 'unsupported', 'reason': str(e)}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('program')
    ap.add_argument('--certificate')
    ap.add_argument('--rounds', type=int, default=100)
    args = ap.parse_args()
    try:
        with open(args.program) as f:
            program = json.load(f)
        if args.certificate:
            with open(args.certificate) as f:
                result = check(program, json.load(f))
        else:
            result = analyze(program, args.rounds)
        print(json.dumps(result, indent=2))
    except (ValueError, TypeError, KeyError) as exc:
        print(json.dumps({'status': 'unsupported', 'reason': str(exc)}))
        raise SystemExit(2)
