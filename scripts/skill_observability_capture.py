#!/usr/bin/env python3
"""Explicit, optional local telemetry. This module has no automatic execution hooks."""
import argparse
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import sys
import time
import uuid

import assurance as A
import skill_observability as O

BAD_OUTCOMES = {'blocked', 'skipped', 'cancelled', 'interrupted', 'error'}
OUTCOMES = BAD_OUTCOMES | {'passed', 'failed', 'completed', 'started'}
ORIGINS = {'agent-declared', 'tool-observed', 'reconstructed'}


def directory(task):
    task = Path(task).resolve()
    result = task / '.assurance/observability'
    for path in (task / '.assurance', result):
        if path.is_symlink():
            raise ValueError('Telemetry directories cannot be symlinks')
    return result


@contextmanager
def locked(task):
    root = directory(task)
    root.mkdir(parents=True, exist_ok=True)
    path = root / 'lock'
    if path.is_symlink():
        raise ValueError('Telemetry lock cannot be a symlink')
    with path.open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield root
        fcntl.flock(lock, fcntl.LOCK_UN)


def validate_event(record):
    if not isinstance(record, dict) or record.get('schemaVersion') != 1:
        raise ValueError('Unknown or malformed event schemaVersion')
    for key in ('id', 'taskId', 'runId', 'spanId', 'timestamp', 'outcome', 'kind', 'origin', 'boundary'):
        if not isinstance(record.get(key), str) or not record[key]:
            raise ValueError('Event requires ' + key)
    if record['origin'] not in ORIGINS or record['kind'] not in {'start', 'end', 'note'}:
        raise ValueError('Invalid event origin or kind')
    if record['boundary'] not in {'skill', 'check'} or record['outcome'] not in OUTCOMES:
        raise ValueError('Invalid event boundary or outcome')
    if (record['kind'] == 'start') != (record['outcome'] == 'started'):
        raise ValueError('Only a start event may have outcome started')
    if record['outcome'] in BAD_OUTCOMES and not record.get('reason'):
        raise ValueError('Blocked/skipped/cancelled/interrupted/error events require a reason')
    if record.get('parentId') is not None and not isinstance(record['parentId'], str):
        raise ValueError('Invalid parent ID')
    skill = record.get('skill')
    if not isinstance(skill, dict) or not isinstance(skill.get('path'), str) or not skill.get('path'):
        raise ValueError('Event requires relative skill path')
    if Path(skill['path']).is_absolute() or '..' in Path(skill['path']).parts:
        raise ValueError('Skill path must be relative without traversal')
    if not isinstance(skill.get('sha256'), str) or len(skill['sha256']) != 64:
        raise ValueError('Event requires skill content hash')
    for key in ('obligations', 'artifacts'):
        if not isinstance(record.get(key), list):
            raise ValueError('Event requires ' + key + ' list')
    if any(not isinstance(i, str) for i in record['obligations']):
        raise ValueError('Invalid obligation IDs')
    for artifact in record['artifacts']:
        if not isinstance(artifact, dict) or not isinstance(artifact.get('path'), str) or not isinstance(artifact.get('sha256'), str):
            raise ValueError('Artifact reference requires path and hash')
        if Path(artifact['path']).is_absolute() or '..' in Path(artifact['path']).parts:
            raise ValueError('Artifact reference must be relative')
    elapsed = record.get('durationSeconds')
    if elapsed is not None and (type(elapsed) not in (int, float) or elapsed < 0 or not __import__('math').isfinite(elapsed)):
        raise ValueError('Invalid measured duration')
    if elapsed is not None and not (record['origin'] == 'tool-observed' and record['kind'] == 'end'):
        raise ValueError('Only observed ends may report measured duration')
    return record


def records(path):
    if not path.exists():
        return [], []
    if path.is_symlink():
        return [], [{'id': 'capture-symlink', 'question': 'Capture log cannot be a symlink'}]
    rows, errors, seen = [], [], set()
    with path.open() as stream:
        for number, line in enumerate(stream, 1):
            try:
                row = validate_event(json.loads(line))
                if row['id'] in seen:
                    raise ValueError('Duplicate event ID')
                seen.add(row['id']); rows.append(row)
            except (ValueError, KeyError, TypeError) as exc:
                errors.append({'id': 'event-line:' + str(number), 'question': str(exc), 'line': number})
    return rows, errors


