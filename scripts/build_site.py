#!/usr/bin/env python3
"""Build the website from spec.md, gtfs.ttl and mapping.csv into _site. Needs rdflib and markdown-it-py."""
import csv
import re
import shutil
import sys
from datetime import date
from html import escape
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token
from rdflib import DCTERMS, FOAF, OWL, RDF, RDFS, XSD, Graph, Namespace, URIRef

from build_shacl import generate

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / '_site'
NS = 'http://vocab.gtfs.org/terms#'
GTFS = Namespace(NS)
ADMS = Namespace('http://www.w3.org/ns/adms#')
REPOSITORY = 'https://github.com/OpenTransport/linked-gtfs'
DESCRIPTION = ('Linked GTFS is a mapping of the General Transit Feed Specification (GTFS) towards RDF. '
               'It describes public transport timetables as Linked Data.')
DOWNLOADS = [('gtfs.ttl', 'Download the vocabulary (Turtle)'),
             ('alignments-backwards-compatible.ttl', 'Download the alignments (Turtle)'),
             ('shacl.ttl', 'Download the SHACL shapes (Turtle)'),
             ('mapping.csv', 'Download the GTFS mapping (CSV)')]

PAGE = '''<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <title>{title}</title>
    <meta name="description" content="{description}">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta property="og:title" content="{title}">
    <meta property="og:type" content="website">
    <meta property="og:description" content="{description}">
    <link rel="alternate" type="text/turtle" href="gtfs.ttl" title="Linked GTFS vocabulary">
    <link rel="license" href="{license}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;display=swap" rel="stylesheet">
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <a class="skip-link" href="#content">Skip to content</a>
    <header class="site-header">
      <div class="header-inner">
        <a class="site-brand" href="./">Linked GTFS</a>
        <nav class="site-nav" aria-label="Main navigation">
          <ul>
            <li><a href="./"{spec_current}>Specification</a></li>
            <li><a href="terms"{terms_current}>Vocabulary</a></li>
            <li><a href="{repository}">GitHub <span aria-hidden="true">↗</span></a></li>
          </ul>
        </nav>
      </div>
    </header>
    <div class="spec-shell">
      <aside class="spec-sidebar" aria-label="Page navigation">
        <p class="spec-title">{sidebar_title}</p>
{downloads}
        <nav aria-label="On this page">
{navigation}
        </nav>
      </aside>
      <main class="spec-document" id="content">
{content}
      </main>
    </div>
    <footer class="site-footer">
      <div class="footer-inner">
        <p>Linked GTFS is available under the <a href="{license}">CC BY 3.0</a> license.</p>
        <a href="{repository}">Source on GitHub <span aria-hidden="true">↗</span></a>
      </div>
    </footer>
  </body>
</html>
'''

vocabulary = Graph().parse(ROOT / 'gtfs.ttl', format='turtle')
TERMS = {str(s)[len(NS):] for s in vocabulary.subjects(RDF.type) if str(s).startswith(NS) and str(s) != NS}
DOCUMENT = URIRef('http://vocab.gtfs.org/terms')
LICENSE = str(next(vocabulary.objects(DOCUMENT, URIRef('http://creativecommons.org/ns#license'))))
MODIFIED = date.fromisoformat(str(next(vocabulary.objects(DOCUMENT, DCTERMS.modified))))
EDITORS = sorted((str(vocabulary.value(c, FOAF.name)) for c in vocabulary.objects(URIRef(NS), DCTERMS.creator)),
                 key=lambda name: name.split()[-1], reverse=True)


def render_page(filename, title, sidebar_title, navigation, content):
    links = '\n'.join(f'          <a{" class=" + chr(34) + "sub" + chr(34) if level > 2 else ""} href="#{escape(anchor)}">'
                      f'{escape(text)}</a>' for level, anchor, text in navigation)
    downloads = '\n'.join(f'        <a href="{f}">{text}</a>' for f, text in DOWNLOADS)
    current = ' aria-current="page"'
    (OUT / filename).write_text(PAGE.format(
        title=escape(title), description=escape(DESCRIPTION), license=LICENSE, repository=REPOSITORY,
        spec_current=current if filename == 'index.html' else '', terms_current=current if filename == 'terms.html' else '',
        sidebar_title=sidebar_title, navigation=links, downloads=downloads, content=content), encoding='utf-8')


