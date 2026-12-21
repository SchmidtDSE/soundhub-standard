# Taxonomies

[SoundHub data standard](../../README.md) · Draft for partner review

The data standard defines how to identify concepts, interpret classifications and relate taxonomy versions. Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The overview, examples, review guidance and open questions set no requirements.

**For reviewers** — Check what a model score means after the taxonomy changes. Cite the rule identifier or definition when you report a disagreement.

[Conceptual model](#conceptual-model) · [Concept specifications](#concept-specifications) · [Rules across concepts](#rules-across-concepts) · [Related material](#related-material)

## Conceptual model

The diagram and table summarise the definitions and rules below. Dashed arrows show optional links.

```mermaid
flowchart TD
    T[Taxonomy version] -->|defines or adopts| C[Concept]
    C -->|has at least one| L[Label]
    C -.->|has at most one| P[Parent concept]
    A[Classification] -->|refers to| C
    A -->|uses| T
    M[Mapping] -->|relates exactly two versions| T
```

| Review question | Where to find the rule |
| --- | --- |
| Which version gives a classification its meaning? | [Taxonomy](#taxonomy) |
| Can two concepts share a label? | [Concepts and labels](#concepts-and-labels) |
| When does a concept change identity? | [Concept identity across versions](#concept-identity-across-versions) |
| When do partners need a mapping? | [When a mapping is needed](#when-a-mapping-is-needed) |

## Decision notes

### Concept specifications

#### Taxonomy

A **taxonomy** is a versioned collection of concepts that people and models use to classify things. Each version defines what its concepts mean.

**TAX-01 — Interpretation.** To interpret a classification, use the taxonomy version that the reviewer or model used for each concept.

**TAX-02 — Adopted concepts.** A taxonomy can combine concepts that the contributor defines with concepts adopted from another taxonomy. An adopted concept keeps its meaning from the source taxonomy version. The contributor does not need to define the concept again or reproduce the source hierarchy.

#### Concepts and labels

A **concept** is a category that a taxonomy defines or adopts. A **label** is a name or expression that refers to a concept.

**LAB-01 — Minimum description.** Each concept needs at least one label. A single label is sufficient to define a concept. A written description is optional.

**LAB-02 — External identifiers.** An external identifier identifies an entry in an external source. When a contributor adopts a concept from another taxonomy, the reference to the source entry belongs to the concept. It stays the same when the contributor changes a label.

**LAB-03 — Label choices.**

- A concept can have several labels.
- Both type and language are optional for each label.
- Contributors can also designate a preferred label.
- Applications decide which label to display.

**LAB-04 — Shared labels.** Different concepts can share a label within the same taxonomy version. A label alone does not establish concept identity.

#### Taxonomy versions

**TAX-03 — Publication.** Any contributor can define and publish a taxonomy independently. The data standard requires no approval from SoundHub or an external authority.

**TAX-04 — Identity and provenance.** Each taxonomy has its own identity. Each published version has its own provenance that identifies who prepared it.

**TAX-05 — Changes after publication.** A published taxonomy version is immutable. Any change to its content, including its labels or hierarchy, requires a new version.

#### Concept identity across versions

**TAX-06 — Changes in meaning.**

- A concept keeps its identity across versions of a taxonomy if its meaning stays the same.
- Contributors can add or change labels or move the concept within a hierarchy without changing its identity.
- If the meaning changes, the revised category is a different concept.

#### Hierarchies

**HIER-01 — Structure.**

- Hierarchies are optional.
- Within a taxonomy version, each concept has at most one parent.
- A concept cannot be its own ancestor.
- A taxonomy can contain several hierarchies without a common root.

A **parent concept** is a broader category that includes every instance of its child concept.

**HIER-02 — Classification.** Contributors can classify an observation using any concept in a hierarchy, including a parent concept.

**HIER-03 — Limits of interpretation.** A broader classification alone does not establish whether the reviewer attempted a more specific identification.

##### Biological rank

**HIER-04 — Rank.** Contributors can specify a concept's biological rank. Rank is optional and independent of the concept's position in a hierarchy.

#### Mappings

A **mapping** is a versioned collection of one or more scientific assertions about exactly two taxonomy versions. These can be two versions of the same taxonomy or one version each of two different taxonomies.

##### Relationships

**MAP-01 — Assertions.** Each assertion relates concepts in one version to concepts in the other. Contributors can explain why they chose a relationship. Explanations are optional.

| Relationship | Meaning |
| --- | --- |
| A is equivalent to B | A and B include exactly the same instances. |
| A is broader than B | A includes every instance of B and some others. |
| A is narrower than B | B includes every instance of A and some others. |
| A overlaps B | A and B share some instances. Each also includes instances that the other excludes. |
| A splits into B and C | A later taxonomy version divides one concept into two or more concepts. |
| B and C merge into A | A later taxonomy version combines two or more concepts into one concept. |

**MAP-02 — Coverage of splits and merges.** Splits and merges require complete coverage. In both cases, the concepts on each side of the assertion must cover exactly the same instances.

**MAP-03 — Earlier observations.** A split alone cannot identify which new concept applies to an earlier observation.

**MAP-04 — Omitted relationships.** If a mapping omits a relationship, the omission alone gives no information about how the concepts relate.

##### When a mapping is needed

**MAP-05 — Equivalence.** Contributors must use a mapping to assert that independently defined concepts are equivalent. Projects that adopt the same concept from the same source taxonomy version need no mapping to establish that they share its meaning.

##### Independent publication

**MAP-06 — Independent mappings.**

- Contributors can publish independent mappings between the same two taxonomy versions, even when the mappings disagree.
- Each mapping has its own identity, versions and provenance.
- Publishing or revising a mapping leaves the taxonomies and existing classifications unchanged.

**MAP-07 — Use in analysis.** An analysis that uses a mapping identifies the mapping and version used.

##### Mapping versions

**MAP-08 — Changes to a mapping.**

- A published mapping version is immutable.
- Adding, removing or correcting an assertion requires a new version of the same mapping.
- All versions of a mapping refer to the same two taxonomy versions.
- Changing either taxonomy version requires a new mapping.

**MAP-09 — Earlier analyses.** Earlier analyses retain their references to the mapping versions they used.

### Rules across concepts

#### Classifications and attributes

An **attribute** describes a property of an observation or of a scientific assertion about it. The same taxonomy concept can serve as a primary classification or as an attribute value. Its role depends on the question the researcher asks.

**CLASS-01 — Concept references.** An annotation and its attributes can refer directly to concepts from several taxonomies. Each reference identifies the concept and the taxonomy version that defines its meaning.

#### Uncertainty in identification

**CLASS-02 — Uncertainty and groups.** A reviewer's uncertainty about which concept applies to an observation belongs to the annotation. A taxonomy can define a group of organisms or sounds as a single concept.

**CLASS-03 — Alternatives.** Alternative identifications do not require a new concept for the group.

#### Model output classes

**CLASS-04 — Model predictions.**

- A model's class list specifies what the model can predict.
- Each output class used for classification refers to a concept in a specified taxonomy version.
- The class list can reference several taxonomies directly.

#### Portability

**TAX-07 — Independent interpretation.** Recipients must be able to identify each referenced concept and recover the information supplied about its meaning. They must be able to do both without the original application or an external taxonomy service.

**TAX-08 — Exchange scope.** The exchange and compatibility domain covers which parts of a taxonomy to include in an exchange.

## Related material

- [Open questions across domains](../../QUESTIONS.md#questions-across-domains)
- [Annotations](annotations.md) · [Recordings and audio](recordings.md)
