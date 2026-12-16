#!/usr/bin/env python3
"""Compare the GTFS Schedule reference with mapping.csv.

Usage:
  gtfs_sync.py report [reference.md]   Print a Markdown report of all differences. Prints nothing when in sync.
  gtfs_sync.py update [reference.md]   Update mapping.csv. New rows get an empty term, to be filled in by hand.

Without reference.md, the latest version is downloaded. This script only needs the Python standard library.
"""
import csv
import re
import sys
import urllib.request
from pathlib import Path

SOURCE = 'https://raw.githubusercontent.com/MobilityData/gtfs/master/gtfs/spec/en/reference.md'
MAPPING = Path(__file__).resolve().parent.parent / 'mapping.csv'
COLUMNS = ['file', 'field', 'value', 'type', 'presence', 'definition', 'term', 'note']
KEY = ('file', 'field', 'value')
UPSTREAM = ('type', 'presence', 'definition')
PRESENCE = re.compile(r'(Conditionally )?(Required|Optional|Recommended|Forbidden)')
DATATYPES = [('Non-negative integer', 'xsd:nonNegativeInteger'), ('Positive integer', 'xsd:positiveInteger'),
             ('integer', 'xsd:integer'), ('float', 'xsd:decimal'), ('Date', 'xsd:date'), ('Time', 'xsd:duration'),
             ('Text', 'xsd:string')]


def clean(text):
    text = re.sub(r'<[^>]*>|&nbsp;', ' ', text)
    text = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    return re.sub(r'\s+', ' ', text.replace('`', '').replace('*', '').replace('\\', '')).strip()


def parse(markdown):
    """Return a dict from (file, field, value) to the upstream columns."""
    rows = {}
    file = None
    parents = []
    for line in markdown.splitlines():
        heading = re.match(r'#{1,6}\s+(.*?)\s*$', line)
        if heading:
            name = heading[1].replace('\\', '')
            file = name if re.fullmatch(r'[a-z_]+\.(txt|geojson)', name) else None
            parents = []
            if file:
                rows[(file, '', '')] = dict.fromkeys(UPSTREAM, '')
            continue
        if not file or not line.lstrip().startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 4 or not PRESENCE.fullmatch(clean(cells[2])):
            continue  # a header, or a table with examples
        field = clean(cells[0]).lstrip('- ')
        if file.endswith('.geojson'):  # the indentation shows how the fields are nested
            depth = cells[0].split('-')[0].count('&nbsp;') // 4
            parents = parents[:depth] + [field]
            field = '.'.join(parents)
        description = '|'.join(cells[3:])
        rows[(file, field, '')] = {'type': clean(cells[1]), 'presence': clean(cells[2]), 'definition': ''}
        if clean(cells[1]) != 'Enum':
            continue
        for part in re.split(r'<br\s*/?>', description):
            value = re.match(r'\s*(?:-\s*)?`(-?\d+)`\s*(?:or empty|\(or empty\))?\s*-\s*(.*)', part)
            if value:
                # A value can be explained several times, e.g. for stops with and without a parent station
                row = rows.setdefault((file, field, value[1]), dict.fromkeys(UPSTREAM, ''))
                meaning = re.split(r'(?<=[a-z)])\.\s+(?=[A-Z])|<hr>', value[2])[0]
                row['definition'] = ' / '.join(filter(None, [row['definition'], clean(meaning).rstrip('.')]))
    if len(rows) < 100:
        raise SystemExit('Could not parse the GTFS reference: its structure has probably changed.')
    return rows


def read_mapping():
    with MAPPING.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def diff(reference, mapping):
    known = {tuple(r[k] for k in KEY): r for r in mapping}
    added = [k for k in reference if k not in known]
    removed = [k for k in known if k not in reference]
    changed = [(k, c, known[k][c], reference[k][c]) for k in reference if k in known
               for c in UPSTREAM if known[k][c] != reference[k][c]]
    return added, removed, changed


def label(key):
    file, field, value = key
    return file + (f': {field}' if field else '') + (f' = {value}' if value else '')


def draft(key, row):
    """A starting point in Turtle for a new field. The name and the model still need a human decision."""
    file, field, value = key
    name = re.sub(r'_(\w)', lambda m: m[1].upper(), re.sub(r'_id$', '', field.split('.')[-1]))
    words = re.sub(r'_id$', '', field).replace('_', ' ').title()
    datatype = next((d for t, d in DATATYPES if t.lower() in row['type'].lower()), None)
    if row['type'] in ('Enum', 'ID') or 'ID' in row['type']:
        datatype = None
    lines = [f'gtfs:{name} a rdf:Property ;', '    status:term_status "unstable"@en ;', f'    rdfs:label "{words}"@en ;',
             '    rdfs:comment "TODO"@en ;', f'    gtfs:comment "This is the {field} field in {file}"@en ;']
    if datatype:
        lines.append(f'    rdfs:range {datatype} ;')
    return lines + ['    rdfs:seeAlso <https://gtfs.org/documentation/schedule/reference/#' + file.replace('.', '') + '> .', '']


def report(reference, mapping):
    added, removed, changed = diff(reference, mapping)
    out = []
    # Upstream text is put in code blocks, so that it cannot mention people or add links
    if added:
        out += ['## New in GTFS', '', '```text']
        for k in added:
            details = ' | '.join(filter(None, (reference[k][c] for c in UPSTREAM)))
            out.append(f'+ {label(k)}' + (f'  [{details}]' if details else '  [new file]'))
        out += ['```', '']
        fields = [k for k in added if k[1] and not k[2]]
        if fields:
            out += ['<details><summary>Draft of the new properties in Turtle</summary>', '', '```turtle']
            for k in fields:
                out += draft(k, reference[k])
            out += ['```', '', '</details>', '']
    if changed:
        out += ['## Changed in GTFS', '', '```text']
        out += [f'~ {label(k)} ({c})\n    was: {old or "(empty)"}\n    now: {new or "(empty)"}' for k, c, old, new in changed]
        out += ['```', '']
    if removed:
        out += ['## Removed from GTFS', '', '```text'] + [f'- {label(k)}' for k in removed] + ['```', '']
    if out:
        out = ['The [GTFS Schedule reference](https://gtfs.org/documentation/schedule/reference/) differs from `mapping.csv`.', '',
               'To process this: run `python3 scripts/gtfs_sync.py update`, fill in the empty terms in `mapping.csv`, '
               'and update `gtfs.ttl` and `spec.md`.', ''] + out
    return '\n'.join(out)


def update(reference, mapping):
    known = {tuple(r[k] for k in KEY): r for r in mapping}
    with MAPPING.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, COLUMNS, lineterminator='\n')
        writer.writeheader()
        for key, row in reference.items():
            old = known.get(key, {'term': '', 'note': ''})
            writer.writerow({**dict(zip(KEY, key)), **row, 'term': old['term'], 'note': old['note']})


def main():
    if len(sys.argv) not in (2, 3) or sys.argv[1] not in ('report', 'update'):
        raise SystemExit(__doc__)
    if len(sys.argv) == 3:
        markdown = Path(sys.argv[2]).read_text(encoding='utf-8')
    else:
        with urllib.request.urlopen(SOURCE, timeout=60) as response:
            markdown = response.read().decode('utf-8')
    reference = parse(markdown)
    mapping = read_mapping() if MAPPING.exists() else []
    if sys.argv[1] == 'update':
        update(reference, mapping)
    else:
        text = report(reference, mapping)
        if text:
            print(text)


if __name__ == '__main__':
    main()
