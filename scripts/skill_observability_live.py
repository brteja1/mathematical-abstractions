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
from urllib.parse import urlsplit, parse_qs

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


CONTEXT_SECTIONS = ('specification', 'review', 'implemented', 'pending')


def context_sections(sections):
    if not isinstance(sections, dict) or set(sections) != set(CONTEXT_SECTIONS):
        raise ValueError('Context requires specification, review, implemented and pending lists')
    ids = set()
    for section, entries in sections.items():
        if not isinstance(entries, list):
            raise ValueError('Context section must be a list')
        for entry in entries:
            if not isinstance(entry, dict):
                raise ValueError('Context entry must be an object')
            ident = text(entry.get('id'))
            if ident in ids:
                raise ValueError('Duplicate context entry ID')
            ids.add(ident)
            text(entry.get('title')); text(entry.get('explanation'))
            if 'source' in entry:
                text(entry['source'])
            if section == 'review':
                if entry.get('status') not in ('pending', 'resolved'):
                    raise ValueError('Review requires pending or resolved status')
                if entry['status'] == 'resolved':
                    text(entry.get('decision'))
    return sections


DOCUMENT_LIMIT = 512 * 1024
DOCUMENT_NAMES = ('requirements', 'design', 'mapping')


def validate_documents(documents):
    if not isinstance(documents, dict) or set(documents) - set(DOCUMENT_NAMES):
        raise ValueError('Unknown document name')
    for document in documents.values():
        if not isinstance(document, dict):
            raise ValueError('Document must be an object')
        text(document.get('path'))
        content = document.get('text')
        if not isinstance(content, str) or len(content.encode('utf-8')) > DOCUMENT_LIMIT:
            raise ValueError('Document must be UTF-8 text within 512 KiB')
        if document.get('sha256') != hashlib.sha256(content.encode('utf-8')).hexdigest():
            raise ValueError('Document fingerprint mismatch')
    return documents


def document_snapshot(path):
    with Path(path).open('rb') as stream:
        data = stream.read(DOCUMENT_LIMIT + 1)
    if len(data) > DOCUMENT_LIMIT:
        raise ValueError('Document exceeds 512 KiB')
    return {'path': str(Path(path).resolve()), 'text': data.decode('utf-8'),
            'sha256': hashlib.sha256(data).hexdigest()}


def apply_context(state, row):
    if row.get('schemaVersion') != 1 or row.get('origin') != 'agent-declared':
        raise ValueError('Unsupported context schema or origin')
    revision = text(row.get('revision'))
    for field in ('timestamp', 'reason', 'id'):
        text(row.get(field))
    if any(r['revision'] == revision or r['id'] == row['id'] for r in state['history']):
        raise ValueError('Duplicate context revision or record ID')
    sections = context_sections(row.get('sections'))
    documents = validate_documents(row.get('documents', {}))
    state.update(revision=revision, sections=sections, documents=documents)
    state['history'].append(row)


def load_context(task):
    state = {'revision': None, 'sections': None, 'history': [], 'gaps': []}
    try:
        path = C.directory(task) / 'context.jsonl'
        if path.is_symlink():
            raise ValueError('Context file cannot be a symlink')
        data = path.read_bytes()
    except FileNotFoundError:
        return state
    except (OSError, ValueError) as exc:
        state['gaps'].append(str(exc)); return state
    for index, line in enumerate(data.splitlines(keepends=True), 1):
        try:
            if not line.endswith(b'\n'):
                raise ValueError('Incomplete context record')
            row = json.loads(line)
            if not isinstance(row, dict):
                raise ValueError('Context record must be an object')
            apply_context(state, row)
        except (ValueError, KeyError, TypeError, UnicodeError) as exc:
            state['gaps'].append(f'Context line {index}: {exc}')
            break
    return state


