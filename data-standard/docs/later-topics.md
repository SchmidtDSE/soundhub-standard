# Later topics

[SoundHub data standard](../../README.md) · Draft, not part of the specification

This page keeps draft rules that no record can express yet. They set no requirements. A topic moves into the specification when a real record would otherwise be lost or misread. `LATER` numbers only follow the order of this page. A rule gets its final identifier when it moves into the specification.

[Annotations and reviews](#annotations-and-reviews) · [Taxonomies](#taxonomies)

## Annotations and reviews

### Observations

An **observation** is a sound or group of sounds that a reviewer distinguishes in the audio. An annotation can describe an observation without giving it a separate identity.

### Meaning of segment boundaries

**LATER-01 — Interpretation.** An annotation can identify a sound somewhere within a [segment](recordings.md#segments), or use the boundaries to estimate the extent of the sound. Preserve this distinction when known. If it is unknown, leave it unknown.

### Attributes

**LATER-02 — Meaning.** A name and a value are sufficient to preserve an [attribute](#classifications-and-attributes). Include any available explanation, such as units, a scale or a taxonomy concept. Matching names do not establish that two studies measured the same thing. The standard has no scale for a reviewer's **confidence**, and a model score does not describe it.

**LATER-03 — Counts.** Specify what a count measures, such as calls or individuals. The number of annotations establishes neither.

### Detection and uncertainty

**LATER-04 — Conclusions about a target sound.** When a reviewer checks whether a target sound is audible, they can reach one of these conclusions.

| Conclusion | Meaning |
| --- | --- |
| Detected | The reviewer identified the target sound. |
| Not detected | The reviewer checked for the target sound and did not detect it. |
| Uncertain | The reviewer could not determine whether the target sound was audible. This does not say whether they heard a possible call. |

#### Exhaustive reporting

**LATER-05 — Inferring a non-detection.** A recipient can infer a non-detection for an omitted target only if both conditions hold:

- The reviewer assessed that target individually. An incidental observation or an instruction to report everything does not establish this.
- The contributor confirms that the shared results include every detection and uncertain identification of that target in the audio assessed.

A correction preserves this confirmation unless the contributor changes it. A retraction gives no basis for inferring a non-detection.

#### Alternative identifications

**LATER-06 — Alternatives for one observation.** [Alternative identifications](#uncertainty-in-identification) of one observation, such as Spotted Owl or Barred Owl, belong to a single annotation. None of them counts as an omitted target.

#### Taxonomy hierarchies

**LATER-07 — Broader classifications.** Preserve the original annotation. A recipient can use the [taxonomy hierarchy](#hierarchies) to infer a broader classification, including one that all the alternatives share.

### Assistance and independent reviews

**LATER-08 — Assistance.** When known, preserve which results from models or other reviewers the reviewer could see when they made an annotation or assessment. How the audio was selected does not establish this. Different reviewers did not necessarily reach their conclusions independently.

### Consensus and adjudication

**LATER-09 — Consensus results.** A consensus or adjudication result is a new annotation. The original annotations stay unchanged. When known, its provenance identifies the annotations considered, the method used and the people or software responsible for the result.

## Taxonomies

### Adopted concepts and external identifiers

**LATER-10 — Adopted concepts.** A taxonomy can combine concepts that the contributor defines with concepts adopted from another taxonomy. An adopted concept keeps its meaning from the source taxonomy version. The contributor does not need to define the concept again or reproduce the source hierarchy.

**LATER-11 — External identifiers.** An external identifier identifies an entry in an external source. When a contributor adopts a concept from another taxonomy, the reference to the source entry belongs to the concept. It stays the same when the contributor changes a label.

**LATER-12 — Preferred label.** Contributors can designate a preferred label.

### Hierarchies

**LATER-13 — Structure.**

- Hierarchies are optional.
- Within a taxonomy version, each concept has at most one parent.
- A concept cannot be its own ancestor.
- A taxonomy can contain several hierarchies without a common root.

A **parent concept** is a broader category that includes every instance of its child concept.

**LATER-14 — Classification.** Contributors can classify an observation using any concept in a hierarchy, including a parent concept.

**LATER-15 — Limits of interpretation.** A broader classification alone does not establish whether the reviewer attempted a more specific identification.

#### Biological rank

**LATER-16 — Rank.** Contributors can specify a concept's biological rank. Rank is optional and independent of the concept's position in a hierarchy.

### Mappings

A **mapping** is a versioned collection of one or more scientific assertions about exactly two taxonomy versions. These can be two versions of the same taxonomy or one version each of two different taxonomies.

#### Relationships

**LATER-17 — Assertions.** Each assertion relates concepts in one version to concepts in the other. Contributors can explain why they chose a relationship. Explanations are optional.

| Relationship | Meaning |
| --- | --- |
| A is equivalent to B | A and B include exactly the same instances. |
| A is broader than B | A includes every instance of B and some others. |
| A is narrower than B | B includes every instance of A and some others. |
| A overlaps B | A and B share some instances. Each also includes instances that the other excludes. |
| A splits into B and C | A later taxonomy version divides one concept into two or more concepts. |
| B and C merge into A | A later taxonomy version combines two or more concepts into one concept. |

**LATER-18 — Coverage of splits and merges.** Splits and merges require complete coverage. In both cases, the concepts on each side of the assertion must cover exactly the same instances.

**LATER-19 — Earlier observations.** A split alone cannot identify which new concept applies to an earlier observation.

**LATER-20 — Omitted relationships.** If a mapping omits a relationship, the omission alone gives no information about how the concepts relate.

#### When a mapping is needed

**LATER-21 — Equivalence.** Contributors must use a mapping to assert that independently defined concepts are equivalent. Projects that adopt the same concept from the same source taxonomy version need no mapping to establish that they share its meaning.

#### Independent publication

**LATER-22 — Independent mappings.**

- Contributors can publish independent mappings between the same two taxonomy versions, even when the mappings disagree.
- Each mapping has its own identity, versions and provenance.
- Publishing or revising a mapping leaves the taxonomies and existing classifications unchanged.

**LATER-23 — Use in analysis.** An analysis that uses a mapping identifies the mapping and version used.

#### Mapping versions

**LATER-24 — Changes to a mapping.**

- A published mapping version is immutable.
- Adding, removing or correcting an assertion requires a new version of the same mapping.
- All versions of a mapping refer to the same two taxonomy versions.
- Changing either taxonomy version requires a new mapping.

**LATER-25 — Earlier analyses.** Earlier analyses retain their references to the mapping versions they used.

### Classifications and attributes

An **attribute** describes a property of an observation or of an annotation about it. The same taxonomy concept can serve as a primary classification or as an attribute value. Its role depends on the question the researcher asks.

**LATER-26 — Concept references.** An annotation and its attributes can refer directly to concepts from several taxonomies. Each reference identifies the concept and the taxonomy version that defines its meaning.

### Uncertainty in identification

**LATER-27 — Uncertainty and groups.** A reviewer's uncertainty about which concept applies to an observation belongs to the annotation. A taxonomy can define a group of organisms or sounds as a single concept.

**LATER-28 — Alternatives.** Alternative identifications do not require a new concept for the group.

### Exchange scope

**LATER-29 — Exchange scope.** The exchange and compatibility domain covers which parts of a taxonomy to include in an exchange.