def append_unlocked(root, record):
    validate_event(record)
    path = root / 'events.jsonl'
    rows, errors = records(path)
    if errors:
        raise ValueError('Existing event log malformed; preserve it and use a new task capture')
    if any(r['id'] == record['id'] for r in rows):
        raise ValueError('Duplicate event ID')
    same = [r for r in rows if r['runId'] == record['runId'] and r['spanId'] == record['spanId']]
    if record['kind'] == 'start' and same:
        raise ValueError('Span ID already recorded')
    if record['kind'] == 'end':
        starts = [r for r in same if r['kind'] == 'start']
        if len(starts) != 1 or any(r['kind'] == 'end' for r in same):
            raise ValueError('End requires exactly one unclosed start')
        start = starts[0]
        for key in ('skill', 'origin', 'boundary', 'parentId'):
            if start.get(key) != record.get(key):
                raise ValueError('End/start mismatch: ' + key)
    if record.get('parentId') and not any(r['spanId'] == record['parentId'] and r['runId'] == record['runId']
                                        and r['kind'] == 'start' for r in rows):
        raise ValueError('Parent must identify a recorded start in this run')
    with path.open('a') as stream:
        stream.write(json.dumps(record, ensure_ascii=False, separators=(',', ':')) + '\n')
        stream.flush(); os.fsync(stream.fileno())
    return record


def make_event(task, skill, kind, outcome, run_id=None, span_id=None, parent=None, origin='agent-declared',
               boundary='skill', reason=None, obligations=None, artifacts=None, repo=O.ROOT, **extra):
    relative = str(Path(skill))
    path = A.local(Path(repo), relative)
    record = {'schemaVersion': 1, 'id': str(uuid.uuid4()),
              'taskId': Path(task).name + ':' + A.digest(str(Path(task).resolve()))[:12],
              'runId': run_id or str(uuid.uuid4()), 'spanId': span_id or str(uuid.uuid4()), 'parentId': parent,
              'skill': {'path': relative, 'sha256': A.file_hash(path)}, 'kind': kind,
              'boundary': boundary, 'timestamp': O.now(), 'origin': origin, 'outcome': outcome,
              'reason': reason, 'obligations': obligations or [], 'artifacts': artifacts or [], **extra}
    return validate_event(record)


def declare(task, skill, action, outcome=None, reason=None, **kwargs):
    kind = {'enter': 'start', 'exit': 'end', 'note': 'note'}[action]
    row = make_event(task, skill, kind, 'started' if kind == 'start' else outcome or 'completed', reason=reason, **kwargs)
    with locked(task) as root:
        append_unlocked(root, row)
    return {'event': row['id'], 'runId': row['runId'], 'spanId': row['spanId'], 'origin': row['origin'],
            'events': str(directory(task) / 'events.jsonl')}


def spans(events):
    groups = {}
    for event in events:
        key = (event['runId'], event['spanId'])
        groups.setdefault(key, []).append(event)
    result = []
    for (run, span), rows in groups.items():
        if all(r['kind'] == 'note' for r in rows):
            continue  # Notes remain in the ordered event view; they assert no span boundary.
        starts = [r for r in rows if r['kind'] == 'start']
        ends = [r for r in rows if r['kind'] == 'end']
        end = ends[0] if len(ends) == 1 else None
        valid = len(starts) == 1 and len(ends) <= 1 and (not end or
                rows.index(starts[0]) < rows.index(end) and all(starts[0].get(k) == end.get(k)
                for k in ('skill', 'origin', 'boundary', 'parentId')))
        result.append({'id': run + '/' + span, 'runId': run, 'spanId': span,
                       'parentId': rows[0].get('parentId'), 'skill': rows[0]['skill'], 'origin': rows[0]['origin'],
                       'status': end['outcome'] if valid and end else 'incomplete' if valid else 'invalid',
                       'durationSeconds': end.get('durationSeconds') if valid and end else None,
                       'events': [e['id'] for e in rows],
                       'obligations': sorted({i for r in rows for i in r['obligations']}),
                       'interpretation': 'Recorded span only; unknown duration is not zero; absent events do not prove a policy violation.'})
    return result


