# Hierarchies and mappings

[Map of the records](README.md) · **Draft for discussion. This page sets no requirements.**

How a [taxonomy](../taxonomies.md) could describe broader groups and relate its concepts to those of another taxonomy. No record can express these rules yet, and no fields are proposed. A rule moves into the specification when a real record would otherwise be lost or misread.

## Adopted concepts and preferred labels

**Adopted concepts.** A taxonomy can combine concepts that the contributor defines with concepts adopted from another taxonomy. An adopted concept keeps its meaning from the source taxonomy version. The contributor does not need to define the concept again or reproduce the source hierarchy.

**Preferred label.** Contributors can designate a preferred label.

## Hierarchies

**Structure.**

- Hierarchies are optional.
- Within a taxonomy version, each concept has at most one parent.
- A concept cannot be its own ancestor.
- A taxonomy can contain several hierarchies without a common root.

A **parent concept** is a broader category that includes every instance of its child concept.

**Classification.** Contributors can classify an observation using any concept in a hierarchy, including a parent concept.

**Limits of interpretation.** A broader classification alone does not establish whether the reviewer attempted a more specific identification.

### Biological rank

**Rank.** Contributors can specify a concept's biological rank. Rank is optional and independent of the concept's position in a hierarchy.

## Mappings

A **mapping** is a versioned collection of one or more scientific assertions about exactly two taxonomy versions. These can be two versions of the same taxonomy or one version each of two different taxonomies.

### Relationships

**Assertions.** Each assertion relates concepts in one version to concepts in the other. Contributors can explain why they chose a relationship. Explanations are optional.

| Relationship | Meaning |
| --- | --- |
| A is equivalent to B | A and B include exactly the same instances. |
| A is broader than B | A includes every instance of B and some others. |
| A is narrower than B | B includes every instance of A and some others. |
| A overlaps B | A and B share some instances. Each also includes instances that the other excludes. |
| A splits into B and C | A later taxonomy version divides one concept into two or more concepts. |
| B and C merge into A | A later taxonomy version combines two or more concepts into one concept. |

**Coverage of splits and merges.** Splits and merges require complete coverage. In both cases, the concepts on each side of the assertion must cover exactly the same instances.

**Earlier observations.** A split alone cannot identify which new concept applies to an earlier observation.

**Omitted relationships.** If a mapping omits a relationship, the omission alone gives no information about how the concepts relate.

### When a mapping is needed

**Equivalence.** Contributors must use a mapping to assert that independently defined concepts are equivalent. Projects that adopt the same concept from the same source taxonomy version need no mapping to establish that they share its meaning.

### Independent publication

**Independent mappings.**

- Contributors can publish independent mappings between the same two taxonomy versions, even when the mappings disagree.
- Each mapping has its own identity, versions and provenance.
- Publishing or revising a mapping leaves the taxonomies and existing classifications unchanged.

**Use in analysis.** An analysis that uses a mapping identifies the mapping and version used.

### Mapping versions

**Changes to a mapping.**

- A published mapping version is immutable.
- Adding, removing or correcting an assertion requires a new version of the same mapping.
- All versions of a mapping refer to the same two taxonomy versions.
- Changing either taxonomy version requires a new mapping.

**Earlier analyses.** Earlier analyses retain their references to the mapping versions they used.

## Exchange scope

**Exchange scope.** The exchange and compatibility domain covers which parts of a taxonomy to include in an exchange.
