# Taxonomies

[SoundHub data standard](../../README.md) · Draft for partner review

The data standard defines how to identify concepts and interpret classifications. Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The overview, examples, review guidance and open questions set no requirements.

**For reviewers** — Check what a model score means after the taxonomy changes. Cite the rule identifier or definition when you report a disagreement.

[Conceptual model](#conceptual-model) · [Concept specifications](#concept-specifications) · [Rules across concepts](#rules-across-concepts) · [Related material](#related-material)

## Conceptual model

The diagram and table summarise the definitions and rules below. Dashed arrows show optional links.

```mermaid
flowchart TD
    T[Taxonomy version] -->|defines| C[Concept]
    C -->|has at least one| L[Label]
    C -.->|may refer to| X[Entry in an external source]
    A[Classification] -->|refers to| C
    A -->|uses| T
```

| Review question | Where to find the rule |
| --- | --- |
| Which version gives a classification its meaning? | [Taxonomy](#taxonomy) |
| Can two concepts share a label? | [Concepts and labels](#concepts-and-labels) |
| Does a shared GBIF key mean the same concept? | [Concepts and labels](#concepts-and-labels) |
| When does a concept change identity? | [Concept identity across versions](#concept-identity-across-versions) |

## Decision notes

### Concept specifications

#### Taxonomy

A **taxonomy** is a versioned collection of concepts that people and models use to classify things. Each version defines what its concepts mean.

**TAX-01 — Interpretation.** To interpret a classification, use the taxonomy version that the reviewer or model used for each concept.

#### Taxonomy versions

**TAX-02 — Publication.** Any contributor can define and publish a taxonomy independently. The data standard requires no approval from SoundHub or an external authority.

**TAX-03 — Identity and provenance.** Each taxonomy has its own identity. Each published version has its own provenance that identifies who prepared it.

**TAX-04 — Changes after publication.** A published taxonomy version is immutable. Any change to its content, including its labels and external identifiers, requires a new version.

**TAX-05 — Independent interpretation.** Recipients must be able to identify each referenced concept and recover the information supplied about its meaning. They must be able to do both without the original application or an external taxonomy service.

#### Concepts and labels

A **concept** is a category that a taxonomy defines. A **label** is a name or expression that refers to a concept.

**CONCEPT-01 — Minimum description.** Each concept needs at least one label. A single label is sufficient to define a concept. A written description is optional.

**CONCEPT-02 — Label choices.**

- A concept can have several labels.
- Both type and language are optional for each label.
- Applications decide which label to display.

**CONCEPT-03 — Shared labels.** Different concepts can share a label within the same taxonomy version. A label alone does not establish concept identity.

**CONCEPT-04 — External identifiers.** A concept can name related entries in external sources, such as GBIF or eBird.

- The identifier belongs to the concept, not to a label.
- It helps a reader find or compare concepts. It does not establish that the concept and the entry include exactly the same instances.
- Different concepts can have the same external identifier. For example, one model has separate classes for two Spotted Owl calls, and both name the same GBIF entry.

#### Concept identity across versions

**CONCEPT-05 — Changes in meaning.**

- A concept keeps its identity across versions of a taxonomy if its meaning stays the same.
- Contributors can add or change labels and external identifiers without changing its identity.
- If the meaning changes, the revised category is a different concept.

### Records

#### Taxonomy version record

The [taxonomy version schema](../schemas/taxonomy_version.schema.json) checks this record. It cannot check that each concept appears once.

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The UUID of the taxonomy. It is the same in every version. |
| `version` | Text | Yes | The version. No two versions of a taxonomy share it. |
| `name` | Text | No | A label for the taxonomy. |
| `prepared_by` | Text | No | Who prepared this version, if known. |
| `concepts` | List | Yes | At least one concept. |

| Property of a concept | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The UUID of the concept. It appears once in a version. See [CONCEPT-05](#concept-identity-across-versions) for later versions. |
| `labels` | List | Yes | At least one label. Each has a `text`, and can have a `type` and a `language`. |
| `external_identifiers` | List | No | Entries in external sources. Each has a `source`, a `kind` and an `identifier`, and can have a `kind_definition` and a `version`. Write each as text. Write the `identifier` as the source gives it. |

For each external identifier:

- `kind` says what the identifier is, such as `taxon key`. It is required.
- `kind_definition` is the web address of the source's own definition, if it has one.
- Give the `version` when the source has more than one list or version. Leave it out if it is unknown.
- Write the source name as the source does. Use `GBIF` and `eBird`.

| Property | Spotted Owl in GBIF | Spotted Owl in eBird |
| --- | --- | --- |
| `source` | `GBIF` | `eBird` |
| `kind` | `taxon key` | `species code` |
| `kind_definition` | `http://rs.gbif.org/terms/1.0/taxonKey` | |
| `version` | `Backbone Taxonomy, d7dddbf4-2cf0-4f39-9b2a-bb099caae36c` | `2024` |
| `identifier` | `2497487` | `spoowl` |

These records do not express hierarchies, ranks, adopted concepts, preferred labels or mappings. A [draft](drafts/hierarchies-and-mappings.md) describes them.

#### Concept reference

A record refers to a concept with all three of these properties. A label is never a reference.

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `taxonomy_id` | Identifier | Yes | The taxonomy. |
| `taxonomy_version` | Text | Yes | The version that gives the concept its meaning. |
| `concept_id` | Identifier | Yes | The concept in that version. |

### Rules across concepts

#### Model output classes

**CLASS-01 — Model predictions.**

- A model's class list specifies what the model can predict.
- Each output class used for classification refers to a concept.
- All these concepts belong to one taxonomy version. If a model uses classes from several sources, publish a taxonomy version that contains them all.

## Related material

- [Example records](../README.md#example), and the [longer history](../tests/owl-history/) that the tests use
- [Draft: hierarchies and mappings](drafts/hierarchies-and-mappings.md)
- [Open questions across domains](../../QUESTIONS.md#questions-across-domains)
- [Annotations](annotations.md) · [Models and detections](models.md) · [Recordings and audio](recordings.md)
