#!/usr/bin/env python3
"""Read authoritative Markdown records and build deterministic linked projections."""
import argparse
import json
import re
from subjects import category_path
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BLOCK = re.compile(r'<!-- graph-record:start -->\n```json\n(.*?)\n```\n<!-- graph-record:end -->', re.S)
RELATIONS = {'requiresConcept': 'Prerequisites', 'specializationOf': 'Specializes', 'relatedConcept': 'Related concepts'}
SECTIONS = {'hasOperation': 'Operations', 'hasAxiom': 'Axioms and defining rules', 'hasLaw': 'Laws', 'hasTheorem': 'Theorems'}


def read_records(path, *, text=None):
    """Parse the page, optionally from bytes already captured by a read-only caller."""
    matches = BLOCK.findall(path.read_text() if text is None else text)
    if len(matches) != 1:
        raise ValueError(f'{path}: expected exactly one graph-record JSON block')
    nodes = json.loads(matches[0])
    if not isinstance(nodes, list) or not all(isinstance(n, dict) for n in nodes):
        raise ValueError(f'{path}: graph record must be an array of objects')
    concepts = [n for n in nodes if n.get('type') == 'Concept']
    if len(concepts) != 1 or path.stem != concepts[0].get('shortForm'):
        raise ValueError(f'{path}: filename must match its sole Concept shortForm')
    if any(n.get('type') not in {'Concept', 'Operation', 'Axiom', 'Law', 'Theorem'} for n in nodes):
        raise ValueError(f'{path}: shared vocabulary and sources belong in data/shared.json')
    concept = concepts[0]
    owned = {ref for key in SECTIONS for ref in concept.get(key, [])}
    if not {n.get('id') for n in nodes if n is not concept} <= owned:
        raise ValueError(f'{path}: record contains an operation or claim not linked by its concept')
    return nodes


def load_graph(root=ROOT, *, captured=None):
    """Load disk files or an exact mapping of captured Path -> decoded page text."""
    shared_path = root / 'data/shared.json'
    shared = json.loads(shared_path.read_text() if captured is None else captured[shared_path])
    if any(n.get('type') in {'Concept', 'Operation', 'Axiom', 'Law', 'Theorem'} for n in shared['@graph']):
        raise ValueError('Concepts and their interfaces must be stored in concepts/*.md')
    nodes = list(shared['@graph'])
    paths = ((root / 'concepts').glob('*.md') if captured is None else
             (p for p in captured if p.parent == root / 'concepts' and p.suffix == '.md'))
    for path in sorted(paths):
        nodes.extend(read_records(path, text=None if captured is None else captured[path]))
    return {'@context': shared['@context'], '@graph': sorted(nodes, key=lambda n: n['id'])}


def link(ident, index):
    n = index[ident]
    if n.get('type') == 'Concept':
        return f"[{n['fullName']}]({n['shortForm']}.md)"
    owner = n.get('concept') or next(iter(n.get('appliesTo', [])), None)
    label = n.get('name', n.get('label', ident))
    if owner in index and index[owner].get('type') == 'Concept':
        return f"[{label}]({index[owner]['shortForm']}.md#{anchor(ident)})"
    return label


def anchor(ident):
    return 'node-' + re.sub('[^a-zA-Z0-9_-]', '-', ident)


def value_text(value):
    if isinstance(value, list):
        return '; '.join(value_text(v) for v in value)
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def render(nodes, index):
    c = next(n for n in nodes if n['type'] == 'Concept')
    lines = [f"# {c['fullName']}", '', c['definition'], '', f"**Notation:** {c['notation']}", '',
             f"**Stable ID:** `{c['id']}`", '',
             '**Categories:** ' + ', '.join(' → '.join(index[p]['label'] for p in category_path(index, x)) for x in c['category']), '',
             f"**Kind:** {index[c['kind']]['label']}", '']
    for field, title in RELATIONS.items():
        if c.get(field):
            lines += [f"**{title}:** " + ', '.join(link(x, index) for x in c[field]), '']
    if c.get('synonyms'):
        lines += ['**Synonyms:** ' + '; '.join(c['synonyms']), '']
    incoming = [(n, field) for n in index.values() if n.get('type') == 'Concept'
                for field in RELATIONS if c['id'] in n.get(field, [])]
    if incoming:
        lines += ['## Backlinks', '']
        lines += [f"- {link(n['id'], index)} — `{field}`" for n, field in sorted(incoming, key=lambda pair:(pair[0]['shortForm'],pair[1]))]
        lines += ['']
    lines += formulation_lines(c, index)
    lines += ['## Interface and scope', '']
    for key in ['axiomBasis', 'basisKind', 'basisScope', 'basisInstantiation', 'convention', 'specializationNote', 'noPrimitiveOperationsReason', 'verificationObligation', 'reviewStatus', 'coverageStatus', 'provenanceStatus']:
        if key in c:
            lines += [f'**{key}:** {value_text(c[key])}', '']
    for field, title in SECTIONS.items():
        lines += [f'## {title}', '']
        if not c[field]:
            lines += ['No entries recorded. This does not assert absence of mathematical facts.', '']
        for ident in c[field]:
            n = index[ident]
            lines += [f'<a id="{anchor(ident)}"></a>', '', f"### {n.get('name', ident.rsplit(':',1)[-1])}", '', f"`{ident}`", '']
            for key, value in n.items():
                if key in {'id', 'type', 'name', 'concept', 'appliesTo', 'mathematicalFormulation',
                           'leanFormulation', 'formulationSource', 'formulationLocator', 'formulationScope',
                           'leanModelMapping', 'leanModelLimitations', 'leanPremiseMapping'}:
                    continue
                if key == 'source':
                    text = '; '.join(source_text(index[x]) for x in value)
                elif key == 'dependsOn':
                    text = '; '.join(link(x, index) for x in value)
                else:
                    text = value_text(value)
                lines += [f'**{key}:** {text}', '']
            lines += formulation_lines(n, index, heading='####')
    lines += ['## Concept provenance', '']
    for ident in c.get('source', []):
        lines += ['- ' + source_text(index[ident])]
    if not c.get('source'):
        lines += ['Historical source gap retained; see `provenanceStatus` and the frozen baseline.']
    for key in ['sourceLocator', 'sourceNote', 'provenanceKind']:
        if key in c:
            lines += ['', f'**{key}:** {value_text(c[key])}']
    lines += ['', '## Structured record', '',
              'Edit this JSON block to change graph facts, then run `make build`. The prose and links above are generated from it.', '',
              '<!-- graph-record:start -->', '```json', json.dumps(nodes, ensure_ascii=False, indent=2), '```', '<!-- graph-record:end -->', '']
    return '\n'.join(lines)


