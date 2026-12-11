"""Citation reports over current catalog records, without inferred attribution."""
from collections import Counter

from concept_names import resolve_concept

INFORMATION_TYPES = ('Concept', 'Operation', 'Axiom', 'Law', 'Theorem')
MEMBER_LINKS = ('hasOperation', 'hasAxiom', 'hasLaw', 'hasTheorem')
NOTICE = ('Recorded attribution only; a citation is not evidence of entailment. '
          'Concept references and formulation sources do not repair missing direct citations.')


def refs(record, key):
    value = record.get(key, [])
    return [value] if isinstance(value, str) else value


def resolve(index, value):
    if value in index:
        return value
    return resolve_concept([n for n in index.values() if n.get('type') == 'Concept'], value)['id']


def citation(index, ident):
    target = index.get(ident)
    if target is None:
        return {'id': ident, 'error': 'missing-source-record'}
    if target.get('type') != 'Source':
        return {'id': ident, 'error': 'not-a-source-record'}
    return dict(target)


def entry(index, ident):
    record = index[ident]
    direct = [citation(index, ref) for ref in refs(record, 'source')]
    missing = []
    if not direct:
        missing.append('source')
    for field in ('sourceLocator', 'sourceNote', 'provenanceKind'):
        if not record.get(field):
            missing.append(field)
    if record.get('provenanceKind') not in ('direct', 'adapted', 'derived'):
        if record.get('provenanceKind'):
            missing.append('valid-provenanceKind')
    for source in direct:
        if 'error' in source:
            missing.append(source['id'] + ': ' + source['error'])
            continue
        for field in ('label', 'accessedOn', 'sourceRole'):
            if not source.get(field):
                missing.append(source['id'] + ': ' + field)
        if not any(source.get(field) for field in ('url', 'path', 'citation')):
            missing.append(source['id'] + ': url/path/citation')
    if record.get('provenanceKind') == 'derived' and record.get('type') != 'Concept' and not record.get('dependsOn'):
        missing.append('dependsOn')
    return {
        **{key: record[key] for key in ('id', 'type', 'shortForm', 'fullName', 'name',
                                      'sourceLocator', 'sourceNote', 'provenanceKind',
                                      'provenanceStatus', 'formulationLocator') if key in record},
        'citationStatus': ('missing' if not direct else 'incomplete' if missing else 'recorded'),
        'missingFields': missing,
        'sources': direct,
        'formulationSources': [citation(index, ref) for ref in refs(record, 'formulationSource')],
        'premises': refs(record, 'dependsOn'),
    }


def page(records, offset=0, limit=20):
    if offset < 0 or not 1 <= limit <= 1000:
        raise ValueError('offset must be nonnegative; limit must be between 1 and 1000')
    end = offset + limit
    return {'total': len(records), 'offset': offset, 'limit': limit,
            'truncated': end < len(records),
            'nextOffset': end if end < len(records) else None,
            'records': records[offset:end]}


def sources(index, value, members=False, premises=False, offset=0, limit=20):
    seed = resolve(index, value)
    selected = {seed}
    if members:
        for key in MEMBER_LINKS:
            selected.update(ref for ref in refs(index[seed], key) if ref in index)
    if premises:
        pending = list(selected)
        while pending:
            for ref in refs(index[pending.pop()], 'dependsOn'):
                if ref in index and ref not in selected:
                    selected.add(ref)
                    pending.append(ref)
    records = [entry(index, ident) for ident in sorted(selected) if ident in index]
    # Context is labelled separately and never counted as a direct citation.
    for report in records:
        record = index[report['id']]
        owners = set(refs(record, 'concept') + refs(record, 'appliesTo'))
        report['conceptReferences'] = [
            {'concept': owner, 'sources': [citation(index, ref) for ref in refs(index[owner], 'source')]}
            for owner in sorted(owners) if owner in index]
    return {'subject': seed, 'members': members, 'includePremises': premises,
            'interpretation': NOTICE, **page(records, offset, limit)}


def usage(index, value, offset=0, limit=20):
    seed = resolve(index, value)
    if index[seed].get('type') != 'Source':
        raise ValueError('source-usage requires a Source ID')
    records = []
    for ident, record in sorted(index.items()):
        predicates = [key for key in ('source', 'formulationSource') if seed in refs(record, key)]
        if predicates:
            records.append({'id': ident, 'type': record.get('type'), 'relations': predicates,
                            **{key: record[key] for key in ('sourceLocator', 'sourceNote', 'provenanceKind', 'formulationLocator') if key in record}})
    return {'source': dict(index[seed]), 'interpretation': NOTICE, **page(records, offset, limit)}


def audit(index, kind=None, missing=False, offset=0, limit=20):
    records = [entry(index, ident) for ident, record in sorted(index.items())
               if record.get('type') in INFORMATION_TYPES and (kind is None or record['type'] == kind)]
    counts = dict(Counter(record['citationStatus'] for record in records))
    by_type = {t: dict(Counter(r['citationStatus'] for r in records if r['type'] == t))
               for t in INFORMATION_TYPES if any(r['type'] == t for r in records)}
    if missing:
        records = [record for record in records if record['citationStatus'] != 'recorded']
    return {'counts': counts, 'byType': by_type, 'interpretation': NOTICE,
            **page(records, offset, limit)}
