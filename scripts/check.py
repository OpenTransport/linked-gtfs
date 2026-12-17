#!/usr/bin/env python3
"""Check that the vocabulary, the spec, the alignments and mapping.csv are consistent, and test the SHACL shapes.

Needs rdflib and pyshacl.
"""
import csv
import re
import sys
from pathlib import Path

from pyshacl import validate
from rdflib import OWL, RDF, RDFS, SH, Graph, Literal, URIRef

from build_shacl import SHAPES, generate

ROOT = Path(__file__).resolve().parent.parent
NS = 'http://vocab.gtfs.org/terms#'
NOT_IN_SPEC = {'comment'}  # only used inside gtfs.ttl

errors = []


def local(term):
    return str(term)[len(NS):]


def is_term(node):
    return isinstance(node, URIRef) and str(node).startswith(NS) and str(node) != NS


graphs = {}
for path in sorted(ROOT.glob('*.ttl')):
    try:
        graphs[path.name] = Graph().parse(path, format='turtle')
    except Exception as e:
        line = f' near line {e.lines + 1}' if hasattr(e, 'lines') else ''
        errors.append(f'{path.name} is not valid Turtle{line}: ' + getattr(e, '_why', str(e))[:200])
if 'gtfs.ttl' not in graphs:
    sys.exit('\n'.join(errors))

vocabulary = graphs['gtfs.ttl']
terms = {local(s) for s in vocabulary.subjects(RDF.type) if is_term(s)}
deprecated = {local(s) for s in vocabulary.subjects(OWL.deprecated) if is_term(s)}

for name, graph in graphs.items():
    undefined = {local(n) for triple in graph for n in triple if is_term(n)} - terms
    errors += [f'{name} uses gtfs:{t}, which is not defined' for t in sorted(undefined)]

for term in sorted(terms):
    uri = URIRef(NS + term)
    if not any(o.language == 'en' for o in vocabulary.objects(uri, RDFS.label)):
        errors.append(f'gtfs:{term} has no English label')
    if any('TODO' in str(o) for o in vocabulary.objects(uri) if isinstance(o, Literal)):
        errors.append(f'gtfs:{term} still contains a TODO')
    for predicate, name in ((RDFS.domain, 'domain'), (RDFS.range, 'range')):
        if len(set(vocabulary.objects(uri, predicate))) > 1:
            errors.append(f'gtfs:{term} has more than one {name}. In RDFS, this means that all of them apply at once.')

spec = (ROOT / 'spec.md').read_text(encoding='utf-8')
in_spec = set(re.findall(r'gtfs:([A-Za-z]+)', spec)) | set(re.findall(re.escape(NS) + r'([A-Za-z]+)', spec))
errors += [f'spec.md uses gtfs:{t}, which is not defined' for t in sorted(in_spec - terms)]
errors += [f'gtfs:{t} is not described in spec.md' for t in sorted(terms - in_spec - NOT_IN_SPEC)]
errors += [f'spec.md links gtfs:{a} to {b}' for a, b in re.findall(r'\[gtfs:(\w+)\]\(([^)]*)\)', spec) if b != NS + a]

with (ROOT / 'mapping.csv').open(newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        where = ' '.join(filter(None, (row['file'], row['field'], row['value'])))
        term = row['term']
        if not term:
            errors.append(f'mapping.csv: {where} has no term yet')
        elif term == 'none':
            if not row['note']:
                errors.append(f'mapping.csv: {where} is not mapped, but has no note that explains why')
        elif term != 'uri' and not re.fullmatch(r'"[^"]+"', term):
            for t in term.split():
                if not t.startswith('gtfs:') or t[5:] not in terms:
                    errors.append(f'mapping.csv: {where} uses {t}, which is not defined')
                elif t[5:] in deprecated:
                    errors.append(f'mapping.csv: {where} uses {t}, which is deprecated')

if not errors:  # the shapes are generated from the files above
    shapes = generate()
    tests = {name: Graph().parse(ROOT / 'tests' / f'shacl-{name}.ttl', format='turtle') for name in ('valid', 'invalid')}

    def results(name, **options):
        """Return pairs of a resource and the shape that it violates."""
        report = validate(tests[name], shacl_graph=shapes, **options)[1]
        if not isinstance(report, Graph):
            sys.exit(f'The SHACL shapes cannot be used: {report}')
        for result in report.subjects(RDF.type, SH.ValidationResult):
            shape = report.value(result, SH.sourceShape)
            if not isinstance(shape, URIRef):  # a property shape without a name
                shape = shapes.value(None, SH.property, shape)
            yield report.value(result, SH.focusNode), shape

    for node, shape in results('valid', meta_shacl=True):
        errors.append(f'tests/shacl-valid.ttl: {node} violates {shape}, but it should be valid')
    expected = set(tests['invalid'].subject_objects(SHAPES.violates))
    for node, shape in sorted(expected - set(results('invalid'))):
        errors.append(f'tests/shacl-invalid.ttl: {node} should violate {shape}')
    rules = {s for s in Graph().parse(ROOT / 'shacl-conditions.ttl').subjects(SH.targetClass)}
    for rule in sorted(rules - {shape for _, shape in expected}):
        errors.append(f'tests/shacl-invalid.ttl has no test for {rule}')

if errors:
    sys.exit('\n'.join(errors) + f'\n\n{len(errors)} problem(s) found')
print(f'OK: {len(terms)} terms, {len(set(shapes.subjects(RDF.type, SH.PropertyShape)))} property shapes')