def formulation_lines(node, index, heading='##'):
    if not node.get('leanFormulation') and not node.get('mathematicalFormulation'):
        return []
    lines = [f'{heading} Mathematical formulation', '']
    if node.get('mathematicalFormulation'):
        # Preserve stars for word carriers and underscores for indexed names;
        # these are mathematics, rather than Markdown emphasis delimiters.
        lines += [re.sub(r'([*_])', r'\\\1', node['mathematicalFormulation']), '']
    if node.get('leanFormulation'):
        source = index[node['formulationSource']]
        lines += ['**Lean formulation** (in its source module context):', '',
                  '```lean', node['leanFormulation'], '```', '',
                  f"**Source:** [`{node['formulationLocator']}`](../{source['path']}); consulted {source['accessedOn']}.", '',
                  f"**Scope:** {node['formulationScope']}", '',
                  f"**Interpretation:** {node['leanModelMapping']}", '',
                  f"**Limits:** {node['leanModelLimitations']}", '',
                  'Read with the linked module’s imports, namespaces, universes and section variables. '
                  'Proof status requires a fresh Lean verification report; '
                  'this formulation does not close historical bibliographic source gaps.', '']
        if node.get('leanPremiseMapping'):
            lines += ['**Direct premise mapping:**', '', '```json',
                      json.dumps(json.loads(node['leanPremiseMapping']), ensure_ascii=False, indent=2), '```', '']
    return lines


def source_text(source):
    label = source['label']
    url = source.get('url')
    text = f'[{label}]({url})' if url else label
    for key in ['citation', 'path', 'accessedOn', 'sourceRole', 'license', 'licenseUrl']:
        if source.get(key):
            text += f'; {key}: {value_text(source[key])}'
    return text


def outputs(doc):
    index = {n['id']: n for n in doc['@graph']}
    result = {}
    concepts = sorted((n for n in index.values() if n['type'] == 'Concept'), key=lambda n:n['shortForm'])
    overview = ['# Mathematical abstractions', '', 'Each linked page contains the definition, assumptions, operations, claims, provenance, typed relationships, and backlinks.', '',
                '## Browse by subject', '', 'Subjects organize navigation. They do not imply specialization or transfer mathematical claims.', '']
    categories = sorted((n for n in index.values() if n['type'] == 'Category'), key=lambda n: n['label'])
    def subject(ident, depth=0):
        category = index[ident]
        overview.append('  ' * depth + '- **' + category['label'] + '**')
        for c in concepts:
            if ident in c['category']:
                overview.append('  ' * (depth + 1) + f"- [{c['fullName']}](concepts/{c['shortForm']}.md)")
        for child in categories:
            if child.get('parentCategory') == ident:
                subject(child['id'], depth + 1)
    for category in categories:
        if not category.get('parentCategory'):
            subject(category['id'])
    overview += ['', '## Alphabetical index', '', '| Concept | Synonyms | Categories |', '| --- | --- | --- |']
    assigned = set()
    for c in concepts:
        refs = list(dict.fromkeys(ref for key in SECTIONS for ref in c[key] if ref not in assigned))
        nodes = [c] + [index[ref] for ref in refs]
        assigned.update(refs)
        result[ROOT / 'concepts' / (c['shortForm'] + '.md')] = render(nodes, index)
        overview.append(f"| [{c['fullName']}](concepts/{c['shortForm']}.md) | " + '; '.join(c.get('synonyms', [])) + ' | ' + ', '.join(' → '.join(index[p]['label'] for p in category_path(index, x)) for x in c['category']) + ' |')
    result[ROOT / 'CONCEPTS.md'] = '\n'.join(overview) + '\n'
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    from validate_graph import validate
    doc = load_graph()
    errors = validate(doc)
    if errors:
        raise SystemExit('\n'.join(errors))
    stale = []
    for path, content in outputs(doc).items():
        if args.check:
            if not path.exists() or path.read_text() != content:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.write_text(content)
    if stale:
        raise SystemExit('Stale generated content; run make build: ' + ', '.join(stale))
    print(f"Markdown graph {'checked' if args.check else 'built'}: {sum(n['type']=='Concept' for n in doc['@graph'])} concepts, {len(doc['@graph'])} nodes")


if __name__ == '__main__':
    main()