def record_context(task, revision, reason, sections, documents=None):
    row = {'schemaVersion': 1, 'id': str(uuid.uuid4()), 'revision': revision,
           'timestamp': O.now(), 'reason': reason, 'origin': 'agent-declared',
           'sections': sections, 'documents': documents or {}}
    with C.locked(task) as root:
        state = load_context(task)
        if state['gaps']:
            raise ValueError('Damaged context log; preserve it and use a new task capture')
        apply_context(state, row)
        with (root / 'context.jsonl').open('a', encoding='utf-8') as stream:
            stream.write(json.dumps(row, ensure_ascii=False) + '\n')
            stream.flush(); os.fsync(stream.fileno())
    return row


def project_items(project, items):
    result = plan_items(items)
    root = project / 'sdd-docs/formal-reasoning'
    seen = set()
    for ident, item in result.items():
        text(item.get('goal'))
        acceptance = item.get('acceptance')
        if not isinstance(acceptance, list) or not acceptance:
            raise ValueError('Task requires acceptance conditions')
        for condition in acceptance:
            text(condition)
        raw = item.get('path')
        if raw is None:
            if ident in {'.', '..'} or '/' in ident or '\\' in ident:
                raise ValueError('Default task ID must be a safe path component')
            raw = 'sdd-docs/formal-reasoning/' + ident
        path = Path(text(raw))
        if path.is_absolute() or '..' in path.parts or root not in (project / path).parents:
            raise ValueError('Task path must be below the reasoning root')
        full = project / path
        if any(part.is_symlink() for part in [full, *full.parents] if part != project and project in part.parents):
            raise ValueError('Task path cannot traverse symlinks')
        canonical = str(full.relative_to(project))
        if canonical in seen:
            raise ValueError('Duplicate task path')
        seen.add(canonical)
        item['path'] = canonical
    return result


def apply_project_plan(project, state, row):
    if not isinstance(row, dict) or row.get('schemaVersion') != 1:
        raise ValueError('Unsupported project plan schema')
    revision = text(row.get('revision'))
    text(row.get('reason')); text(row.get('timestamp'))
    if row.get('origin') != 'agent-declared':
        raise ValueError('Invalid project plan origin')
    if revision in state['revisions']:
        raise ValueError('Project plan revision already exists')
    items = project_items(project, row.get('tasks'))
    bindings = dict(state['bindings'])
    for ident, item in items.items():
        path = item['path']
        if (ident in bindings and bindings[ident] != path) or any(k != ident and v == path for k, v in bindings.items()):
            raise ValueError('Task ID and path binding must remain stable')
        bindings[ident] = path
    state.update(revision=revision, tasks=items, bindings=bindings)
    state['revisions'].append(revision)
    state['events'].append(row)


def load_project_plan(project):
    state = {'revision': None, 'revisions': [], 'tasks': {}, 'bindings': {}, 'events': [], 'gaps': []}
    try:
        path = C.directory(project) / 'project-plan.jsonl'
        if path.is_symlink():
            raise ValueError('Project plan cannot be a symlink')
        for number, line in enumerate(path.read_bytes().splitlines(keepends=True) if path.exists() else [], 1):
            try:
                if not line.endswith(b'\n'):
                    raise ValueError('Incomplete final record')
                apply_project_plan(project, state, json.loads(line))
            except (ValueError, TypeError, KeyError) as exc:
                state['gaps'].append(f'Project plan line {number}: {exc}; suffix not applied')
                break
    except (OSError, ValueError, UnicodeError) as exc:
        state['gaps'].append('Project plan: ' + str(exc))
    return state


def record_project_plan(project, revision, reason, tasks):
    project = Path(project).resolve(strict=True)
    if not project.is_dir():
        raise ValueError('Project must be a directory')
    row = {'schemaVersion': 1, 'revision': text(revision), 'reason': text(reason),
           'timestamp': O.now(), 'origin': 'agent-declared', 'tasks': tasks}
    # Reject invalid input before creating even the capture folder.
    project_items(project, tasks)
    with C.locked(project) as root:
        state = load_project_plan(project)
        if state['gaps']:
            raise ValueError('Damaged project plan; preserve it before recovery')
        apply_project_plan(project, state, row)
        with (root / 'project-plan.jsonl').open('a') as stream:
            stream.write(json.dumps(row, ensure_ascii=False) + '\n')
            stream.flush(); os.fsync(stream.fileno())
    return row


