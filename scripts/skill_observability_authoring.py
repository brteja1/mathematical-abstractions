"""Optional declared symbol/concept/requirement links; never infer authoring history."""
import ast
import subprocess
from pathlib import Path

import assurance as A

SECTIONS = ('functions', 'tests', 'concepts', 'authoringLinks')
INTERPRETATION = ('Declared/reconstructed authoring links only. Matching source hashes establish location freshness, '
                  'not semantic correctness, actual concept consultation, test execution or requirement satisfaction.')


def python_symbols(text):
    """Locate qualified functions without importing or executing target code."""
    result = {}

    def visit(nodes, parents=()):
        for node in nodes:
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                name = parents + (node.name,)
                if not isinstance(node, ast.ClassDef):
                    result.setdefault('.'.join(name), []).append((node.lineno, node.end_lineno))
                visit(node.body, name)
            else:
                # Conditional definitions retain their lexical enclosing scope.
                visit(list(ast.iter_child_nodes(node)), parents)
    visit(ast.parse(text).body)
    return result


def locate(entity, root):
    source = entity['source']
    path = A.local(root, source['path'])
    row = {**source, 'absolutePath': str(path), 'currentSha256': None, 'status': 'unavailable'}
    try:
        text = path.read_text(); row['currentSha256'] = A.file_hash(path)
        start, end = source.get('startLine'), source.get('endLine')
        if path.suffix == '.py':
            matches = python_symbols(text).get(entity['symbol'], [])
            if len(matches) != 1:
                raise ValueError('Python symbol missing or ambiguous: ' + entity['symbol'])
            start, end = matches[0]
        if type(start) is not int or type(end) is not int or not 1 <= start <= end <= len(text.splitlines()):
            raise ValueError('Non-Python symbols require a valid explicit startLine/endLine range')
        row.update(startLine=start, endLine=end,
                   status='unpinned' if not source.get('sha256') else
                   'current' if source['sha256'] == row['currentSha256'] else 'stale')
    except (ValueError, SyntaxError, UnicodeError, OSError) as exc:
        row['error'] = str(exc)
    return row


def validate(doc, requirements):
    if not isinstance(doc, dict) or doc.get('schemaVersion') != 1:
        raise ValueError('Authoring map requires schemaVersion 1')
    if doc.get('sourceRoot', 'task') not in ('task', 'repository'):
        raise ValueError('sourceRoot must be task or repository')
    added = A.indexed(doc.get('requirements', []), 'authoring requirements')
    existing = {r['id']: r for r in requirements}
    for req in added.values():
        A.text_fields(req, ['statement', 'source', 'locator'], req['id'])
        if req['id'] in existing and req['statement'] != existing[req['id']]['statement']:
            raise ValueError('Conflicting requirement statement: ' + req['id'])
    entities = A.indexed(doc.get('entities'), 'authoring entities')
    for entity in entities.values():
        A.text_fields(entity, ['symbol', 'rationale', 'origin'], entity['id'])
        if entity.get('kind') not in ('function', 'test') or entity['origin'] not in ('agent-declared', 'reconstructed'):
            raise ValueError('Invalid authoring kind/origin: ' + entity['id'])
        if not isinstance(entity.get('source'), dict):
            raise ValueError('Missing authoring source: ' + entity['id'])
        A.text_fields(entity['source'], ['path'], entity['id'])
        for field in ('requirements', 'testsFunctions', 'checks'):
            values = entity.get(field, [])
            if not isinstance(values, list) or any(not isinstance(v, str) or not v for v in values):
                raise ValueError('Invalid authoring reference list: ' + field)
        if not isinstance(entity.get('catalog', []), list):
            raise ValueError('Authoring catalog must be a list')
        for binding in entity.get('catalog', []):
            A.text_fields(binding, ['id', 'rationale'], entity['id'] + ' catalog')
            if not isinstance(binding.get('mapping'), dict):
                raise ValueError('Concept use requires an explicit semantic mapping')
            A.text_fields(binding['mapping'], A.MAPPING, entity['id'] + ' mapping')
    return added, entities