# --- The specification

def link_terms(tokens):
    """Link each gtfs: term in a text that is not a link yet."""
    result = []
    depth = 0
    for token in tokens:
        depth += token.nesting if token.type.startswith('link') else 0
        if token.type != 'text' or depth:
            result.append(token)
            continue
        for i, part in enumerate(re.split(r'\bgtfs:(\w+)', token.content)):
            if i % 2 and part in TERMS:
                opening = Token('link_open', 'a', 1)
                opening.attrs = {'href': NS + part}
                result += [opening, Token('text', '', 0, content='gtfs:' + part), Token('link_close', 'a', -1)]
            elif i % 2 or part:
                result.append(Token('text', '', 0, content='gtfs:' + part if i % 2 else part))
    return result


def build_spec():
    tokens = MarkdownIt('commonmark').enable('table').parse((ROOT / 'spec.md').read_text(encoding='utf-8'))
    navigation = []
    for i, token in enumerate(tokens):
        if token.type == 'inline':
            token.children = link_terms(token.children)
            for child in token.children:
                href = child.attrs.get('href', '') if child.type == 'link_open' else ''
                if href.startswith(NS):
                    child.attrs['href'] = 'terms#' + href[len(NS):]
        if token.type in ('heading_open', 'heading_close') and token.tag != 'h1':
            token.tag = f'h{int(token.tag[1]) - 1}'  # spec.md has no second level
        if token.type == 'heading_open' and token.tag != 'h1':
            text = ''.join(c.content for c in tokens[i + 1].children if c.type in ('text', 'code_inline'))
            term = re.fullmatch(r'gtfs:(\w+)', text)
            # A class gets its own name as anchor, the others get the same anchor as on GitHub
            anchor = term[1] if term else re.sub(r'[^\w\- ]', '', text.lower()).replace(' ', '-')
            token.attrs['id'] = anchor
            navigation.append((int(token.tag[1]), anchor, text.replace('gtfs:', '')))
    html = MarkdownIt('commonmark').enable('table').renderer.render(tokens, MarkdownIt('commonmark').options, {})
    intro = (f'<p class="lead">{escape(DESCRIPTION)}</p>\n'
             f'<p><strong>Last modified on {MODIFIED.day} {MODIFIED:%B %Y}.</strong> Editors: {escape(", ".join(EDITORS))}. '
             f'All semantics are derived from the <a href="https://gtfs.org/documentation/schedule/reference/">GTFS Schedule '
             f'reference</a>. Each term is defined in the <a href="terms">vocabulary</a>.</p>\n')
    html = html.replace('</h1>\n', '</h1>\n' + intro, 1)
    render_page('index.html', 'Linked GTFS specification', 'Specification', navigation, html)


# --- The vocabulary

def english(subject, predicate):
    return [str(o) for o in vocabulary.objects(subject, predicate) if getattr(o, 'language', None) in (None, 'en')]


def link(node):
    uri = str(node)
    if uri.startswith(NS):
        return f'<a href="#{uri[len(NS):]}">gtfs:{uri[len(NS):]}</a>'
    for prefix, namespace in (('xsd', str(XSD)), ('geosparql', 'http://www.opengis.net/ont/geosparql#')):
        if uri.startswith(namespace):
            return f'<a href="{escape(uri)}">{prefix}:{escape(uri[len(namespace):])}</a>'
    return f'<a href="{escape(uri)}">{escape(uri)}</a>'


def prose(text):
    text = re.sub(r'\bgtfs:(\w+)', lambda m: link(GTFS[m[1]]) if m[1] in TERMS else m[0], escape(text, quote=False))
    return re.sub(r'(?<!["\'>])\bhttps?://[\w./\-]*[\w/]', lambda m: f'<a href="{m[0]}">{m[0]}</a>', text)


