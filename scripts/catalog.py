#!/usr/bin/env python3
"""Bounded, dependency-free retrieval of catalog nodes; optional RDF validation."""
import argparse
import json
from pathlib import Path
from subjects import in_category
from retrieval_views import VIEWS, record_view
from concept_names import concept_names, normalize_name, name_collisions, resolve_concept

ROOT = Path(__file__).resolve().parents[1]
LINKS = {'category','kind','specializationOf','relatedConcept','hasOperation','hasAxiom','hasLaw','hasTheorem','appliesTo','source','concept','requiresConcept','dependsOn'}
SECTIONS = {'operations':'hasOperation','axioms':'hasAxiom','laws':'hasLaw','theorems':'hasTheorem','dependencies':'requiresConcept','sources':'source'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--file',type=Path,default=None)
    sub=parser.add_subparsers(dest='command',required=True)
    ls=sub.add_parser('list'); ls.add_argument('--category', help='Subject ID or suffix; includes all subsubjects'); ls.add_argument('--search',default='')
    get=sub.add_parser('get'); get.add_argument('id'); get.add_argument('--sections',nargs='*',choices=list(SECTIONS),default=[])
    get.add_argument('--view', choices=VIEWS, default='focused')
    sub.add_parser('name-collisions', help='Find normalized names shared by multiple concepts')
    sub.add_parser('coverage', help='Report recorded claims and whether an axiom basis is documented')
    for name, help_text in [('sources', 'Citation details for any stable node ID or concept name'),
                            ('source-usage', 'Find records citing a Source ID'),
                            ('provenance', 'Audit citation coverage, including operations')]:
        query = sub.add_parser(name, help=help_text)
        query.add_argument('--offset', type=int, default=0)
        query.add_argument('--limit', type=int, default=20)
        if name != 'provenance':
            query.add_argument('id')
        if name == 'sources':
            query.add_argument('--members', action='store_true', help='Include a concept\'s operations and claims')
            query.add_argument('--premises', action='store_true', help='Follow explicit dependsOn links recursively')
        if name == 'provenance':
            from provenance import INFORMATION_TYPES
            query.add_argument('--type', choices=INFORMATION_TYPES)
            query.add_argument('--missing', action='store_true', help='List missing or incomplete citations')
    check=sub.add_parser('check'); check.add_argument('--rdf',action='store_true')
    args=parser.parse_args()
    from markdown_graph import load_graph
    doc=json.loads(args.file.read_text()) if args.file else load_graph(); graph=doc['@graph']; index={n['id']:n for n in graph}
    concepts=[n for n in graph if n.get('type')=='Concept']
    if args.command in {'sources', 'source-usage', 'provenance'}:
        from provenance import sources, usage, audit
        try:
            bounds = {'offset': args.offset, 'limit': args.limit}
            if args.command == 'sources':
                result = sources(index, args.id, args.members, args.premises, **bounds)
            elif args.command == 'source-usage':
                result = usage(index, args.id, **bounds)
            else:
                result = audit(index, args.type, args.missing, **bounds)
        except (ValueError, KeyError) as exc:
            parser.error(str(exc))
    elif args.command=='list':
        result=[{k:n[k] for k in ['shortForm','fullName','synonyms','category','kind'] if k in n} for n in concepts
                if (not args.category or in_category(index, n, args.category))
                and (args.search.casefold() in (json.dumps(n,ensure_ascii=False)).casefold()
                     or (normalize_name(args.search) and any(normalize_name(args.search) in normalize_name(s) for s in concept_names(n))))]
    elif args.command=='name-collisions':
        result=name_collisions(concepts)
    elif args.command=='coverage':
        result={'concepts':len(concepts),
                'withDocumentedAxiomBasis':sum(bool(n.get('axiomBasis')) for n in concepts),
                'withoutDocumentedAxiomBasis':[n['shortForm'] for n in concepts if not n.get('axiomBasis')],
                'conceptsWithoutRecordedAxioms':[n['shortForm'] for n in concepts if not n.get('hasAxiom')],
                'entries':[{ 'shortForm':n['shortForm'], 'coverageStatus':n.get('coverageStatus','unspecified'),
                             'documentedAxiomBasis':bool(n.get('axiomBasis')),
                             **{section:len(n.get(link,[])) for section,link in SECTIONS.items()}}
                            for n in sorted(concepts,key=lambda n:n['shortForm'])],
                'interpretation':'Counts describe recorded material, not mathematical completeness. Axioms depend on a chosen presentation; a concept may be defined from others without introducing new axioms.'}
    elif args.command=='get':
        try: n=resolve_concept(concepts,args.id)
        except ValueError as exc: parser.error(str(exc))
        result=record_view(n,args.view)
        if args.view != 'full':
            result={k:v for k,v in result.items() if k not in set(SECTIONS.values())}
        for section in args.sections:
            result[section]=[record_view(index[x],args.view) for x in n.get(SECTIONS[section],[])]
    else:
        from validate_graph import validate
        errors=validate(doc)
        result={'concepts':len(concepts),'nodes':len(graph),'errors':errors}
        if args.rdf:
            try:
                from rdflib import Graph
            except ImportError:parser.error('--rdf requires rdflib')
            rdf=Graph().parse(data=json.dumps(doc),format='json-ld')
            vocab=doc['@context']['@vocab']
            count=list(rdf.query('SELECT (COUNT(?x) AS ?n) WHERE {?x a <'+vocab+'Concept>}'))[0][0]
            result['rdfTriples']=len(rdf); result['rdfConcepts']=int(count)
            if int(count)!=len(concepts):errors.append('RDF concept count mismatch')
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return bool(errors)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0

if __name__=='__main__':
    raise SystemExit(main())
