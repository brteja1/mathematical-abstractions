#!/usr/bin/env python3
"""Renderer-independent skill observability. Collection never executes task checks."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

import assurance as A
import skill_observability_authoring as U

ROOT = Path(__file__).resolve().parents[1]
VERSION = 1
SECTIONS = ('skills', 'handoffs', 'sources', 'requirements', 'artifacts', 'obligations',
            'checks', 'traceability', 'gaps', 'events', 'spans', 'attempts', 'bodies') + U.SECTIONS
LIMITS = 'Local observations only; no proof of mapping adequacy, reviewer identity or execution-platform correctness.'


def now():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads(Path(path).read_text())


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def git(root, *argv):
    p = subprocess.run(['git', '-C', str(root), *argv], capture_output=True)
    return p.stdout.decode(errors='replace').strip() if p.returncode == 0 else None


def fingerprint(path, repo):
    path = Path(path).resolve()
    row = {'path': str(path), 'sha256': A.file_hash(path) if path.is_file() else None}
    if path.is_relative_to(repo):
        relative = str(path.relative_to(repo))
        p = subprocess.run(['git', '-C', str(repo), 'show', 'HEAD:' + relative], capture_output=True)
        row['headSha256'] = hashlib.sha256(p.stdout).hexdigest() if p.returncode == 0 else None
        row['matchesHead'] = row['sha256'] is not None and row['sha256'] == row['headSha256']
    return row


def routing(repo):
    path = repo / 'ai/skill-consistency/contract.json'
    contract = read(path)
    skills = [{'id': s, 'path': 'ai/skills/' + s + '/SKILL.md', 'origin': 'expected'}
              for s in contract['skills']]
    ids = {s['id'] for s in skills}
    edges = []
    for i, edge in enumerate(contract['handoffs']):
        if edge['from'] not in ids or edge['to'] not in ids:
            raise ValueError('Handoff endpoint is not a declared skill')
        edges.append({**edge, 'id': f'handoff:{i}:{edge["clause"]}', 'origin': 'expected',
                      'condition': contract['clauses'][edge['clause']]})
    for skill in skills:
        skill['handoffs'] = [e['id'] for e in edges if skill['id'] in (e['from'], e['to'])]
    sources = []
    for relative, expected in contract['sourceHashes'].items():
        row = fingerprint(A.local(repo, relative), repo)
        row.update(id=relative, recordedSha256=expected, drift=row['sha256'] != expected)
        sources.append(row)
    sources.append({'id': 'routing-contract', **fingerprint(path, repo)})
    return skills, edges, sources


def differences(before, after, prefix=''):
    """Explain bytes/fields only; never decide freshness or weaken invalidation."""
    if isinstance(before, dict) and isinstance(after, dict):
        rows = []
        for key in sorted(before.keys() | after.keys()):
            name = prefix + '/' + key
            if key not in before or key not in after:
                rows.append({'field': name, 'before': before.get(key), 'current': after.get(key),
                             'change': 'added' if key not in before else 'removed'})
            else:
                rows.extend(differences(before[key], after[key], name))
        return rows
    return [] if before == after else [{'field': prefix, 'before': before, 'current': after, 'change': 'changed'}]


def traceability(doc):
    rows, gaps = [], []
    used = set()
    for req in doc.get('requirements', []):
        linked = [o for o in doc.get('obligations', []) if req['id'] in o.get('requirements', [])]
        rows.append({'id': req['id'], 'validation': req.get('validation'),
                     'obligations': [o['id'] for o in linked],
                     'artifacts': sorted({a for o in linked for a in o.get('artifacts', [])}),
                     'checks': [o['id'] + '/' + c['id'] for o in linked for c in o.get('checks', [])]})
        if not linked:
            gaps.append({'id': 'orphan:' + req['id'], 'question': 'Requirement has no declared obligation'})
    artifacts = {a['id'] for a in doc.get('artifacts', [])}
    requirements = {r['id'] for r in doc.get('requirements', [])}
    obligations = {o['id'] for o in doc.get('obligations', [])}
    for o in doc.get('obligations', []):
        used.update(o.get('artifacts', []))
        for field, available in [('artifacts', artifacts), ('requirements', requirements), ('dependsOn', obligations)]:
            for ident in o.get(field, []):
                if ident not in available:
                    gaps.append({'id': f'broken:{o["id"]}:{field}:{ident}', 'question': 'Unknown declared link',
                                 'obligation': o['id'], 'field': field, 'target': ident})
    for ident in sorted(artifacts - used):
        gaps.append({'id': 'unlinked:' + ident, 'question': 'Artifact not linked to an obligation; review its role'})
    return rows, gaps


def collect(task, ledger=None, repo=ROOT, mapping=None):
    start = time.perf_counter()
    task, repo = Path(task).resolve(), Path(repo).resolve()
    if not task.is_dir():
        raise ValueError('Task must be an existing directory')
    result = {'schemaVersion': VERSION, 'type': 'skill-observability-snapshot', 'createdAt': now(),
              'task': str(task), 'repository': {'path': str(repo), 'revision': git(repo, 'rev-parse', 'HEAD'),
              'dirty': git(repo, 'status', '--porcelain')}, 'tool': fingerprint(Path(__file__), repo),
              'interpretation': LIMITS, 'decisions': [], 'assurance': {'state': 'ledger-free', 'result': None}}
    for section in SECTIONS:
        result[section] = []
    result['skills'], result['handoffs'], result['sources'] = routing(repo)
    for name, path in [('assurance-tool', Path(A.__file__)),
                       ('authoring-tool', ROOT / 'scripts/skill_observability_authoring.py'),
                       ('capture-tool', ROOT / 'scripts/skill_observability_capture.py'),
                       ('navigator-template', ROOT / 'scripts/skill_observability_view.html')]:
        result['sources'].append({'id': name, **fingerprint(path, repo)})
    explicit = ledger is not None
    ledger = Path(ledger).resolve() if explicit else task / 'ledger.json'
    if explicit and ledger.parent != task:
        raise ValueError('Ledger must be directly within task directory')
    if explicit or ledger.exists():
        result['ledger'] = str(ledger)
        if not ledger.exists():
            result['assurance'] = {'state': 'missing-ledger', 'result': None}
        else:
            result['sources'].append({'id': 'ledger', **fingerprint(ledger, repo)})
            parsed = False
            try:
                doc = read(ledger)
                parsed = True
                try:
                    A.validate(doc, task)
                except (ValueError, KeyError, TypeError, AttributeError) as exc:
                    result['assurance'] = {'state': 'malformed-ledger', 'result': None, 'error': str(exc)}
                    result['gaps'].append({'id': 'ledger-invalid', 'question': str(exc)})
                else:
                    for section in ('requirements', 'artifacts', 'obligations'):
                        result[section] = doc[section]
                    result['decisions'] = doc['decisions']
                    result['traceability'], result['gaps'] = traceability(doc)
                    if (task / '.assurance').is_symlink():
                        raise ValueError('Assurance directory cannot be a symlink')
                    admission = A.assess(doc, task, ledger)
                    result['assurance'] = {'state': 'assessed', 'result': admission}
                    current = {}
                    for row in admission['checks']:
                        ident, check_id = row['obligation'], row['check']
                        receipt = task / '.assurance' / (A.digest([ident, check_id]) + '.json')
                        item = {**row, 'id': ident + '/' + check_id, 'receipt': str(receipt), 'differences': []}
                        if receipt.exists():
                            report = read(receipt)
                            key = A.digest(report)
                            if not any(b['id'] == key for b in result['bodies']):
                                result['bodies'].append({'id': key, 'kind': 'assurance-receipt', 'value': report})
                            item['body'] = key
                            result['sources'].append({'id': item['id'] + ':receipt', **fingerprint(receipt, repo)})
                            if row['status'] == 'stale':
                                try:
                                    if ident not in current:
                                        current[ident] = A.snapshot(doc, task, ledger, ident)
                                    check = next(c for o in doc['obligations'] if o['id'] == ident
                                                 for c in o['checks'] if c['id'] == check_id)
                                    expected = {'inputs': current[ident], 'obligation': ident, 'check': check_id,
                                                'kind': check['kind'], 'leanContext': A.lean_context() if check['kind'] == 'proof' else None,
                                                'executable': A.executable(['lake'] if check['kind'] == 'proof' else check['argv'], task)}
                                    item['differences'] = differences({k: report.get(k) for k in expected}, expected)
                                except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
                                    item['explanationError'] = str(exc)
                        result['checks'].append(item)
            except json.JSONDecodeError as exc:
                result['assurance'] = {'state': 'tooling-error' if parsed else 'malformed-ledger', 'result': None, 'error': str(exc)}
            except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
                result['assurance'] = {'state': 'tooling-error', 'result': None, 'error': str(exc)}
    try:
        for relative in A.inventory(task, ledger):
            result['sources'].append({'id': 'task:' + relative, **fingerprint(A.local(task, relative), repo)})
    except (ValueError, OSError) as exc:
        result['gaps'].append({'id': 'inventory-error', 'question': str(exc)})
    import skill_observability_capture as C
    try:
        events, span_rows, attempts, errors = C.load(task)
        result['events'], result['spans'], result['attempts'] = events, span_rows, attempts
        for span in span_rows:
            matched = next((s for s in result['skills'] if s['path'] == span['skill']['path']), None)
            span['expectedSkill'] = matched['id'] if matched else None
            span['expectedHandoffs'] = matched['handoffs'] if matched else []
            span['routingInterpretation'] = 'Incident expected handoffs are policy context only; no observed traversal or policy verdict is inferred.'
        result['gaps'].extend(errors)
        capture_dir = C.directory(task)
        for name in ('events.jsonl', 'attempts.jsonl'):
            path = capture_dir / name
            if path.is_file() and not path.is_symlink():
                result['sources'].append({'id': 'capture:' + name, **fingerprint(path, repo)})
        for attempt in attempts:
            path = A.local(capture_dir, attempt['receipt']['path'])
            body = read(path); key = A.digest(body); attempt['body'] = key
            if not any(b['id'] == key for b in result['bodies']):
                result['bodies'].append({'id': key, 'kind': 'historical-assurance-receipt', 'value': body})
            result['sources'].append({'id': 'attempt:' + attempt['id'], **fingerprint(path, repo)})
        result['capture'] = {'state': 'partial' if errors or any(s['status'] in {'incomplete', 'invalid'} for s in span_rows)
                             else 'recorded' if events else 'unavailable',
                             'history': 'recorded' if attempts else 'unavailable',
                             'interpretation': 'Opt-in records only. Coverage outside recorded boundaries is unknown. Expected routing is separate; no policy violations inferred.'}
    except (ValueError, KeyError, TypeError, OSError) as exc:
        result['capture'] = {'state': 'error', 'error': str(exc), 'history': 'unavailable'}
    mapping = (Path(mapping) if mapping is not None else task / 'observability-map.json').resolve()
    if mapping.parent != task:
        raise ValueError('Authoring map must be directly within task directory')
    U.collect(result, task, repo, mapping, read, fingerprint)
    result['collectionSeconds'] = time.perf_counter() - start
    return result


def validate_snapshot(doc):
    if not isinstance(doc, dict) or doc.get('schemaVersion') != VERSION or doc.get('type') != 'skill-observability-snapshot':
        raise ValueError('Expected skill-observability-snapshot schemaVersion 1')
    for key in ('task', 'createdAt'):
        if not isinstance(doc.get(key), str) or not doc[key]:
            raise ValueError('Missing snapshot field: ' + key)
    for key in ('repository', 'tool', 'assurance', 'capture'):
        if not isinstance(doc.get(key), dict):
            raise ValueError('Missing snapshot object: ' + key)
    if not isinstance(doc.get('decisions'), list):
        raise ValueError('Missing snapshot decisions')
    for section in SECTIONS:
        if section in U.SECTIONS and section not in doc:
            doc[section] = []  # Additive extension: pre-authoring version-1 snapshots remain readable.
        rows = doc.get(section)
        if not isinstance(rows, list) or any(not isinstance(r, dict) or not isinstance(r.get('id'), str) for r in rows):
            raise ValueError('Invalid snapshot section: ' + section)
        if len({r['id'] for r in rows}) != len(rows):
            raise ValueError('Duplicate snapshot record ID in ' + section)
    ids = {s['id'] for s in doc['skills']}
    if any(e.get('from') not in ids or e.get('to') not in ids for e in doc['handoffs']):
        raise ValueError('Invalid snapshot handoff endpoint')
    if not isinstance(doc.get('assurance'), dict) or 'state' not in doc['assurance']:
        raise ValueError('Missing assurance state')
    for edge in doc['authoringLinks']:
        if any(edge.get(side + 'Section') not in ('functions', 'tests', 'concepts', 'requirements', 'checks') or
               edge.get(side) not in {r['id'] for r in doc[edge[side + 'Section']]} for side in ('from', 'to')):
            raise ValueError('Invalid authoring link endpoint')
    return doc


def summary(doc):
    return {'schemaVersion': VERSION, 'task': doc['task'], 'assurance': doc['assurance']['state'],
            'admitted': (doc['assurance'].get('result') or {}).get('admitted'),
            'authoring': doc.get('authoring', {}).get('state', 'unavailable'),
            'checks': dict(Counter(r['status'] for r in doc['checks'])),
            'counts': {s: len(doc[s]) for s in SECTIONS if s != 'bodies'},
            'detail': 'query SNAPSHOT SECTION --id ID; full evidence is retained in bodies'}


def page(doc, section, ident=None, status=None, limit=6, max_chars=4000, cursor=None, related=None):
    if section not in SECTIONS or not 1 <= limit <= 1000 or max_chars < 400:
        raise ValueError('Unknown section or invalid limit/budget (minimum 400 characters)')
    endpoint = None
    if related is not None:
        endpoint = related.split(':', 1)
        if section != 'authoringLinks' or len(endpoint) != 2 or endpoint[0] not in ('functions', 'tests', 'concepts', 'requirements', 'checks'):
            raise ValueError('--related requires authoringLinks and SECTION:ID')
    token = A.digest([doc, section, ident, status, related])
    offset = 0
    if cursor:
        signature, number = cursor.rsplit(':', 1)
        if signature != token:
            raise ValueError('Cursor does not match frozen snapshot/query')
        offset = int(number)
    records = [r for r in doc[section] if (ident is None or r['id'] == ident)
               and (status is None or r.get('status') == status)
               and (endpoint is None or any([r.get(side + 'Section'), r.get(side)] == endpoint for side in ('from', 'to')))]
    if offset < 0 or offset > len(records):
        raise ValueError('Cursor offset outside result')
    def envelope(rows):
        next_offset = offset + len(rows)
        return {'section': section, 'records': rows, 'total': len(records), 'returned': len(rows),
                'omitted': len(records) - next_offset, 'nextCursor': token + ':' + str(next_offset) if next_offset < len(records) else None,
                'maxChars': max_chars, 'needsLargerBudget': False}
    rows = []
    for record in records[offset:offset + limit]:
        if len(json.dumps(envelope(rows + [record]), ensure_ascii=False)) > max_chars:
            break
        rows.append(record)
    result = envelope(rows)
    if not rows and offset < len(records):
        candidate = envelope([records[offset]])
        required = len(json.dumps(candidate, ensure_ascii=False))
        while True:
            candidate['maxChars'] = required
            size = len(json.dumps(candidate, ensure_ascii=False))
            if size <= required:
                break
            required = size
        result.update(needsLargerBudget=True, blockedRecord=records[offset]['id'], requiredChars=required)
    if len(json.dumps(result, ensure_ascii=False)) > max_chars:
        raise ValueError('Budget smaller than query metadata; increase --max-chars')
    return result


def export(task, destination, ledger=None, repo=ROOT, mapping=None):
    task, destination = Path(task).resolve(), Path(destination).resolve()
    if destination.exists():
        raise ValueError('Output exists; choose a new snapshot file')
    if destination.is_relative_to(task):
        raise ValueError('Snapshot output must be outside inspected task')
    doc = collect(task, ledger, repo, mapping)
    validate_snapshot(doc)
    consumed = {r['path'] for r in doc['sources']} | {str(Path(__file__).resolve())}
    if str(destination) in consumed:
        raise ValueError('Output would overwrite a consumed source')
    write(destination, doc)
    return doc


def navigate(doc, destination):
    validate_snapshot(doc)
    if Path(destination).exists():
        raise ValueError('Output exists; choose a new HTML file')
    if Path(destination).resolve().is_relative_to(Path(doc['task']).resolve()):
        raise ValueError('HTML output must be outside inspected task')
    template = (ROOT / 'scripts/skill_observability_view.html').read_text()
    payload = json.dumps(doc, ensure_ascii=False).replace('<', '\\u003c')
    Path(destination).write_text(template.replace('/*SNAPSHOT*/null', payload))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    s = sub.add_parser('snapshot'); s.add_argument('task', type=Path); s.add_argument('--ledger', type=Path); s.add_argument('--out', required=True, type=Path); s.add_argument('--mapping', type=Path)
    q = sub.add_parser('query'); q.add_argument('snapshot', type=Path); q.add_argument('section', choices=SECTIONS)
    q.add_argument('--id'); q.add_argument('--status'); q.add_argument('--limit', type=int, default=6)
    q.add_argument('--max-chars', type=int, default=4000); q.add_argument('--cursor'); q.add_argument('--related', help='typed endpoint SECTION:ID for authoringLinks')
    n = sub.add_parser('html'); n.add_argument('snapshot', type=Path); n.add_argument('--out', required=True, type=Path)
    args = p.parse_args(argv)
    try:
        if args.command == 'snapshot':
            result = summary(export(args.task, args.out, args.ledger, mapping=args.mapping)); result['snapshot'] = str(args.out)
        else:
            doc = validate_snapshot(read(args.snapshot))
            if args.command == 'query':
                result = page(doc, args.section, args.id, args.status, args.limit, args.max_chars, args.cursor, args.related)
            else:
                if args.out.resolve() == args.snapshot.resolve() or args.out.resolve().is_relative_to(Path(doc['task'])):
                    raise ValueError('HTML output must be outside task and distinct from snapshot')
                navigate(doc, args.out); result = {'html': str(args.out), 'source': str(args.snapshot)}
        print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
        return 0
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
        print(json.dumps({'error': str(exc)}), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