def collect(snapshot, task, repo, path, read, fingerprint):
    """Apply valid declarations atomically; collection errors cannot alter gate results."""
    for section in SECTIONS:
        snapshot[section] = []
    snapshot['authoring'] = {'state': 'unavailable', 'interpretation': INTERPRETATION}
    if not path.exists():
        snapshot['authoring']['reason'] = 'No observability-map.json; symbol-level usage is unknown'
        return
    snapshot['sources'].append({'id': 'authoring-map', **fingerprint(path, repo)})
    try:
        doc = read(path)
        added, entities = validate(doc, snapshot['requirements'])
        root = task if doc.get('sourceRoot', 'task') == 'task' else repo
        # Validate paths before committing any section; reject absolute/escaping references.
        for entity in entities.values():
            A.local(root, entity['source']['path'])
        requirements = snapshot['requirements'] + [r for k, r in added.items()
                                                    if k not in {v['id'] for v in snapshot['requirements']}]
        sections = {key: [] for key in SECTIONS}
        nodes = {('requirements', r['id']) for r in requirements} | {
            ('checks', r['id']) for r in snapshot['checks']}
        nodes |= {('functions' if e['kind'] == 'function' else 'tests', e['id']) for e in entities.values()}
        gaps, concepts, source_files = [], {}, {}
        edge_index = [0]
        for entity in entities.values():
            location = locate(entity, root)
            row = {**entity, 'source': location, 'status': location['status']}
            section = 'functions' if entity['kind'] == 'function' else 'tests'
            sections[section].append(row)
            source_files[location['absolutePath']] = location
            if location['status'] != 'current':
                gaps.append({'id': 'authoring:source:' + entity['id'], 'entity': entity['id'],
                             'question': 'Source location is ' + location['status'] + '; review the declared mapping'})
            def link(target_section, target, relation, detail=None):
                edge = {'id': f'authoring:{edge_index[0]}',
                        'from': entity['id'], 'fromSection': section, 'to': target,
                        'toSection': target_section, 'relation': relation,
                        'origin': entity['origin'], 'status': row['status'],
                        'rationale': entity['rationale'], **(detail or {})}
                edge_index[0] += 1
                if (target_section, target) not in nodes:
                    gaps.append({'id': 'authoring:broken:' + edge['id'], 'entity': entity['id'],
                                 'question': 'Unknown ' + relation + ' endpoint', 'target': target})
                else:
                    sections['authoringLinks'].append(edge)
            for req in entity.get('requirements', []):
                link('requirements', req, 'implements' if section == 'functions' else 'tests-requirement')
            for target in entity.get('testsFunctions', []):
                if section != 'tests':
                    raise ValueError('Only test entities may declare testsFunctions')
                link('functions', target, 'tests-function')
            for check in entity.get('checks', []):
                link('checks', check, 'associated-check')
            for binding_index, binding in enumerate(entity.get('catalog', [])):
                ident = binding['id']
                if ident not in concepts:
                    try:
                        record = A.catalog_record(ident)
                        if record.get('type') != 'Concept':
                            raise ValueError('Authoring concept ID must identify a Concept')
                        concepts[ident] = {'id': ident, 'record': record, 'sha256': A.digest(record),
                                           'status': 'retrieved'}
                        # The Markdown loader enforces filename == Concept.shortForm.
                        # Keep file provenance separate from the semantic record digest.
                        short = record.get('shortForm')
                        if isinstance(short, str) and short and Path(short).name == short:
                            definition = A.local(repo, 'concepts/' + short + '.md')
                            concepts[ident]['source'] = {
                                'path': 'concepts/' + short + '.md', 'absolutePath': str(definition),
                                'status': 'available' if definition.is_file() else 'unavailable',
                                'sha256': A.file_hash(definition) if definition.is_file() else None}

                    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as exc:
                        concepts[ident] = {'id': ident, 'status': 'unavailable', 'error': str(exc)}
                nodes.add(('concepts', ident))
                concept = concepts[ident]
                state = 'unavailable' if concept['status'] == 'unavailable' else (
                    'unpinned' if not binding.get('sha256') else
                    'current' if binding['sha256'] == concept['sha256'] else 'stale')
                link('concepts', ident, 'uses-concept', {'use': binding, 'catalogStatus': state})
                if state != 'current':
                    gaps.append({'id': 'authoring:concept:' + entity['id'] + ':' + str(binding_index),
                                 'entity': entity['id'], 'concept': ident,
                                 'question': 'Catalog use is ' + state + '; no authoring or conformance proof inferred'})
            if not entity.get('catalog'):
                gaps.append({'id': 'authoring:no-concepts:' + entity['id'], 'entity': entity['id'],
                             'question': 'No concept use recorded; consult rationale, not an inferred absence of mathematics'})
            if not entity.get('requirements'):
                gaps.append({'id': 'authoring:no-requirements:' + entity['id'], 'entity': entity['id'],
                             'question': 'No direct requirement mapping recorded; no inheritance from tested functions'})
        sections['concepts'] = list(concepts.values())
        snapshot.update(sections)
        snapshot['requirements'] = requirements
        snapshot['gaps'].extend(gaps)
        snapshot['sources'].extend({'id': 'authoring-source:' + str(i), **fingerprint(Path(p), repo)}
                                   for i, p in enumerate(source_files))
        snapshot['authoring'] = {'state': 'partial' if gaps else 'recorded', 'map': str(path),
                                  'sourceRoot': str(root), 'interpretation': INTERPRETATION,
                                  'inventory': 'Only explicitly listed symbols; unlisted symbols have unknown mappings'}
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        snapshot['authoring'] = {'state': 'error', 'error': str(exc), 'interpretation': INTERPRETATION}
        snapshot['gaps'].append({'id': 'authoring:invalid-map', 'question': str(exc)})
