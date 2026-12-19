#!/usr/bin/env python3
"""Explicit work-item capture and a read-only loopback skill browser."""
import errno
import argparse
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import sys
import uuid

import skill_observability as O
import skill_observability_capture as C

TRANSITIONS = {
    'planned': {'running', 'cancelled'},
    'running': {'blocked', 'completed', 'failed', 'cancelled'},
    'blocked': {'planned', 'cancelled'},
    'failed': {'planned', 'cancelled'},
    'completed': set(), 'cancelled': set(),
}


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Expected a nonempty string')
    return value


def plan_items(items):
    if not isinstance(items, list):
        raise ValueError('Plan items must be a list')
    result = {}
    for item in items:
        if not isinstance(item, dict):
            raise ValueError('Plan item must be an object')
        ident = text(item.get('id'))
        if ident in result:
            raise ValueError('Duplicate item ID')
        text(item.get('label'))
        deps = item.get('requires', [])
        if not isinstance(deps, list) or any(not isinstance(d, str) for d in deps):
            raise ValueError('requires must be a list of IDs')
        skill = item.get('skill')
        if skill is not None and (not isinstance(skill, str) or not skill or Path(skill).is_absolute() or '..' in Path(skill).parts):
            raise ValueError('Skill must be a relative path')
        result[ident] = {**item, 'requires': deps, 'status': 'planned', 'evidenceStatus': 'unknown'}
    # Iterative topological elimination avoids recursion limits on long plans.
    pending = {k: set(v['requires']) for k, v in result.items()}
    if any(d not in result for ds in pending.values() for d in ds):
        raise ValueError('Missing prerequisite')
    while pending:
        ready = {k for k, ds in pending.items() if not ds}
        if not ready:
            raise ValueError('Dependency cycle')
        pending = {k: ds - ready for k, ds in pending.items() if k not in ready}
    return result


def apply(state, row):
    """Validate a record completely before committing its new state."""
    if not isinstance(row, dict) or row.get('schemaVersion') != 1:
        raise ValueError('Unsupported work schema')
    ident = text(row.get('id'))
    if ident in state['eventIds']:
        raise ValueError('Duplicate work event ID')
    text(row.get('timestamp')); text(row.get('reason'))
    if row.get('origin') not in {'agent-declared', 'reconstructed'}:
        raise ValueError('Invalid work origin')
    causes = row.get('causes', [])
    if not isinstance(causes, list) or any(not isinstance(c, str) or c not in state['eventIds'] for c in causes):
        raise ValueError('Causal predecessor is absent from prefix')
    revision = text(row.get('revision'))
    kind = row.get('kind')
    items = state['items']
    if kind == 'plan':
        if revision in state['revisions']:
            raise ValueError('Plan revision already exists')
        items = plan_items(row.get('items'))
        for item in items.values():
            item['origin'] = row['origin']
    else:
        if revision != state['revision']:
            raise ValueError('Command requires current plan revision')
        if kind == 'transition':
            item = items.get(row.get('item'))
            if item is None or row.get('status') not in TRANSITIONS[item['status']]:
                raise ValueError('Invalid work transition')
            if row['status'] == 'running' and any(items[d]['status'] != 'completed' for d in item['requires']):
                raise ValueError('Prerequisites are not completed')
        elif kind == 'handoff':
            if row.get('source') not in items or row.get('target') not in items:
                raise ValueError('Handoff endpoint is absent')
        else:
            raise ValueError('Unknown work event kind')
    if kind == 'plan':
        state['revision'] = revision
        state['items'] = items
        state['revisions'].append(revision)
    elif kind == 'transition':
        items[row['item']]['status'] = row['status']
        items[row['item']]['origin'] = row['origin']
        items[row['item']]['lastEvent'] = ident
    state['eventIds'].append(ident)
    state['events'].append(row)


def load(task):
    state = {'revision': None, 'revisions': [], 'items': {}, 'eventIds': [], 'events': [], 'gaps': []}
    path = C.directory(task) / 'work.jsonl'
    if path.is_symlink():
        state['gaps'].append('Work log cannot be a symlink')
        return state
    try:
        data = path.read_bytes() if path.exists() else b''
        for number, line in enumerate(data.splitlines(keepends=True), 1):
            try:
                if not line.endswith(b'\n'):
                    raise ValueError('Incomplete final record')
                apply(state, json.loads(line))
            except (ValueError, TypeError, KeyError) as exc:
                state['gaps'].append(f'Line {number}: {exc}; suffix not applied')
                break
    except OSError as exc:
        state['gaps'].append(str(exc))
    return state


