import errno
import concurrent.futures
import http.client
import json
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import skill_observability_live as L


class LiveTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.task = Path(self.tmp.name)

    def test_document_snapshots_and_revision_history(self):
        source = self.task / 'requirements.md'; source.write_bytes(b'# Requirements\n<unsafe>')
        document = L.document_snapshot(source)
        sections = {k: [] for k in L.CONTEXT_SECTIONS}
        L.record_context(self.task, 'd1', 'attach', sections, {'requirements': document})
        source.write_text('Changed source')
        self.assertEqual(L.load_context(self.task)['documents']['requirements']['text'], '# Requirements\n<unsafe>')
        L.record_context(self.task, 'd2', 'refresh', sections, {'requirements': L.document_snapshot(source)})
        state = L.load_context(self.task)
        self.assertEqual(state['documents']['requirements']['text'], 'Changed source')
        self.assertEqual(state['history'][0]['documents']['requirements'], document)
        with self.assertRaises(ValueError):
            L.record_context(self.task, 'bad', 'bad hash', sections, {'design': dict(document, sha256='wrong')})
        self.assertEqual(L.load_context(self.task)['revision'], 'd2')
        source.write_bytes(b'x' * (L.DOCUMENT_LIMIT + 1))
        with self.assertRaises(ValueError):
            L.document_snapshot(source)
        source.write_bytes(b'\xff')
        with self.assertRaises(UnicodeError):
            L.document_snapshot(source)

    def test_context_revisions_and_damage(self):
        sections = {k: [] for k in L.CONTEXT_SECTIONS}
        sections['review'] = [{'id': 'r', 'title': '<img src=x>', 'explanation': 'Choose scope', 'status': 'pending'}]
        self.assertIsNone(L.load_context(self.task)['sections'])
        L.record_context(self.task, 'c1', 'request', sections)
        self.assertEqual(L.snapshot([self.task])['tasks'][0]['context']['revision'], 'c1')
        sections['review'][0].update(status='resolved', decision='User chose read only', source='session:explicit decision')
        L.record_context(self.task, 'c2', 'report decision', sections)
        state = L.load_context(self.task)
        self.assertEqual(state['history'][0]['sections']['review'][0]['status'], 'pending')
        self.assertEqual(state['sections']['review'][0]['decision'], 'User chose read only')
        with self.assertRaises(ValueError):
            L.record_context(self.task, 'c2', 'duplicate', sections)
        with (L.C.directory(self.task) / 'context.jsonl').open('ab') as stream:
            stream.write(b'{"schemaVersion":1')
        state = L.load_context(self.task)
        self.assertEqual(state['revision'], 'c2'); self.assertTrue(state['gaps'])
        with self.assertRaises(ValueError):
            L.record_context(self.task, 'c3', 'refuse damage', sections)

    def test_context_only_discovery_and_symlink_refusal(self):
        task = self.task / 'sdd-docs/formal-reasoning/context-only'
        sections = {k: [] for k in L.CONTEXT_SECTIONS}
        L.record_context(task, 'c1', 'fixture', sections)
        self.assertIn(task, L.discover(self.task)[0])
        path = L.C.directory(task) / 'context.jsonl'
        saved = path.read_bytes()
        path.unlink()
        target = self.task / 'external-context.jsonl'; target.write_bytes(saved)
        path.symlink_to(target)
        self.assertTrue(L.load_context(task)['gaps'])
        with self.assertRaises(ValueError):
            L.record_context(task, 'c2', 'refuse symlink', sections)
        self.assertEqual(target.read_bytes(), saved)

    def test_context_validation_and_concurrent_writers(self):
        sections = {k: [] for k in L.CONTEXT_SECTIONS}
        bad = dict(sections, review=[{'id': 'r', 'title': 'Review', 'explanation': 'Explain', 'status': 'resolved'}])
        with self.assertRaises(ValueError):
            L.record_context(self.task, 'invalid', 'missing decision', bad)
        self.assertIsNone(L.load_context(self.task)['revision'])
        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
            list(pool.map(lambda i: L.record_context(self.task, str(i), 'concurrent', sections), range(10)))
        self.assertEqual(len(L.load_context(self.task)['history']), 10)
        self.assertFalse(L.load_context(self.task)['gaps'])

    def plan(self, revision='v1', **kw):
        return L.record(self.task, 'plan', revision, 'plan', items=[{'id': 'a', 'label': '<img src=x onerror=alert(1)>'}, {'id': 'b', 'label': 'Review', 'requires': ['a']}], **kw)

    def step(self, item, status, **kw):
        return L.record(self.task, 'transition', 'v1', 'test', item=item, status=status, **kw)

    def project_tasks(self):
        return [{'id': 'design', 'label': 'Design', 'goal': 'Define the interface', 'acceptance': ['Interface reviewed']},
                {'id': 'build', 'label': 'Build', 'goal': 'Implement the interface', 'acceptance': ['Checks pass'], 'requires': ['design']}]

    def test_project_plan_upfront_merge_and_work_link(self):
        project = self.task
        L.record_project_plan(project, 'p1', 'upfront', self.project_tasks())
        a = L.snapshot([], project)
        self.assertEqual(len(a['tasks']), 2)
        self.assertEqual(a['project']['edges'][0]['kind'], 'planned prerequisite for')
        design = project / 'sdd-docs/formal-reasoning/design'
        self.assertFalse(design.exists())
        selected = next(t for t in a['tasks'] if t['projectPlan']['id'] == 'design')
        self.assertEqual(selected['name'], 'Design')
        self.assertFalse(selected['work']['events'])
        L.record(design, 'plan', 'w1', 'start', items=[{'id': 'api', 'label': 'API'}])
        L.record(design, 'transition', 'w1', 'work', item='api', status='running')
        a = L.snapshot([], project, str(design))
        self.assertEqual(len(a['tasks']), 2)
        selected = next(t for t in a['tasks'] if t['projectPlan']['id'] == 'design')
        self.assertEqual(selected['work']['items']['api']['status'], 'running')
        L.record_project_plan(project, 'p2', 'remove undeveloped task', [])
        self.assertEqual(len(L.snapshot([], project)['tasks']), 1)
        self.assertEqual(L.load_project_plan(project)['revisions'], ['p1', 'p2'])

    def test_project_plan_validation_identity_and_damage(self):
        project = self.task
        L.record_project_plan(project, 'p1', 'upfront', self.project_tasks())
        log = L.C.directory(project) / 'project-plan.jsonl'
        before = log.read_bytes()
        bad = []
        for field, value in [('requires', ['absent']), ('requires', ['design']), ('goal', ''), ('acceptance', []), ('path', '../escape'), ('path', '/tmp/escape')]:
            tasks = self.project_tasks(); tasks[0][field] = value; bad.append(tasks)
        tasks = self.project_tasks(); tasks[1]['path'] = 'sdd-docs/formal-reasoning/design'; bad.append(tasks)
        tasks = self.project_tasks(); tasks[0]['path'] = 'sdd-docs/formal-reasoning/moved'; bad.append(tasks)
        tasks = self.project_tasks(); tasks[0]['id'] = 'new'; tasks[0]['path'] = 'sdd-docs/formal-reasoning/design'; tasks[1]['requires'] = ['new']; bad.append(tasks)
        tasks = self.project_tasks(); tasks.append(tasks[0]); bad.append(tasks)
        for tasks in bad:
            with self.assertRaises(ValueError): L.record_project_plan(project, 'bad', 'invalid', tasks)
            self.assertEqual(log.read_bytes(), before)
        with self.assertRaises(ValueError): L.record_project_plan(project, 'p1', 'reuse', [])
        L.record_project_plan(project, 'p2', 'remove', [])
        with self.assertRaises(ValueError): L.record_project_plan(project, 'p3', 'rebind', bad[-2])
        prefix = log.read_bytes()
        with log.open('ab') as stream: stream.write(b'{"partial":')
        state = L.load_project_plan(project)
        self.assertEqual(state['revision'], 'p2'); self.assertTrue(state['gaps'])
        self.assertTrue(L.snapshot([], project)['project']['gaps'])
        with self.assertRaises(ValueError): L.record_project_plan(project, 'p3', 'damaged', [])
        self.assertEqual(log.read_bytes(), prefix + b'{"partial":')

    def test_project_plan_symlinks_and_concurrent_revisions(self):
        root = self.task / 'sdd-docs/formal-reasoning'; root.mkdir(parents=True)
        outside = self.task / 'outside'; outside.mkdir()
        (root / 'link').symlink_to(outside, target_is_directory=True)
        tasks = self.project_tasks(); tasks[0]['path'] = 'sdd-docs/formal-reasoning/link/design'
        with self.assertRaises(ValueError): L.record_project_plan(self.task, 'bad', 'symlink', tasks)
        self.assertFalse(L.C.directory(self.task).exists())
        def append(n): L.record_project_plan(self.task, 'p'+str(n), 'concurrent', self.project_tasks())
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: list(pool.map(append, range(12)))
        state = L.load_project_plan(self.task)
        self.assertEqual(len(state['events']), 12); self.assertFalse(state['gaps'])
        design = root / 'design'; design.symlink_to(outside, target_is_directory=True)
        self.assertTrue(L.load_project_plan(self.task)['gaps'])

    def test_dependency_retry_replan_origin_and_causality(self):
        self.assertEqual(L.load(self.task)['events'], [])
        p = self.plan(origin='reconstructed')
        self.assertEqual(L.load(self.task)['items']['a']['origin'], 'reconstructed')
        with self.assertRaises(ValueError): self.step('b', 'running')
        self.step('a', 'running', causes=[p['id']])
        self.step('a', 'failed'); self.step('a', 'planned'); self.step('a', 'running'); self.step('a', 'completed')
        self.step('b', 'running'); self.step('b', 'blocked'); self.step('b', 'planned')
        L.record(self.task, 'handoff', 'v1', 'review', source='a', target='b')
        with self.assertRaises(ValueError): self.step('a', 'running')
        with self.assertRaises(ValueError): self.step('b', 'running', causes=['missing'])
        old = L.load(self.task)
        self.plan('v2')
        current = L.load(self.task)
        self.assertEqual(current['events'][:-1], old['events'])
        self.assertEqual(current['items']['a']['evidenceStatus'], 'unknown')
        self.assertEqual(current['items']['a']['status'], 'planned')

    def test_bad_plans_unchanged_and_corrupt_prefix(self):
        self.plan()
        log = L.C.directory(self.task) / 'work.jsonl'
        before = log.read_bytes()
        for items in [[{'id':'a','label':'A','requires':['a']}], [{'id':'a','label':'A','requires':['absent']}], [{'id':'a','label':'A'},{'id':'a','label':'B'}]]:
            with self.assertRaises(ValueError): L.record(self.task, 'plan', 'bad', 'bad', items=items)
            self.assertEqual(log.read_bytes(), before)
        with log.open('ab') as f: f.write(b'{"partial":')
        state=L.load(self.task)
        self.assertEqual(len(state['events']), 1)
        self.assertTrue(state['gaps'])
        with self.assertRaises(ValueError): self.step('a','running')

    def test_concurrent_appends_and_late_replay(self):
        self.plan()
        def append(n): return L.record(self.task,'handoff','v1',str(n),source='a',target='b')
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool: list(pool.map(append,range(20)))
        state=L.load(self.task)
        self.assertEqual(len(state['events']),21)
        self.assertFalse(state['gaps'])
        self.assertEqual(L.load(self.task),state)

    def test_busy_ports_keep_services_isolated(self):
        other = self.task / 'other'
        other.mkdir()
        (self.task / 'README.md').write_text('# First project\n')
        (other / 'README.md').write_text('# Second project\n')
        with patch.object(L.O, 'collect', return_value={}):
            first = L.server([self.task])
            self.addCleanup(first.server_close)
            second = L.server([other], first.server_port)
            self.addCleanup(second.server_close)
            self.assertGreater(second.server_port, first.server_port)
            third = L.server([other], first.server_port)
            self.addCleanup(third.server_close)
            self.assertGreater(third.server_port, second.server_port)
            for server, title in [(first, 'First project'), (second, 'Second project')]:
                thread = threading.Thread(target=server.serve_forever, daemon=True)
                thread.start()
                try:
                    c = http.client.HTTPConnection('127.0.0.1', server.server_port)
                    c.request('GET', '/api/state')
                    response = c.getresponse()
                    payload = json.loads(response.read())
                    self.assertEqual(response.status, 200)
                    self.assertEqual([t['name'] for t in payload['tasks']], [title])
                    c.close()
                finally:
                    server.shutdown()
                    thread.join()

    def test_port_search_boundaries_and_errors(self):
        for port in [-1, 65536]:
            with self.assertRaises(ValueError): L.server([self.task], port)
        busy = OSError(errno.EADDRINUSE, 'busy')
        with patch.object(L, 'ThreadingHTTPServer', side_effect=[busy, busy, 'bound']) as bind:
            self.assertEqual(L.server([self.task], 8765), 'bound')
            self.assertEqual([call.args[0][1] for call in bind.call_args_list], [8765, 8766, 8767])
        for port, error in [(65535, busy), (0, busy), (8765, PermissionError(errno.EACCES, 'denied'))]:
            with patch.object(L, 'ThreadingHTTPServer', side_effect=error) as bind:
                with self.assertRaises(OSError): L.server([self.task], port)
                self.assertEqual(bind.call_count, 1)

    def test_project_discovery_links_and_gaps(self):
        root = self.task / 'sdd-docs/formal-reasoning'
        a, b = root / 'alpha', root / 'alpha/child'
        b.mkdir(parents=True)
        for t in [a, b]: (t / 'README.md').write_text('# ' + t.name)
        (root / 'alias').symlink_to(a, target_is_directory=True)
        (root / 'outside').symlink_to(self.task, target_is_directory=True)
        db = self.task / 'sdd-docs/database/project.json'
        db.parent.mkdir()
        db.write_text(json.dumps({'records': [
            {'id':'A','artifact':'sdd-docs/tests/alpha.md','dependsOn':[]},
            {'id':'B','artifact':'sdd-docs/tests/child.md','dependsOn':['A','missing']}
        ]}))
        with patch.object(L.O, 'collect', return_value={}):
            state = L.snapshot([a], self.task)
            self.assertEqual([t['path'] for t in state['tasks']], [str(a), str(b)])
            self.assertEqual({e['kind'] for e in state['project']['edges']}, {'contains','prerequisite for'})
            self.assertTrue(any('missing' in g for g in state['project']['gaps']))
            self.assertEqual(state['tasks'][0]['work']['revision'], None)
            db.write_text('{')
            self.assertTrue(L.snapshot([], self.task)['project']['gaps'])
            self.assertFalse((a / '.assurance').exists())

    def test_project_http_discovers_changes_without_restart(self):
        root = self.task / 'sdd-docs/formal-reasoning'
        root.mkdir(parents=True)
        with patch.object(L.O, 'collect', return_value={}):
            server = L.server([], project=self.task)
            thread = threading.Thread(target=server.serve_forever, daemon=True); thread.start()
            try:
                def read():
                    c = http.client.HTTPConnection('127.0.0.1', server.server_port)
                    c.request('GET', '/api/state'); r = c.getresponse()
                    self.assertEqual(r.status, 200)
                    data = json.loads(r.read()); c.close(); return data
                self.assertEqual(read()['tasks'], [])
                task = root / 'new'; task.mkdir(); (task / 'README.md').write_text('# New task')
                self.assertEqual(len(read()['tasks']), 1)
                L.record(task, 'plan', 'v1', 'test', items=[{'id':'x','label':'Work'}])
                L.record(task, 'transition', 'v1', 'test', item='x', status='running')
                self.assertEqual(read()['tasks'][0]['work']['items']['x']['status'], 'running')
                (task / 'README.md').unlink()
                # A retained work stream is also a task marker.
                self.assertEqual(len(read()['tasks']), 1)
                import shutil
                shutil.rmtree(task)
                self.assertEqual(read()['tasks'], [])
                L.record_project_plan(self.task, 'p1', 'upfront after start', self.project_tasks())
                data = read()
                self.assertEqual(len(data['tasks']), 2)
                self.assertEqual(data['project']['plan']['revision'], 'p1')
                self.assertEqual(data['project']['edges'][0]['kind'], 'planned prerequisite for')
                L.record_project_plan(self.task, 'p2', 'remove', [])
                self.assertEqual(read()['tasks'], [])
            finally:
                server.shutdown(); server.server_close(); thread.join()

    def test_http_read_only_hosts_and_snapshot(self):
        self.plan(); self.step('a','running')
        with patch.object(L.O, 'collect', return_value={'checks': [], 'spans': []}):
            server=L.server([self.task]); thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
            try:
                c=http.client.HTTPConnection('127.0.0.1',server.server_port)
                c.request('GET','/api/state'); r=c.getresponse(); payload=json.loads(r.read());self.assertEqual(r.status,200)
                self.assertEqual(payload['tasks'][0]['work']['items']['a']['status'],'running')
                c.request('GET','/',headers={'Host':'evil.example'});r=c.getresponse();r.read();self.assertEqual(r.status,403)
                c.request('POST','/api/state');r=c.getresponse();r.read();self.assertEqual(r.status,501)
                c.request('GET','/../../etc/passwd');r=c.getresponse();r.read();self.assertEqual(r.status,404)
                c.close()
            finally: server.shutdown();server.server_close();thread.join()
        self.assertEqual(len(L.load(self.task)['events']),2)

if __name__ == '__main__': unittest.main()
