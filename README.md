# ontospy-examples

Example Ontology documentation auto generated via [Ontospy](https://github.com/lambdamusic/Ontospy).

See the examples: https://lambdamusic.github.io/ontospy-examples/

The source files are in [`rdf/`](rdf/), the generated documentation in [`docs/`](docs/), published with GitHub Pages. To regenerate it, from a checkout of Ontospy:

```bash
python -m ontospy.scripts.export_all -i path/to/ontospy-examples/rdf -o path/to/ontospy-examples/docs --theme stable
```

## Sources

The files added in October 2026, and where they come from (all published under open licences by their maintainers):

| File | Ontology | Source |
|---|---|---|
| `bfo-2020-core.ttl` | Basic Formal Ontology 2020 (ISO/IEC 21838-2) | [BFO-ontology/BFO-2020](https://github.com/BFO-ontology/BFO-2020) |
| `brick-1.4.4.ttl` | Brick 1.4.4, buildings and their equipment, points and sensors: OWL classes that are also SHACL node shapes, at scale (1,794 classes, 2,219 shapes) | [Brick](https://brickschema.org/schema/1.4.4/Brick.ttl) |
| `coar-resource-types.nt` | COAR Resource Types 3.2 (SKOS) | [coar-repositories/coar-vocabularies-website](https://github.com/coar-repositories/coar-vocabularies-website) |
| `dcat3.ttl` | Data Catalog Vocabulary (DCAT) 3 | [W3C](https://www.w3.org/ns/dcat3.ttl) |
| `dcterms.ttl` | DCMI Metadata Terms | [Dublin Core](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) |
| `fibo-be.ttl` | FIBO Business Entities, merged into one file (without the regional `AllBE-*` aggregators) | [edmcouncil/fibo](https://github.com/edmcouncil/fibo/tree/master/BE) |
| `geosparql-1.1.ttl` | OGC GeoSPARQL 1.1 | [opengeospatial/ogc-geosparql](https://github.com/opengeospatial/ogc-geosparql/blob/1.1.0-ghpages/geosparql11/geo.ttl) (branch `1.1.0-ghpages`) |
| `odrl.ttl` | ODRL Information Model 2.2 | [W3C](https://www.w3.org/ns/odrl/2/) |
| `org.ttl` | The Organization Ontology | [W3C](https://www.w3.org/ns/org) |
| `prov-o.ttl` | PROV-O | [W3C](https://www.w3.org/ns/prov-o) |
| `qudt-shacl-3.5.2.ttl` | QUDT 3.5.2 schema, SHACL version: classes that are also node shapes, with named property shapes | [QUDT](https://qudt.org/3.5.2/schema/shacl/qudt) |
| `schemaorg-30.1.ttl` | Schema.org 30.1 (`https://schema.org/` namespace), 1,038 types and 1,694 properties | [schema.org](https://schema.org/version/latest/schemaorg-current-https.ttl) (released 2026-09-16) |
| `skos.rdf` | SKOS | [W3C](http://www.w3.org/2004/02/skos/core) |
| `sosa.ttl`, `ssn.ttl` | SOSA and SSN | [W3C/OGC](https://www.w3.org/ns/ssn/) |
| `spdx-3.0.1.ttl` | SPDX 3.0.1 model (ISO/IEC 5962), OWL classes and SHACL shapes in one file, with prefixes named after the profiles (`core:`, `software:`...) instead of `ns1:`, `ns2:`... | [SPDX](https://spdx.org/rdf/3.0.1/spdx-model.ttl) |

## Changelog

- **2026-10-20**: regenerated with Ontospy 2.7, now 35 ontologies.
    - Added schema.org 30.1 and Brick 1.4.4, see Sources above. They were too large before: each page repeated the sidebar's list of every entity, and each class page the properties of all its superclasses, which Ontospy 2.7 writes once instead (`sidebar.js`, `usage.js`). With 2.6, Brick alone came to 1.6 GB, over GitHub Pages' 1 GB limit; now 141 MB, and schema.org 64 MB. The whole site is 327 MB, from 307 MB for 33 ontologies.
    - The statistics pages show the hierarchy and the density of the classes, properties and concepts, with a drawer for each entity's details.
    - The sidebar and the class pages' Usage tables need JavaScript.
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