def record(task, kind, revision, reason, origin='agent-declared', causes=None, **fields):
    row = {**fields, 'schemaVersion': 1, 'id': str(uuid.uuid4()), 'kind': kind,
           'revision': revision, 'timestamp': O.now(), 'reason': reason,
           'origin': origin, 'causes': causes or []}
    with C.locked(task) as root:
        state = load(task)
        if state['gaps']:
            raise ValueError('Damaged work log; preserve it and use a new task capture')
        apply(state, row)
        with (root / 'work.jsonl').open('a') as stream:
            stream.write(json.dumps(row, ensure_ascii=False) + '\n')
            stream.flush(); os.fsync(stream.fileno())
    return row


def snapshot(tasks):
    result = []
    for task in tasks:
        try:
            state = load(task)
        except (ValueError, OSError) as exc:
            state = {'revision': None, 'revisions': [], 'items': {}, 'events': [], 'gaps': [str(exc)]}
        try:
            evidence = O.collect(task)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            evidence = {'error': str(exc)}
        title = task.name
        try:
            for line in (task / 'README.md').read_text(encoding='utf-8').splitlines():
                if line.startswith('# ') and line[2:].strip():
                    title = line[2:].strip()
                    break
        except (OSError, UnicodeError):
            pass
        result.append({'path': str(task), 'name': title, 'work': state, 'evidence': evidence})
    payload = {'schemaVersion': 1, 'tasks': result}
    payload['version'] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    return payload


def server(tasks, port=0):
    if type(port) is not int or not 0 <= port <= 65535:
        raise ValueError('Port must be an integer from 0 through 65535')
    tasks = [Path(t).resolve(strict=True) for t in tasks]
    if any(not t.is_dir() for t in tasks):
        raise ValueError('Task must be a directory')
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            # Reject foreign Host values, including DNS rebinding requests.
            host = self.headers.get('Host', '')
            expected = f'127.0.0.1:{self.server.server_port}'
            if host not in {expected, f'localhost:{self.server.server_port}'}:
                self.send_error(403); return
            if self.path == '/':
                body = Path(__file__).with_name('skill_observability_live.html').read_bytes()
                content_type = 'text/html; charset=utf-8'
            elif self.path == '/api/state':
                body = json.dumps(snapshot(tasks), ensure_ascii=False).encode()
                content_type = 'application/json; charset=utf-8'
            else:
                self.send_error(404); return
            self.send_response(200)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'")
            self.end_headers(); self.wfile.write(body)

        def log_message(self, *args):
            pass
    candidates = range(port, 65536) if port else [0]
    for candidate in candidates:
        try:
            return ThreadingHTTPServer(('127.0.0.1', candidate), Handler)
        except OSError as exc:
            if exc.errno != errno.EADDRINUSE or candidate == 65535 or port == 0:
                raise



def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    for name in ['plan', 'transition', 'handoff']:
        sub = subs.add_parser(name)
        sub.add_argument('task', type=Path)
        sub.add_argument('--revision', required=True)
        sub.add_argument('--reason', required=True)
        sub.add_argument('--origin', choices=['agent-declared', 'reconstructed'], default='agent-declared')
        sub.add_argument('--cause', action='append', default=[])
        if name == 'plan':
            sub.add_argument('--file', type=Path, required=True, help='JSON list of items')
        elif name == 'transition':
            sub.add_argument('--item', required=True)
            sub.add_argument('--status', choices=list(TRANSITIONS), required=True)
        else:
            sub.add_argument('--source', required=True); sub.add_argument('--target', required=True)
    sub = subs.add_parser('serve'); sub.add_argument('tasks', nargs='+', type=Path)
    sub.add_argument('--port', type=int, default=8765, help='Starting port; busy ports advance to the next port (0: OS-selected)')
    sub = subs.add_parser('status'); sub.add_argument('task', type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == 'serve':
            with server(args.tasks, args.port) as http:
                print(json.dumps({'url': f'http://127.0.0.1:{http.server_port}/', 'mode': 'read-only'}), flush=True)
                http.serve_forever()
        elif args.command == 'status':
            print(json.dumps(load(args.task), ensure_ascii=False))
        else:
            fields = {'items': json.loads(args.file.read_text())} if args.command == 'plan' else (
                {'item': args.item, 'status': args.status} if args.command == 'transition' else
                {'source': args.source, 'target': args.target})
            print(json.dumps(record(args.task, args.command, args.revision, args.reason, args.origin, args.cause, **fields)))
        return 0
    except KeyboardInterrupt:
        return 130
    except (ValueError, TypeError, KeyError, OSError) as exc:
        print(json.dumps({'error': str(exc)}), file=sys.stderr); return 2


if __name__ == '__main__':
    sys.exit(main())