def discover(project):
    """Discover task markers without following symlink directories."""
    root = project / 'sdd-docs/formal-reasoning'
    found, gaps = [], []
    if root.is_symlink():
        return [], ['Reasoning root cannot be a symlink']
    def error(exc):
        gaps.append(str(exc))
    for directory, dirs, files in os.walk(root, followlinks=False, onerror=error):
        base = Path(directory)
        dirs[:] = sorted(d for d in dirs if not (base / d).is_symlink() and not d.startswith('.'))
        marker = base / '.assurance/observability/work.jsonl'
        if base != root and (('README.md' in files and not (base / 'README.md').is_symlink()) or marker.is_file() or (base / '.assurance/observability/context.jsonl').is_file()):
            found.append(base.resolve())
    return sorted(set(found)), gaps


def project_graph(project, tasks):
    """Project edges describe stored containment and outcome dependencies only."""
    edges, gaps = [], []
    paths = set(tasks)
    for task in tasks:
        parent = next((p for p in task.parents if p in paths), None)
        if parent:
            edges.append({'id': 'contains:' + str(task), 'source': str(parent),
                          'target': str(task), 'kind': 'contains', 'origin': 'folder nesting'})
    database = project / 'sdd-docs/database/project.json'
    if not database.exists():
        return edges, gaps
    try:
        data = json.loads(database.read_text())
        records = data['records']
        if not isinstance(records, list):
            raise ValueError('records must be a list')
        latest = {}
        for row in records:
            if not isinstance(row, dict) or not isinstance(row.get('id'), str) or not isinstance(row.get('artifact'), str) or not isinstance(row.get('dependsOn'), list) or any(not isinstance(d, str) for d in row['dependsOn']):
                raise ValueError('Invalid project outcome record')
            latest[row['id']] = row
        def owner(row):
            artifact = Path(row['artifact'])
            if artifact.is_absolute() or '..' in artifact.parts:
                return None
            full = project / artifact
            candidates = [t for t in tasks if t in full.parents]
            if candidates:
                return max(candidates, key=lambda t: len(t.parts))
            candidates = [t for t in tasks if artifact.stem == t.name or artifact.stem.startswith(t.name + '-')]
            if candidates:
                # Equal-length matches in separate branches are ambiguous.
                size = max(len(t.name) for t in candidates)
                best = [t for t in candidates if len(t.name) == size]
                if len(best) == 1:
                    return best[0]
            return None
        for ident, row in latest.items():
            target = owner(row)
            for dependency in row['dependsOn']:
                prior = latest.get(dependency)
                source = owner(prior) if prior else None
                if source is None or target is None:
                    gaps.append(f'Unresolved task dependency: {dependency} → {ident}')
                elif source != target:
                    edges.append({'id': f'depends:{dependency}:{ident}', 'source': str(source),
                                  'target': str(target), 'kind': 'prerequisite for',
                                  'origin': 'project database dependsOn',
                                  'records': [dependency, ident]})
    except (OSError, UnicodeError, ValueError, KeyError, TypeError) as exc:
        gaps.append('Project database: ' + str(exc))
    return edges, gaps


