# Linked GTFS

The Linked General Transit Feed Specification (Linked GTFS) is a mapping of the GTFS in CSV reference towards RDF. It stays as close as possible to the CSV reference, including small additions to enhance usability.

See also:
 * The [website](https://opentransport.github.io/linked-gtfs/), with the spec and a page that describes each term
 * The [vocabulary](gtfs.ttl) in Turtle, with the namespace `http://vocab.gtfs.org/terms#`
 * The [public CSV specification](https://gtfs.org/documentation/schedule/reference/) where all semantics are derived from
 * The [spec](spec.md)
 * The [backwards compatible alignments](alignments-backwards-compatible.ttl), which let an OWL 2 RL reasoner derive current terms from older data, and link to vocabularies such as DCAT, DCTERMS and FOAF

### Validating data

[SHACL shapes](https://opentransport.github.io/linked-gtfs/shacl.ttl) are published on the website. To validate a file, use for example [pySHACL](https://github.com/RDFLib/pySHACL):

```
pip install pyshacl
pyshacl --allow-warnings -s shacl.ttl data.ttl
```

[scripts/build_shacl.py](scripts/build_shacl.py) generates the shapes from `mapping.csv`, `gtfs.ttl` and the lists of properties in `spec.md`. Only the rules for properties that depend on each other are written by hand, in [shacl-conditions.ttl](shacl-conditions.ttl). Each of these rules has a test in [tests/shacl-invalid.ttl](tests/shacl-invalid.ttl).

### Keeping up with GTFS

[mapping.csv](mapping.csv) maps each file, field and enum value of the CSV specification to a term of this vocabulary. The `term` column contains one of these:
 * one or more `gtfs:` terms. When a class comes before a property, the property is used on that class instead of on the class of the file.
 * a literal, such as `"true"`
 * `uri`, when an identifier is used for the URI of the resource
 * `none`, when there is no term for it. The note explains why.

Every week, a GitHub Action compares the mapping with the [latest CSV specification](https://github.com/MobilityData/gtfs/blob/master/gtfs/spec/en/reference.md), and opens an issue when something changed. To process such a change:
 1. Run `python3 scripts/gtfs_sync.py update`. This adds the new fields to `mapping.csv` with an empty term.
 2. Add the terms to [gtfs.ttl](gtfs.ttl) and [spec.md](spec.md), and fill them in in `mapping.csv`.
 3. When a field is conditionally required or forbidden, add the rule to `shacl-conditions.ttl`, with a test. The comparison does not detect when only the text of a condition changes.
 4. Run `pip install -r requirements.txt` and `python3 scripts/check.py`. This verifies that all files are consistent, and also runs on each pull request.

### Website

A GitHub Action publishes the [website](https://opentransport.github.io/linked-gtfs/) on each push to `master`. To see it locally, run `pip install -r requirements.txt` and `python3 scripts/build_site.py`, and open `_site/index.html`. The links to the vocabulary page need a server that can serve `terms.html` as `terms`, like GitHub Pages does.

### Editors

 * Pieter Colpaert ([KNoWS](https://knows.idlab.ugent.be) - IDLab - Ghent University - imec)
 * Andrew Byrd (Conveyal)

## Context

The [General Transit Feed Specification (GTFS)](https://gtfs.org/documentation/schedule/reference/) defines an open standard data format for public transport schedules. Unlike other public transport data standards, it emerged to meet specific practical needs in passenger information systems and is a relatively simple tabular format. GTFS first appeared in 2005 through cooperation between a public agency and a private company, as a way for Portland, Oregon's TriMet agency to provide schedule data for the then-experimental Google Transit routing service. The standard is now maintained and revised through a [public process](https://gtfs.org/community/governance/gtfs-schedule-governance/change-process/) on [GitHub](https://github.com/MobilityData/gtfs). For more information on the origins of GTFS, see [chapter 10 of Beyond Transparency](https://web.archive.org/web/20150107061548/http://beyondtransparency.org/chapters/part-2/pioneering-open-data-standards-the-gtfs-story/).

An analysis of archived public feeds in the summer of 2012 found that after a period of rapid growth, "about one fourth of the agencies in the U.S. have open route and schedule data, representing about 85 percent of the total passenger-miles served." [[1]](https://web.archive.org/web/20150210163247/http://blog.openplans.org/2012/07/in-public-transit-the-number-of-passenger-miles-served-by-agencies-with-open-data-has-skyrocketed/) Open transit data is also becoming widely available in Europe. Most of this data is provided in the GTFS format either directly by transport agencies or by third party data aggregators.
