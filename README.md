# ontospy-examples

Example Ontology documentation auto generated via [Ontospy](https://github.com/lambdamusic/Ontospy).

See the examples: https://lambdamusic.github.io/ontospy-examples/

The source files are in [`rdf/`](rdf/), the generated documentation in [`docs/`](docs/), published with GitHub Pages. To regenerate it, from a checkout of Ontospy:

```bash
python -m ontospy.scripts.export_all -i path/to/ontospy-examples/rdf -o path/to/ontospy-examples/docs --theme stable
```

## Sources

The files added or updated in October 2026, and where they come from (all published under open licences by their maintainers):

| File | Ontology | Source |
|---|---|---|
| `bfo-2020-core.ttl` | Basic Formal Ontology 2020 (ISO/IEC 21838-2) | [BFO-ontology/BFO-2020](https://github.com/BFO-ontology/BFO-2020) |
| `brick-1.4.4.ttl` | Brick 1.4.4, buildings and their equipment, points and sensors: OWL classes that are also SHACL node shapes, at scale (1,794 classes, 2,219 shapes) | [Brick](https://brickschema.org/schema/1.4.4/Brick.ttl) |
| `cidoc-crm-7.1.3.ttl` | CIDOC CRM 7.1.3 (ISO 21127:2023), the official RDFS implementation, Turtle encoding (replaces Erlangen CRM 150929, i.e. CRM 6.2) | [CIDOC CRM SIG](https://gitlab.isl.ics.forth.gr/cidoc-crm/cidoc_crm_rdf/-/blob/master/7.1.3/other_encodings/CIDOC_CRM_v7.1.3.ttl) |
| `cito.rdf` | CiTO 2.9.0 (2026-09-03) | [SPAR Ontologies](http://purl.org/spar/cito) |
| `coar-resource-types.nt` | COAR Resource Types 3.2 (SKOS) | [coar-repositories/coar-vocabularies-website](https://github.com/coar-repositories/coar-vocabularies-website) |
| `dcat3.ttl` | Data Catalog Vocabulary (DCAT) 3 | [W3C](https://www.w3.org/ns/dcat3.ttl) |
| `dcterms.ttl` | DCMI Metadata Terms | [Dublin Core](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) |
| `dolce-basic-3.5.owl` | DOLCE-basic 3.5 (ISO/IEC 21838-3:2023), marked beta by its maintainers (replaces DOLCE-Lite 397) | [appliedontolab/DOLCE](https://github.com/appliedontolab/DOLCE/blob/main/OWL/DOLCEbasic.owl) |
| `fabio.rdf` | FaBiO 2.3.1 (2026-09-03) | [SPAR Ontologies](http://purl.org/spar/fabio) |
| `fibo-be.ttl` | FIBO Business Entities, release 2026Q2: its 45 modules merged into one file (without the regional `AllBE-*` aggregators) by [`tools/fibo_merge.py`](tools/fibo_merge.py), eg `python tools/fibo_merge.py 2026Q2 rdf/fibo-be.ttl` | [edmcouncil/fibo](https://github.com/edmcouncil/fibo/tree/master/BE) |
| `frbr.rdf` | Essential FRBR in OWL 2 DL 1.1.0 (2026-08-14) | [SPAR Ontologies](http://purl.org/spar/frbr) |
| `geosparql-1.1.ttl` | OGC GeoSPARQL 1.1 | [opengeospatial/ogc-geosparql](https://github.com/opengeospatial/ogc-geosparql/blob/1.1.0-ghpages/geosparql11/geo.ttl) (branch `1.1.0-ghpages`) |
| `oa.rdf` | W3C Web Annotation Vocabulary, Recommendation 2017 (replaces the 2013 Open Annotation draft) | [W3C](https://www.w3.org/ns/oa.rdf) |
| `odrl.ttl` | ODRL Information Model 2.2 | [W3C](https://www.w3.org/ns/odrl/2/) |
| `org.ttl` | The Organization Ontology | [W3C](https://www.w3.org/ns/org) |
| `pizza.ttl` | Pizza 2.0, converted to Turtle from the RDF/XML original (same triples) | [Protégé](https://protege.stanford.edu/ontologies/pizza/pizza.owl) |
| `prov-o.ttl` | PROV-O | [W3C](https://www.w3.org/ns/prov-o) |
| `qudt-shacl-3.5.2.ttl` | QUDT 3.5.2 schema, SHACL version: classes that are also node shapes, with named property shapes | [QUDT](https://qudt.org/3.5.2/schema/shacl/qudt) |
| `schemaorg-30.1.ttl` | Schema.org 30.1 (`https://schema.org/` namespace), 1,038 types and 1,694 properties | [schema.org](https://schema.org/version/latest/schemaorg-current-https.ttl) (released 2026-09-16) |
| `skos.rdf` | SKOS | [W3C](http://www.w3.org/2004/02/skos/core) |
| `sosa.ttl`, `ssn.ttl` | SOSA and SSN | [W3C/OGC](https://www.w3.org/ns/ssn/) |
| `spdx-3.0.1.ttl` | SPDX 3.0.1 model (ISO/IEC 5962), OWL classes and SHACL shapes in one file, with prefixes named after the profiles (`core:`, `software:`...) instead of `ns1:`, `ns2:`... | [SPDX](https://spdx.org/rdf/3.0.1/spdx-model.ttl) |
| `time.owl` | OWL-Time, W3C Recommendation 2017, RDF/XML (replaces the 2006 draft) | [W3C](https://www.w3.org/2006/time.rdf) |

## Changelog

- **2026-12-16**: regenerated with Ontospy 2.9, still 35 ontologies (345 MB).
    - A new home page per ontology, with its metadata, namespaces and statistics, and an Ontologies tab for sources with several ontologies (eg FIBO BE's 45 modules); deprecated entities are marked.
    - The small tree at the top of each entity page shows a class with several parents once, and no longer makes the pages scroll sideways.
    - Brick's 388 SHACL shapes without a URI are named after the shape that uses them and their path (eg `shape-brickadjust_sensor-bricklastknownvalue.html`), so their pages keep their names from now on; this rebuild renames them one last time.
- **2026-12-15**: regenerated with Ontospy 2.8, still 35 ontologies (328 MB).
    - A class with no triples of its own (one only referred to, eg a superclass defined in another ontology) no longer shows another entity's Turtle in its Implementation panel: its page says it's defined elsewhere. In FIBO BE, 53 class pages had the wrong code.
    - Labels in several languages are chosen in a fixed order, so titles no longer change between builds.
- **2026-10-20**: regenerated with Ontospy 2.7, now 35 ontologies (331 MB).
    - Added schema.org 30.1 and Brick 1.4.4, see Sources above. They were too large before: each page repeated the sidebar's list of every entity, and each class page the properties of all its superclasses, which Ontospy 2.7 writes once instead (`sidebar.js`, `usage.js`). With 2.6, Brick alone came to 1.6 GB, over GitHub Pages' 1 GB limit; now 141 MB, and schema.org 64 MB.
    - The statistics pages show the hierarchy and the density of the classes, properties and concepts, with a drawer for each entity's details.
    - The sidebar and the class pages' Usage tables need JavaScript.
    - Updated nine sources to their current versions, see Sources above: CIDOC CRM 7.1.3 (from Erlangen CRM / CRM 6.2), the W3C Web Annotation Vocabulary (from the 2013 Open Annotation draft), OWL-Time 2017 (from the 2006 draft), DOLCE-basic 3.5 (from DOLCE-Lite 397), FaBiO 2.3.1, CiTO 2.9.0, FRBR 1.1.0, Pizza 2.0 and FIBO BE 2026Q2. CIDOC CRM's and DOLCE's pages have new addresses (`cidoc-crm-713ttl/`, `dolce-basic-35owl/`); the others keep theirs.
    - Kept as they are, though no longer maintained or online: GoodRelations, the Springer Nature SciGraph and Nature ontologies, HuCit, Muninn naval, Semantic Bible and whisky.
- **2026-10-19**: regenerated with Ontospy 2.6, now 33 ontologies.
    - Added two ontologies that ship with SHACL shapes, see Sources above: SPDX 3.0.1 and the QUDT 3.5.2 schema (SHACL version).
    - Removed the DCAT-AP 3 SHACL shapes: their targets are classes of other ontologies (DCAT, Dublin Core...), which aren't in the file, so the documentation had shapes only and little to browse.
    - Shape pages now show the shapes' constraints: their targets, and a table of their property constraints (path, name and description, min and max count, value type and the other constraints, eg `sh:in`, `sh:pattern` or `sh:or`). Before, the table was only filled through a target class defined in the same file.
    - Class pages show the property shapes of classes that are node shapes themselves (SPDX, QUDT), and of named property shapes.
- **2026-10-13**: regenerated with Ontospy 2.5, now 32 ontologies.
    - Added widely used standards and vocabularies, see Sources above: PROV-O, DCAT 3, Dublin Core Terms, SKOS, SOSA, SSN, W3C ORG, ODRL, GeoSPARQL 1.1, BFO 2020 (replacing BFO 1.1), FIBO Business Entities, the COAR Resource Types thesaurus (SKOS) and the DCAT-AP 3 SHACL shapes, the first SHACL example.
    - Removed dated, toy or very niche ones: GOLD 2010, Countries, Koala, InstructionalObjects, Uncertainty, LiMo, Resume, EthOn, Finlex (laki) and Conflict.
    - Each ontology's namespaces section now lists only the prefixes it uses or declares, rather than all of rdflib's defaults.
- **2026-10-12**: regenerated with Ontospy 2.4, for all 30 ontologies.
    - The index page is now a table with each ontology's title, description and number of classes, properties, concepts and shapes.
    - Each ontology keeps the same Bootswatch theme across regenerations (`--theme stable`, picked from the file name), instead of a random one each time.
    - The documentation reflects the fixes in Ontospy 2.3 and 2.4, eg properties with no domain or range of their own now show those of their superproperties, property types are reported correctly (eg Pizza's `hasBase` is an `owl:ObjectProperty`, not an `owl:FunctionalProperty`), each property page lists all its types, and namespace prefixes declared in the source files are used. See the [Ontospy changelog](https://lambdamusic.github.io/Ontospy/pages/changelog.html).
- **2022-11-16**: regenerated with Ontospy 2.
- **2021-12**: new index page; RDF sources added to the repository.
- **2021-08**: first version.