def load(task):
    root = directory(task)
    events, errors = records(root / 'events.jsonl')
    attempts = []
    path = root / 'attempts.jsonl'
    if path.exists():
        if path.is_symlink():
            errors.append({'id': 'attempt-symlink', 'question': 'Attempt log cannot be a symlink'})
        else:
            seen = set()
            for number, line in enumerate(path.read_text().splitlines(), 1):
                try:
                    row = json.loads(line)
                    if (not isinstance(row, dict) or row.get('schemaVersion') != 1 or not row.get('id')
                            or row['id'] in seen or not isinstance(row.get('receipt'), dict)):
                        raise ValueError('Malformed/unknown attempt record')
                    seen.add(row['id'])
                    body = A.local(root, row['receipt']['path'])
                    if not body.is_file() or A.file_hash(body) != row['receipt']['sha256']:
                        raise ValueError('Archived receipt missing or changed')
                    attempts.append(row)
                except (ValueError, KeyError, TypeError, OSError) as exc:
                    errors.append({'id': 'attempt-line:' + str(number), 'question': str(exc)})
    return events, spans(events), attempts, errors


def archive_unlocked(root, report, attempt_id, run_id, span_id):
    body = (json.dumps(report, ensure_ascii=False, indent=2) + '\n').encode()
    digest = __import__('hashlib').sha256(body).hexdigest()
    target = root / 'receipts' / (digest + '.json')
    if target.parent.is_symlink():
        raise ValueError('Receipt archive directory cannot be a symlink')
    target.parent.mkdir(exist_ok=True)
    if target.exists():
        if target.is_symlink() or target.read_bytes() != body:
            raise ValueError('Archive content collision/change')
    else:
        with target.open('xb') as stream:
            stream.write(body)
    path = root / 'attempts.jsonl'
    if path.is_symlink():
        raise ValueError('Attempt manifest cannot be a symlink')
    previous = [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []
    previous = [r for r in previous if r['obligation'] == report['obligation'] and r['check'] == report['check']]
    row = {'schemaVersion': 1, 'id': attempt_id, 'runId': run_id, 'spanId': span_id,
           'obligation': report['obligation'], 'check': report['check'], 'kind': report['kind'],
           'exitCode': report['exitCode'], 'checkedAt': report['checkedAt'], 'inputDigest': A.digest(report['inputs']),
           'receipt': {'path': str(target.relative_to(root)), 'sha256': digest},
           'supersedes': previous[-1]['id'] if previous else None,
           'interpretation': 'Historical attempt; current assurance receipt alone determines admission.'}
    with path.open('a') as stream:
        stream.write(json.dumps(row, separators=(',', ':')) + '\n'); stream.flush(); os.fsync(stream.fileno())
    return row


def execute(ledger, obligation, check_id, skill='ai/skills/mathematical-tests/SKILL.md', timeout=120, run_id=None, parent=None):
    """Execute only an explicitly selected assurance check; preserve its gate semantics."""
    if timeout <= 0:
        raise ValueError('timeout must be positive')
    ledger = Path(ledger).resolve(); task = ledger.parent
    doc = O.read(ledger)
    A.validate(doc, task)
    selected = next(o for o in doc['obligations'] if o['id'] == obligation)
    if not any(c['id'] == check_id for c in selected['checks']):
        raise ValueError('Unknown selected check')
    attempt_id = str(uuid.uuid4())
    start = make_event(task, skill, 'start', 'started', run_id=run_id, parent=parent,
                       origin='tool-observed', boundary='check', obligations=[obligation], attemptId=attempt_id)
    telemetry_errors = []
    def record(callback):
        try:
            with locked(task) as root:
                return callback(root)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            telemetry_errors.append(str(exc))
    # Telemetry writes serialize; external assurance writers remain outside this lock.
    start_time = time.perf_counter()
    try:
        record(lambda root: append_unlocked(root, start))
        start_time = time.perf_counter()
        report = A.run_check(doc, task, ledger, obligation, check_id, timeout)
        elapsed = time.perf_counter() - start_time
        receipt = task / '.assurance' / (A.digest([obligation, check_id]) + '.json')
        def archive(root):
            if O.read(receipt) != report:
                raise ValueError('Current receipt changed before archive; result not archived')
            return archive_unlocked(root, report, attempt_id, start['runId'], start['spanId'])
        archived = record(archive)
        outcome = 'passed' if report['exitCode'] == 0 else 'failed'
        end = {**start, 'id': str(uuid.uuid4()), 'kind': 'end', 'timestamp': O.now(), 'outcome': outcome,
               'durationSeconds': elapsed, 'currentReceipt': str(receipt.relative_to(task)),
               'receipt': '.assurance/observability/' + archived['receipt']['path'] if archived else None,
               'artifacts': [{'path': '.assurance/observability/' + archived['receipt']['path'],
                              'sha256': archived['receipt']['sha256']}] if archived else [],
               'exitCode': report['exitCode']}
        record(lambda root: append_unlocked(root, end))
        return {'attemptId': attempt_id, 'runId': start['runId'], 'spanId': start['spanId'],
                'exitCode': report['exitCode'], 'outcome': outcome, 'receipt': str(receipt),
                'durationSeconds': elapsed, 'telemetryErrors': telemetry_errors}, 0 if report['exitCode'] == 0 else 1
    except (KeyboardInterrupt, Exception) as exc:
        # A hard kill cannot reach here and leaves a start without an end.
        outcome = 'interrupted' if isinstance(exc, KeyboardInterrupt) else 'error'
        end = {**start, 'id': str(uuid.uuid4()), 'kind': 'end', 'timestamp': O.now(), 'outcome': outcome,
               'reason': str(exc) or outcome, 'durationSeconds': time.perf_counter() - start_time}
        record(lambda root: append_unlocked(root, end))
        if isinstance(exc, KeyboardInterrupt):
            return {'outcome': outcome, 'telemetryErrors': telemetry_errors}, 130
        return {'outcome': 'tooling-error', 'error': str(exc), 'telemetryErrors': telemetry_errors}, 2


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    d = sub.add_parser('declare'); d.add_argument('task', type=Path); d.add_argument('action', choices=['enter', 'exit', 'note'])
    d.add_argument('--skill', required=True); d.add_argument('--run'); d.add_argument('--span'); d.add_argument('--parent')
    d.add_argument('--outcome', choices=sorted(OUTCOMES - {'started'})); d.add_argument('--reason')
    d.add_argument('--obligation', action='append', default=[])
    r = sub.add_parser('run'); r.add_argument('ledger', type=Path); r.add_argument('obligation'); r.add_argument('check_id')
    r.add_argument('--skill', default='ai/skills/mathematical-tests/SKILL.md'); r.add_argument('--timeout', type=int, default=120)
    r.add_argument('--run'); r.add_argument('--parent')
    args = p.parse_args()
    try:
        if args.command == 'declare':
            if args.action == 'exit' and (not args.run or not args.span):
                raise ValueError('Exit requires --run and --span from entry')
            result = declare(args.task, args.skill, args.action, args.outcome, args.reason,
                             run_id=args.run, span_id=args.span, parent=args.parent, obligations=args.obligation)
            code = 0
        else:
            result, code = execute(args.ledger, args.obligation, args.check_id, args.skill, args.timeout, args.run, args.parent)
        print(json.dumps(result, ensure_ascii=False, separators=(',', ':'))); return code
    except (ValueError, KeyError, TypeError, OSError, StopIteration) as exc:
        print(json.dumps({'error': str(exc)}), file=sys.stderr); return 2


if __name__ == '__main__':
    sys.exit(main())
