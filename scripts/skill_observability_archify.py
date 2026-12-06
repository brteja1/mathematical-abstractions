#!/usr/bin/env python3
"""Optional offline Archify consumer of a frozen generic observability snapshot."""
import argparse
import os
import re
from pathlib import Path
import subprocess
import sys

import assurance as A
import skill_observability as O


def literal(text):
    # Escape the consumer's inline grammar without changing displayed source text.
    return re.sub(r'([\\`*_\[\]()!<>~|])', r'\\\1', text)


def render(snapshot, checkout, out, browser=False):
    snapshot, checkout, out = Path(snapshot).resolve(), Path(checkout).resolve(), Path(out).resolve()
    doc = O.validate_snapshot(O.read(snapshot))
    if out.is_relative_to(Path(doc['task'])) or snapshot.is_relative_to(out):
        raise ValueError('Renderer outputs must be outside inspected task and frozen snapshot directory')
    cli = checkout / 'archify/bin/archify.mjs'
    if not cli.is_file():
        raise ValueError('Expected explicit local checkout with archify/bin/archify.mjs')
    if out.exists() and any(out.iterdir()):
        raise ValueError('Use a new or empty renderer output directory')
    out.mkdir(parents=True, exist_ok=True)
    # Snapshot-derived illustration: no repository.sources asserting dirty bytes at HEAD.
    diagram = {'schema_version': 1, 'diagram_type': 'explainer',
               'meta': {'title': 'Expected skill routing · frozen local snapshot', 'id': 'skill-routing', 'locale': 'en'},
               'answer': {'summary': 'Expected handoffs from the local skill contract.',
                          'reasons': ['Every declared skill and handoff is retained, including parallel handoffs.'],
                          'scope': 'Expected policy only. No execution or admission is inferred. Sources include working-tree bytes; no committed-source verification is asserted.'},
               'sources': [],
               'panels': [
                   {'id': 'skills', 'title': 'Declared skills', 'blocks': [
                       {'type': 'list', 'id': 'skill-list', 'ordered': False,
                        'items': [s['id'] + ' · ' + s['path'] for s in doc['skills']]}]},
                   {'id': 'handoffs', 'title': 'Expected handoffs and conditions', 'blocks': [
                       {'type': 'list', 'id': 'handoff-list', 'ordered': False,
                        'items': [e['id'] + ': ' + e['from'] + ' → ' + e['to'] +
                                  '. Artifact: ' + e['artifact'] + '. ' + literal(e['condition']['quote'])
                                  for e in doc['handoffs']]}]}]}
    source = out / 'routing.explainer.json'
    O.write(source, diagram)
    env = {**os.environ, 'ARCHIFY_UPDATE_CHECK_DISABLED': '1'}
    commands = [('schema', ['validate', 'explainer', str(source), '--json']),
                ('finalize', ['finalize', 'explainer', str(source), str(out / 'routing.html'), '--json',
                              '--receipt', str(out / 'finalize-receipt.json'), '--out-dir', str(out / 'delivery')])]
    if browser:
        commands[-1][1].append('--browser-check')
    commands.append(('provenance', ['check', str(out / 'routing.html'), '--json', '--require-provenance']))
    report = {'schemaVersion': 1, 'type': 'optional-renderer-receipt', 'createdAt': O.now(),
              'snapshot': O.fingerprint(snapshot, O.ROOT), 'input': O.fingerprint(source, O.ROOT),
              'renderer': {'checkout': str(checkout), 'revision': O.git(checkout, 'rev-parse', 'HEAD'),
                           'dirty': O.git(checkout, 'status', '--porcelain'), 'cliSha256': A.file_hash(cli)},
              'sourceProvenance': doc['sources'], 'browserRequested': browser,
              'interpretation': 'Renderer checks only; snapshot sources are working-tree observations, not commit evidence.', 'checks': []}
    for name, args in commands:
        try:
            proc = subprocess.run(['node', str(cli), *args], env=env, cwd=out,
                                  capture_output=True, text=True, timeout=120)
            log = out / (name + '.log')
            log.write_text(proc.stdout + proc.stderr)
            report['checks'].append({'id': name, 'exitCode': proc.returncode,
                                     'log': str(log), 'sha256': A.file_hash(log)})
            if proc.returncode:
                break
        except (OSError, subprocess.SubprocessError) as exc:
            report['checks'].append({'id': name, 'error': str(exc)})
            break
    report['passed'] = len(report['checks']) == len(commands) and all(c.get('exitCode') == 0 for c in report['checks'])
    O.write(out / 'renderer-receipt.json', report)
    return {'passed': report['passed'], 'receipt': str(out / 'renderer-receipt.json'),
            'html': str(out / 'routing.html') if (out / 'routing.html').exists() else None}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('snapshot', type=Path); p.add_argument('--checkout', required=True, type=Path)
    p.add_argument('--out-dir', required=True, type=Path); p.add_argument('--browser-check', action='store_true')
    args = p.parse_args()
    try:
        result = render(args.snapshot, args.checkout, args.out_dir, args.browser_check)
        import json
        print(json.dumps(result)); return 0 if result['passed'] else 1
    except (ValueError, KeyError, TypeError, OSError) as exc:
        import json
        print(json.dumps({'error': str(exc)}), file=sys.stderr); return 2


if __name__ == '__main__':
    sys.exit(main())
