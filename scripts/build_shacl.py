#!/usr/bin/env python3
"""Generate SHACL shapes. Needs rdflib.

Usage: build_shacl.py [output.ttl]   Without an output file, the shapes are printed.

- mapping.csv and gtfs.ttl: the values of each property, and how often it can be used
- spec.md: which properties are mandatory (violation), recommended or optional
- shacl-conditions.ttl: rules that depend on other properties. These are written by hand.

A property that is required in GTFS, but that the spec does not list as mandatory or optional, gives a warning.
"""
import csv
import re
import sys
from pathlib import Path

from rdflib import OWL, RDF, RDFS, SH, XSD, BNode, Graph, Literal, Namespace, URIRef
from rdflib.collection import Collection

ROOT = Path(__file__).resolve().parent.parent
GTFS = Namespace('http://vocab.gtfs.org/terms#')
SHAPES = Namespace('http://vocab.gtfs.org/shapes#')
# The gtfs:translation property links to a gtfs:Translation, it isn't used on one
SKIP = {('translations.txt', 'translation')}
# These used to be strings. shacl-conditions.ttl gives a warning for the old notation.
FORMER_STRINGS = {'startTime', 'endTime'}
# Neither the spec nor the vocabulary prescribes how to write these values
FREE = {'Language code', 'Email', 'Phone number'}


def read_mapping():
    with (ROOT / 'mapping.csv').open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def read_spec():
    """Return a dict from class to {property: 'Mandatory', 'Recommended', 'Optional' or 'Properties'}."""
    result = {}
    current = kind = None
    for line in (ROOT / 'spec.md').read_text(encoding='utf-8').splitlines():
        line = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', line)
        if line.startswith('#'):
            found = re.search(r'gtfs:([A-Z]\w+)', line)
            current, kind = found and found[1], None
        elif line.startswith('_'):
            found = re.match(r'_(Mandatory|Recommended|Optional|Properties)\b', line)
            kind = found and found[1]
        elif current and kind and re.match(r'\s*\* ', line):
            for name in re.findall(r'gtfs:([a-z]\w*)', re.split(r' - |: ', line)[0]):
                result.setdefault(current, {})[name] = kind
    return result


