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

    def plan(self, revision='v1', **kw):
        return L.record(self.task, 'plan', revision, 'plan', items=[{'id': 'a', 'label': '<img src=x onerror=alert(1)>'}, {'id': 'b', 'label': 'Review', 'requires': ['a']}], **kw)

    def step(self, item, status, **kw):
        return L.record(self.task, 'transition', 'v1', 'test', item=item, status=status, **kw)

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