def build_terms():
    fields = {}
    with (ROOT / 'mapping.csv').open(newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            for term in row['term'].split():
                if term.startswith('gtfs:'):
                    name = row['file'] + (f': {row["field"]}' if row['field'] else '') + (f' = {row["value"]}' if row['value'] else '')
                    fields.setdefault(term[5:], []).append(name)

    def entry(term):
        node = GTFS[term]
        types = [o for o in vocabulary.objects(node, RDF.type) if str(o).startswith(NS)]
        instances = sorted(s for s in vocabulary.subjects(RDF.type, node))
        rows = [('URI', [f'<code>{NS}{term}</code>']),
                ('Instance of', map(link, sorted(types))),
                ('Subclass of', map(link, sorted(vocabulary.objects(node, RDFS.subClassOf)))),
                ('Subproperty of', map(link, sorted(vocabulary.objects(node, RDFS.subPropertyOf)))),
                ('Domain', map(link, vocabulary.objects(node, RDFS.domain))),
                ('Range', map(link, vocabulary.objects(node, RDFS.range))),
                ('Instances', map(link, instances)),
                ('Replaced by', map(link, vocabulary.objects(node, DCTERMS.isReplacedBy))),
                ('In GTFS', (f'<code>{escape(f)}</code>' for f in fields.get(term, [])))]
        rows = [(name, ', '.join(values)) for name, values in rows]
        notes = english(node, RDFS.comment) + english(node, ADMS.versionNotes)
        badge = ' <span class="badge">Deprecated</span>' if term in deprecated else ''
        return (f'<section class="term" id="{term}">\n<h3><a href="#{term}">gtfs:{term}</a>{badge}</h3>\n'
                + f'<p><strong>{escape(", ".join(english(node, RDFS.label)))}</strong></p>\n'
                + ''.join(f'<p>{prose(n)}</p>\n' for n in notes)
                + '<dl>\n' + ''.join(f'<dt>{n}</dt><dd>{v}</dd>\n' for n, v in rows if v) + '</dl>\n</section>\n')

    deprecated = {str(s)[len(NS):] for s in vocabulary.subjects(OWL.deprecated)}
    classes = {t for t in TERMS if (GTFS[t], RDF.type, RDFS.Class) in vocabulary}
    properties = {t for t in TERMS if (GTFS[t], RDF.type, RDF.Property) in vocabulary}
    groups = [('classes', 'Classes', classes - deprecated), ('properties', 'Properties', properties - deprecated),
              ('instances', 'Instances', TERMS - classes - properties - deprecated), ('deprecated', 'Deprecated terms', deprecated)]
    content = ['<h1>Linked GTFS vocabulary</h1>',
               f'<p class="lead">All {len(TERMS)} terms of the Linked GTFS vocabulary, in the namespace <code>{NS}</code>.</p>',
               '<p>This page is generated from <a href="gtfs.ttl">gtfs.ttl</a>. '
               'The <a href="./">specification</a> describes how to use the terms together.</p>']
    navigation = []
    for anchor, title, terms in groups:
        assert anchor not in TERMS
        navigation.append((2, anchor, title))
        navigation += [(3, t, t) for t in sorted(terms, key=str.lower)]
        content.append(f'<h2 id="{anchor}">{title}</h2>')
        content += [entry(t) for t in sorted(terms, key=str.lower)]
    render_page('terms.html', 'Linked GTFS vocabulary', 'Vocabulary', navigation, '\n'.join(content))


def check_links():
    """Return all links within the website that do not work."""
    pages = {p.name: p.read_text(encoding='utf-8') for p in OUT.glob('*.html')}
    ids = {name: re.findall(r'\sid="([^"]*)"', html) for name, html in pages.items()}
    errors = [f'{name}: #{i} is used twice' for name, found in ids.items() for i in set(found) if found.count(i) > 1]
    for name, html in pages.items():
        for href in set(re.findall(r'\shref="([^"]*)"', html)):
            if re.match(r'[a-z]+:', href):
                continue
            path, _, fragment = href.partition('#')
            target = {'': name, './': 'index.html', 'terms': 'terms.html'}.get(path, path)
            if not (OUT / target).is_file() or (fragment and fragment not in ids.get(target, [])):
                errors.append(f'{name}: the link to {href} does not work')
    return errors


shutil.rmtree(OUT, ignore_errors=True)
OUT.mkdir()
shutil.copy(ROOT / 'site' / 'style.css', OUT)
generate().serialize(OUT / 'shacl.ttl', format='turtle')
for filename, _ in DOWNLOADS:
    if filename != 'shacl.ttl':
        shutil.copy(ROOT / filename, OUT)
build_spec()
build_terms()
problems = check_links()
if problems:
    sys.exit('\n'.join(sorted(problems)))
print(f'Built {OUT}')