def snapshot(tasks, project=None, selected=None):
    gaps = []
    plan = None
    planned = {}
    if project is not None:
        plan = load_project_plan(project)
        planned = {project / t['path']: t for t in plan['tasks'].values()}
        discovered, gaps = discover(project)
        tasks = sorted(set(tasks) | set(discovered) | set(planned))
    result = []
    for task in tasks:
        try:
            state = load(task)
        except (ValueError, OSError) as exc:
            state = {'revision': None, 'revisions': [], 'items': {}, 'events': [], 'gaps': [str(exc)]}
        try:
            evidence = O.collect(task) if project is None or str(task) == selected else {'deferred': True}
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
        result.append({'path': str(task), 'name': planned.get(task, {}).get('label', title), 'work': state, 'evidence': evidence, 'context': load_context(task),
                       'projectPlan': ({**planned[task], 'revision': plan['revision'], 'origin': 'agent-declared'} if task in planned else None)})
    payload = {'schemaVersion': 1, 'tasks': result}
    if project is not None:
        edges, link_gaps = project_graph(project, tasks)
        for ident, item in plan['tasks'].items():
            for dependency in item['requires']:
                edges.append({'id': f'plan:{plan["revision"]}:{dependency}:{ident}',
                              'source': str(project / plan['tasks'][dependency]['path']),
                              'target': str(project / item['path']), 'kind': 'planned prerequisite for',
                              'revision': plan['revision'], 'origin': 'agent-declared project plan'})
        payload['project'] = {'path': str(project), 'name': project.name, 'edges': edges,
                              'plan': plan, 'gaps': gaps + link_gaps + plan['gaps']}
    payload['version'] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    return payload


def server(tasks, port=0, project=None):
    if type(port) is not int or not 0 <= port <= 65535:
        raise ValueError('Port must be an integer from 0 through 65535')
    project = Path(project).resolve(strict=True) if project is not None else None
    if project is not None and not project.is_dir():
        raise ValueError('Project must be a directory')
    tasks = list(dict.fromkeys(Path(t).resolve(strict=True) for t in tasks))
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
            elif urlsplit(self.path).path == '/api/state':
                query = parse_qs(urlsplit(self.path).query)
                if set(query) - {'task'}:
                    self.send_error(400); return
                selected = query.get('task', [None])[0]
                body = json.dumps(snapshot(tasks, project, selected), ensure_ascii=False).encode()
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
    sub = subs.add_parser('context')
    sub.add_argument('task', type=Path)
    sub.add_argument('--revision', required=True)
    sub.add_argument('--reason', required=True)
    sub.add_argument('--file', type=Path, required=True, help='JSON object with four context lists')
    for name in DOCUMENT_NAMES:
        sub.add_argument('--' + name, type=Path, help='Attach a recorded document snapshot')
    sub = subs.add_parser('project-plan')
    sub.add_argument('--project', type=Path, required=True)
    sub.add_argument('--revision', required=True)
    sub.add_argument('--reason', required=True)
    sub.add_argument('--file', type=Path, required=True, help='JSON list of project tasks')
    sub = subs.add_parser('project-plan-status')
    sub.add_argument('--project', type=Path, required=True)
    sub = subs.add_parser('serve'); sub.add_argument('tasks', nargs='*', type=Path)
    sub.add_argument('--project', type=Path, help='Discover all SDD task folders in this project on each update')
    sub.add_argument('--port', type=int, default=8765, help='Starting port; busy ports advance to the next port (0: OS-selected)')
    sub = subs.add_parser('status'); sub.add_argument('task', type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == 'context':
            print(json.dumps(record_context(args.task, args.revision, args.reason, json.loads(args.file.read_text(encoding='utf-8')), {name: document_snapshot(getattr(args, name)) for name in DOCUMENT_NAMES if getattr(args, name)}), ensure_ascii=False))
        elif args.command == 'project-plan':
            print(json.dumps(record_project_plan(args.project, args.revision, args.reason, json.loads(args.file.read_text())), ensure_ascii=False))
        elif args.command == 'project-plan-status':
            print(json.dumps(load_project_plan(args.project.resolve(strict=True)), ensure_ascii=False))
        elif args.command == 'serve':
            if not args.tasks and args.project is None:
                raise ValueError('Supply task folders or --project')
            with server(args.tasks, args.port, args.project) as http:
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