class Generator:
    def __init__(self):
        self.vocabulary = Graph().parse(ROOT / 'gtfs.ttl', format='turtle')
        self.conditions = Graph().parse(ROOT / 'shacl-conditions.ttl', format='turtle')
        self.rows = read_mapping()
        self.spec = read_spec()
        self.mapped = {t for r in self.rows for t in r['term'].split()}
        self.graph = Graph()
        for prefix, namespace in (('gtfs', GTFS), ('shapes', SHAPES), ('sh', SH)):
            self.graph.bind(prefix, namespace)
        # The classes of the resources in each file. The location_type gives the classes for stops.txt.
        self.classes = {r['file']: [r['term'][5:]] for r in self.rows if not r['field'] and r['term'] != 'none'}
        self.stops = self.terms('stops.txt', 'location_type', '0')
        self.classes['stops.txt'] = [t for r in self.rows if r['field'] == 'location_type' and r['value']
                                     for t in self.terms(r['file'], r['field'], r['value'])]

    def terms(self, *key):
        return next(r['term'].replace('gtfs:', '').split() for r in self.rows if (r['file'], r['field'], r['value']) == key)

    def add(self, subject, *pairs):
        for predicate, value in pairs:
            self.graph.add((subject, predicate, value))
        return subject

    def list(self, items):
        return Collection(self.graph, BNode(), items).uri

    # --- Values

    def any_datatype(self, name, *datatypes):
        """SHACL compares datatypes literally, so that 5 is not a xsd:nonNegativeInteger. Accept all equivalent ones."""
        shape = SHAPES[name]
        if (shape, None, None) not in self.graph:
            self.add(shape, (RDF.type, SH.NodeShape),
                     (SH['or'], self.list([self.add(BNode(), (SH.datatype, d)) for d in datatypes])))
        return [(SH.node, shape)]

    def integer(self):
        return self.any_datatype('Integer', XSD.integer, XSD.nonNegativeInteger, XSD.positiveInteger, XSD.int, XSD.long)

    def number(self):
        return self.any_datatype('Number', XSD.decimal, XSD.float, XSD.double, XSD.integer, XSD.nonNegativeInteger,
                                 XSD.positiveInteger, XSD.int, XSD.long)

    def reference(self, cls):
        """The resource can be described elsewhere, so its type is only checked when it is known."""
        shape = SHAPES[f'{cls}Reference']
        if (shape, None, None) not in self.graph:
            accepted = {'Location': self.classes['stops.txt'], 'Stop': self.stops}.get(cls, [cls])
            unknown = self.add(BNode(), (SH.property, self.add(BNode(), (SH.path, RDF.type), (SH.maxCount, Literal(0)))))
            self.add(shape, (RDF.type, SH.NodeShape), (SH.nodeKind, SH.BlankNodeOrIRI),
                     (SH['or'], self.list([self.add(BNode(), (SH['class'], GTFS[c])) for c in accepted] + [unknown])))
        return [(SH.node, shape)]

    def by_range(self, name):
        target = self.vocabulary.value(GTFS[name], RDFS.range)
        if target is None:
            return []
        if str(target).startswith(GTFS):
            return self.reference(str(target)[len(GTFS):])
        if target == XSD.date or target == XSD.boolean:
            return [(SH.datatype, target)]
        if target in (XSD.decimal, XSD.float):
            return self.number()
        if 'nteger' in target:
            return self.integer()
        if target == XSD.duration:
            return self.any_datatype('Duration', XSD.duration, XSD.dayTimeDuration)
        return [(SH.datatype, target)]

    def values(self, row, name):
        kind = row['type']
        enum = [r['term'] for r in self.rows if (r['file'], r['field']) == (row['file'], row['field'])
                and r['value'] and r['term'] != 'none']
        if enum and enum[0].startswith('gtfs:'):
            # Some instances have no value in GTFS, such as gtfs:UnlimitedTransfersAllowed
            cls = self.vocabulary.value(GTFS[name], RDFS.range)
            unmapped = [s for s in self.vocabulary.subjects(RDF.type, cls) if 'gtfs:' + s[len(GTFS):] not in self.mapped
                        and (s, OWL.deprecated, None) not in self.vocabulary]
            return [(SH['in'], self.list([GTFS[t[5:]] for t in enum] + sorted(unmapped)))]
        if enum and enum[0] not in ('"true"', '"false"'):
            return [(SH['in'], self.list([Literal(int(t.strip('"'))) for t in enum]))]
        if kind == 'Enum':
            return self.by_range(name)
        if kind in ('Text', 'String'):
            untagged = self.add(BNode(), (SH.datatype, XSD.string))
            return self.any_datatype('Text', XSD.string, RDF.langString) + [
                (SH.uniqueLang, Literal(True)), (SH.qualifiedValueShape, untagged), (SH.qualifiedMaxCount, Literal(1))]
        if 'ID' in kind.split() and kind != 'SPDX ID':
            return self.by_range(name) or [(SH.nodeKind, SH.Literal if kind == 'Unique ID' else SH.BlankNodeOrIRI)]
        if kind in ('URL', 'SPDX ID'):  # can be an IRI as well as a literal
            return [(SH.pattern, Literal('^https?://'))]
        if kind == 'Color':
            return [(SH.pattern, Literal('^[0-9A-Fa-f]{6}$'))]
        if kind == 'Currency code':
            return [(SH.pattern, Literal('^[A-Z]{3}$'))]
        if kind == 'Timezone':
            return [(SH.datatype, XSD.string)]
        if kind == 'Date':
            return [(SH.datatype, XSD.date)]
        if kind in ('Time', 'Local time'):
            duration = self.by_range(name)
            if name not in FORMER_STRINGS:
                return duration
            old = self.add(BNode(), (SH.datatype, XSD.string), (SH.pattern, Literal('^[0-9]{1,3}:[0-5][0-9]:[0-5][0-9]$')))
            return [(SH['or'], self.list([self.add(BNode(), *duration), old]))]
        if kind in ('Latitude', 'Longitude'):
            limit = 90 if kind == 'Latitude' else 180
            return self.number() + [(SH.minInclusive, Literal(-limit)), (SH.maxInclusive, Literal(limit))]
        if re.search('integer|float|Currency amount', kind, re.I):
            result = self.integer() if 'nteger' in kind else self.number()
            if kind.startswith('Non-negative'):
                result.append((SH.minInclusive, Literal(0)))
            elif kind.startswith('Positive'):
                result.append((SH.minExclusive, Literal(0)))
            elif kind.startswith('Non-zero'):
                result.append((SH['or'], self.list([self.add(BNode(), (SH.minExclusive, Literal(0))),
                                                    self.add(BNode(), (SH.maxExclusive, Literal(0)))])))
            return result
        if kind in FREE or kind == 'Object':
            return self.by_range(name)
        raise SystemExit(f'{row["file"]} {row["field"]}: add the GTFS type "{kind}" to build_shacl.py')

    # --- Shapes

    def conditional(self, cls):
        """The properties for which shacl-conditions.ttl defines when they are needed."""
        result = set()
        todo = list(self.conditions.subjects(SH.targetClass, GTFS[cls]))
        while todo:
            node = todo.pop()
            # With sh:in, it only tests for a certain value, e.g. of the gtfs:transferType
            if (node, SH.minCount, None) in self.conditions and (node, SH['in'], None) not in self.conditions:
                result.add(str(self.conditions.value(node, SH.path))[len(GTFS):])
            todo += [o for o in self.conditions.objects(node) if isinstance(o, BNode)]
        return result

    def node_shape(self, name, classes):
        return self.add(SHAPES[name], (RDF.type, SH.NodeShape), *((SH.targetClass, GTFS[c]) for c in classes))

    def property(self, name, classes, path, constraints, suffix=''):
        shape = SHAPES[f'{name}-{"-".join(path)}{suffix}']
        if (shape, None, None) in self.graph:
            return  # two fields for the same property
        self.add(self.node_shape(name, classes), (SH.property, shape))
        self.add(shape, (RDF.type, SH.PropertyShape), *constraints,
                 (SH.path, GTFS[path[0]] if len(path) == 1 else self.list([GTFS[p] for p in path])))

    def presence(self, classes, path, gtfs=''):
        for cls in classes:
            name = path[0]
            listed = self.spec.get(cls, {}).get(name)
            if name in self.conditional(cls) or (listed == 'Optional' and gtfs != 'Recommended'):
                continue
            if listed == 'Mandatory':
                self.property(cls, [cls], path, [(SH.minCount, Literal(1))], '-mandatory')
            elif gtfs in ('Required', 'Recommended'):
                self.property(cls, [cls], path, [
                    (SH.minCount, Literal(1)), (SH.severity, SH.Warning),
                    (SH.message, Literal(f'{" / ".join("gtfs:" + p for p in path)} is {gtfs.lower()} in GTFS', lang='en'))],
                    '-recommended')

    def generate(self):
        done = set()
        for row in self.rows:
            if not row['field'] or row['value'] or not row['term'].startswith('gtfs:') or (row['file'], row['field']) in SKIP:
                continue
            terms = [t[5:] for t in row['term'].split()]
            path = [t for t in terms if t[0].islower()]
            classes = self.classes.get(row['file'])
            many = False
            if classes is None:  # a link table: the other column is the subject
                subject = next(r for r in self.rows if r['file'] == row['file'] and r['field'] and r['term'] == 'none')
                classes = self.classes.get(re.search(r'\w+\.txt|$', subject['type'].replace('.', '.txt.'))[0])
                if classes is None:  # the subject can be in several files: use the classes that list it in the spec
                    continue
                many = True
                if (classes[0], path[0]) in done:
                    continue
            if terms[0][0].isupper():  # on another resource than that of the row
                classes = terms[:1]
                many = 'ID' in row['type']
            name = 'Location' if len(classes) > 1 else classes[0]
            if many:
                constraints = self.by_range(path[0]) or [(SH.nodeKind, SH.BlankNodeOrIRI)]
            else:
                constraints = self.values(row, path[-1])
                if row['type'] not in ('Text', 'String'):  # text can be repeated in other languages
                    constraints.append((SH.maxCount, Literal(1)))
            self.property(name, classes, path, constraints)
            self.presence(classes, path, '' if many or row['type'] == 'Unique ID' else row['presence'])  # the URI is the ID
            done |= {(c, path[0]) for c in classes}
        for cls, properties in self.spec.items():
            for name in properties:
                if (cls, name) not in done and self.by_range(name):
                    self.property(cls, [cls], [name], self.by_range(name))
                self.presence([cls], [name])
        self.add(URIRef(str(SHAPES)), (RDF.type, OWL.Ontology), (RDFS.label, Literal('SHACL shapes for Linked GTFS', lang='en')),
                 (RDFS.comment, Literal('Generated by scripts/build_shacl.py. Do not edit this file.', lang='en')))
        clashes = {s for s in self.conditions.subjects() if isinstance(s, URIRef) and (s, None, None) in self.graph}
        if clashes:
            raise SystemExit('shacl-conditions.ttl uses the name of a generated shape: ' + ', '.join(sorted(clashes)))
        self.graph += self.conditions
        return self.graph


def generate():
    return Generator().generate()


if __name__ == '__main__':
    turtle = generate().serialize(format='turtle')
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(turtle, encoding='utf-8')
    else:
        print(turtle)
