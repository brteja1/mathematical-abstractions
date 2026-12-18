#!/usr/bin/env python3
"""Maintain versioned SDD records and inspect declared-input freshness. No proof admission."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import subprocess

KINDS = {'requirement', 'assumption', 'mapping', 'architecture', 'plan', 'implementation',
         'test', 'proof', 'review', 'change', 'outcome', 'gap', 'decision'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def local(root, name):
    p = Path(name)
    if p.is_absolute() or '..' in p.parts:
        raise ValueError('paths must be relative and must not contain ..')
    target = root / p
    if not target.resolve().is_relative_to(root.resolve()):
        raise ValueError('path escapes project')
    if any(q.is_symlink() for q in [target, *target.parents] if q != root.parent):
        raise ValueError('symlink inputs are not supported; declare their real project paths')
    return target


def inventory(root, includes):
    result = {}
    for name in includes:
        p = local(root, name)
        paths = p.rglob('*') if p.is_dir() else [p]
        for item in paths:
            rel = item.relative_to(root).as_posix()
            if any(part in {'.git', '__pycache__'} for part in item.relative_to(root).parts):
                continue
            if rel == 'sdd-docs' or rel.startswith('sdd-docs/'):
                continue
            local(root, rel)
            if item.is_file():
                result[rel] = digest(item)
    return dict(sorted(result.items()))


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp = tempfile.mkstemp(dir=path.parent, prefix='.sdd-')
    try:
        with os.fdopen(fd, 'w') as stream:
            json.dump(data, stream, indent=2, sort_keys=True)
            stream.write('\n')
        os.replace(temp, path)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def latest(db):
    return {record['id']: record for record in db['records']}


def inspect(root, db):
    current = inventory(root, db['includes'])
    old = db['baselines'][-1]['files']
    drift = [p for p in sorted(old.keys() | current.keys()) if old.get(p) != current.get(p)]
    records = latest(db)
    stale = set(db.get("invalidated", []))
    reasons = {rid: {"baselineInvalidated": True} for rid in stale}
    for rid, rec in records.items():
        changed = [p for p, h in rec['fingerprints'].items()
                   if not local(root, p).is_file() or digest(local(root, p)) != h]
        dep_changes = [d for d, rev in rec['dependencyRevisions'].items()
                       if records[d]['revision'] != rev]
        if changed or dep_changes or (drift and not rec['dependencyComplete']):
            stale.add(rid)
            reasons[rid] = {'changedInputs': changed, 'changedDependencies': dep_changes,
                            'incompleteDependencyCoverage': bool(drift and not rec['dependencyComplete'])}
    while True:
        extra = {rid for rid, rec in records.items() if set(rec['dependsOn']) & stale} - stale
        if not extra:
            break
        for rid in extra:
            reasons[rid] = {'staleDependencies': sorted(set(records[rid]['dependsOn']) & stale)}
        stale |= extra
    return {'drift': drift, 'stale': sorted(stale), 'reasons': reasons,
            'scope': db['includes'], 'baseline': db['baselines'][-1]['change'],
            'limit': 'Declared inputs only. Freshness does not establish semantic correctness.'}


def add(root, db, record):
    required = {'id', 'kind', 'stage', 'artifact', 'inputs', 'dependsOn', 'dependencyComplete',
                'status', 'summary', 'assumedRequirements', 'suppliedRequirements', 'gaps', 'next'}
    if not required <= record.keys() or record['kind'] not in KINDS:
        raise ValueError('record fields missing or kind unsupported')
    if not isinstance(record['id'], str) or not record['id'] or type(record['dependencyComplete']) is not bool:
        raise ValueError('invalid ID or dependency coverage flag')
    for field in ['inputs', 'dependsOn', 'assumedRequirements', 'suppliedRequirements', 'gaps']:
        if not isinstance(record[field], list) or not all(isinstance(x, str) for x in record[field]):
            raise ValueError('record lists must contain strings')
    if record['status'] not in {'draft', 'complete', 'blocked', 'failed', 'superseded'}:
        raise ValueError('invalid record status')
    if record['kind'] in {'proof', 'test'} and not record.get('evidenceKind'):
        raise ValueError('test and proof records require evidenceKind')
    prior = latest(db)
    if record['id'] in record['dependsOn'] or any(d not in prior for d in record['dependsOn']):
        raise ValueError('dependencies must refer to existing other records')
    graph = {rid: rec['dependsOn'] for rid, rec in prior.items()}
    graph[record['id']] = record['dependsOn']
    def visit(rid, active):
        if rid in active:
            raise ValueError('dependency cycle')
        for dep in graph[rid]:
            visit(dep, active | {rid})
    visit(record['id'], set())
    artifact = record['artifact']
    if not artifact.startswith('sdd-docs/') or not local(root, artifact).is_file():
        raise ValueError('artifact must be an existing file under sdd-docs')
    paths = sorted(set([artifact, *record['inputs']]))
    if any(not local(root, p).is_file() for p in paths):
        raise ValueError('record input is missing')
    rec = dict(record)
    rec['revision'] = prior.get(rec['id'], {}).get('revision', 0) + 1
    rec['fingerprints'] = {p: digest(local(root, p)) for p in paths}
    rec['dependencyRevisions'] = {d: prior[d]['revision'] for d in rec['dependsOn']}
    db['records'].append(rec)
    db['invalidated'] = [rid for rid in db.get('invalidated', []) if rid != rec['id']]
    return rec



def gate_snapshot(root):
    """Include Git files and the ignored SDD document store, except gate receipts."""
    result = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'],
                            cwd=root, check=True, capture_output=True)
    names = set(result.stdout.decode().split('\0')) - {''}
    docs = root / 'sdd-docs'
    if docs.exists():
        names.update(p.relative_to(root).as_posix() for p in docs.rglob('*') if p.is_file())
    files = {}
    for name in sorted(names):
        if name.startswith('sdd-docs/database/requirement-gates/'):
            continue
        p = root / name
        if p.is_symlink():
            files[name] = 'symlink:' + os.readlink(p)
        elif p.is_file():
            files[name] = digest(p)
    return files


def requirement_gate(root, action, gate_id, specs=(), receipt=None):
    if not gate_id or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_' for c in gate_id):
        raise ValueError('invalid gate ID')
    path = root / 'sdd-docs/database/requirement-gates' / (gate_id + '.json')
    if action == 'begin':
        if path.exists():
            raise ValueError('gate ID already exists; retain historical receipts')
        if not specs:
            raise ValueError('declare authoritative specification paths')
        for name in specs:
            local(root, name)
            if name.startswith('sdd-docs/database/'):
                raise ValueError('gate metadata is not a specification')
        data = dict(state='pending', specifications=list(specs), before=gate_snapshot(root))
    else:
        data = json.loads(path.read_text())
        if action == 'spec-ready':
            if data['state'] != 'pending':
                raise ValueError('specification checkpoint already recorded')
            now = gate_snapshot(root)
            changed = {p for p in data['before'].keys() | now.keys() if data['before'].get(p) != now.get(p)}
            if not changed or not changed <= set(data['specifications']):
                raise ValueError('update specifications first; other files changed or specification unchanged')
            if any(not local(root, p).is_file() for p in data['specifications']):
                raise ValueError('revised specification is missing')
            data['specHashes'] = {p: digest(local(root, p)) for p in data['specifications']}
            data['readyFiles'] = now
            data['state'] = 'specified'
        else:
            if data['state'] not in {'specified', 'validated'}:
                raise ValueError('specification checkpoint is required')
            if any(not local(root, p).is_file() or digest(local(root, p)) != h
                   for p, h in data['specHashes'].items()):
                raise ValueError('specification changed; start a new gate')
            if action == 'validate':
                if data['state'] != 'specified':
                    raise ValueError('validation already recorded; retain historical evidence')
                report = json.loads(local(root, receipt).read_text())
                if (report.get('result') != 'consistent' or report.get('scope') != 'complete-revised-set'
                        or report.get('blockingGaps') != [] or report.get('specHashes') != data['specHashes']
                        or not report.get('method') or not report.get('evidence')):
                    raise ValueError('successful whole-set consistency evidence is required')
                inputs = [receipt, *report['evidence']]
                if any(not local(root, p).is_file() for p in inputs):
                    raise ValueError('consistency evidence is missing')
                now = gate_snapshot(root)
                changed = {p for p in data['readyFiles'].keys() | now.keys()
                           if data['readyFiles'].get(p) != now.get(p)}
                if not changed <= set(inputs):
                    raise ValueError('only consistency evidence may change before validation')
                data['validationHashes'] = {p: digest(local(root, p)) for p in inputs}
                data['state'] = 'validated'
            elif action == 'check':
                if data['state'] != 'validated':
                    raise ValueError('consistency validation is required before dependent work')
                if any(not local(root, p).is_file() or digest(local(root, p)) != h
                       for p, h in data['validationHashes'].items()):
                    raise ValueError('consistency evidence changed; validation is stale')
    if action != 'check':
        save(path, data)
    return {'gate': gate_id, 'state': data['state'], 'specifications': data['specifications']}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path.cwd())
    sub = parser.add_subparsers(dest='command', required=True)
    init = sub.add_parser('init'); init.add_argument('--include', action='append', required=True)
    register = sub.add_parser('record'); register.add_argument('file', type=Path)
    sub.add_parser('status')
    query = sub.add_parser('query'); query.add_argument('id', nargs='?')
    baseline = sub.add_parser('baseline'); baseline.add_argument('--change', required=True)
    gate = sub.add_parser('requirement-gate')
    gate.add_argument('action', choices=['begin', 'spec-ready', 'validate', 'check'])
    gate.add_argument('--id', required=True)
    gate.add_argument('--spec', action='append', default=[])
    gate.add_argument('--receipt')
    args = parser.parse_args(argv)
    root = args.project.resolve()
    path = root / 'sdd-docs/database/project.json'
    try:
        if args.command == 'requirement-gate':
            print(json.dumps(requirement_gate(root, args.action, args.id, args.spec, args.receipt)))
            return 0
        if args.command == 'init':
            if path.exists():
                raise ValueError('database already exists')
            for name in args.include:
                if not local(root, name).exists():
                    raise ValueError('initial inventory root is missing')
            db = {'schemaVersion': 1, 'includes': args.include, 'records': [],
                  'baselines': [{'change': 'initial', 'files': inventory(root, args.include)}]}
            save(path, db)
            print(json.dumps({'database': str(path), 'scope': args.include}))
            return 0
        db = json.loads(path.read_text())
        if db['schemaVersion'] != 1:
            raise ValueError('unsupported database schema')
        if args.command == 'record':
            rec = add(root, db, json.loads(args.file.read_text()))
            save(path, db); print(json.dumps(rec, indent=2))
        elif args.command == 'baseline':
            # An explicit change ID records inventory acceptance, not evidence success.
            if args.change not in latest(db) or latest(db)[args.change]['kind'] != 'change':
                raise ValueError('baseline requires a recorded change ID')
            db['invalidated'] = inspect(root, db)['stale']
            db['baselines'].append({'change': args.change, 'files': inventory(root, db['includes'])})
            save(path, db)
            print(json.dumps({'baseline': args.change, 'evidenceRefreshed': False}))
        elif args.command == 'query':
            records = latest(db)
            if args.id:
                if args.id not in records:
                    raise ValueError('unknown record ID')
                print(json.dumps({'record': records[args.id],
                                  'dependents': [r['id'] for r in records.values() if args.id in r['dependsOn']],
                                  'history': [r for r in db['records'] if r['id'] == args.id]}, indent=2))
            else:
                print(json.dumps(list(records.values()), indent=2))
        else:
            report = inspect(root, db); print(json.dumps(report, indent=2))
            return int(bool(report['drift'] or report['stale']))
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f'SDD store error: {exc}\n')


if __name__ == '__main__':
    raise SystemExit(main())
