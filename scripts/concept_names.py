"""Shared discovery names; collisions are review signals, not equivalence proofs."""
import unicodedata


def normalize_name(text):
    """Match case, spacing and punctuation variants without changing word order."""
    return ''.join(c for c in unicodedata.normalize('NFKC', text).casefold() if c.isalnum())


def concept_names(record):
    return [record['shortForm'], record['fullName'], *record.get('synonyms', [])]


def name_collisions(concepts):
    names = {}
    for record in concepts:
        for text in concept_names(record):
            if isinstance(text, str):
                names.setdefault(normalize_name(text), set()).add(record['id'])
    return {key: sorted(ids) for key, ids in sorted(names.items()) if key and len(ids) > 1}


def resolve_concept(concepts, query):
    # Stable IDs remain the unambiguous escape hatch.
    for record in concepts:
        if record['id'] == query:
            return record
    key = normalize_name(query)
    matches = [n for n in concepts if key and any(normalize_name(s) == key for s in concept_names(n))]
    if len(matches) != 1:
        candidates = ': ' + ', '.join(n['id'] for n in matches) if matches else ''
        raise ValueError('Unknown or ambiguous concept name: ' + query + candidates)
    return matches[0]
