# Richer annotations

[Map of the records](README.md) · **Draft for discussion. This page sets no requirements.**

What an [annotation or assessment](../annotations.md) cannot say yet, such as a count, an uncertain species, or that a reviewer checked for a sound and did not detect it. No record can express these rules yet, and no fields are proposed. A rule moves into the specification when a real record would otherwise be lost or misread.

## Observations

An **observation** is a sound or group of sounds that a reviewer distinguishes in the audio. An annotation can describe an observation without giving it a separate identity.

## Meaning of segment boundaries

**Interpretation.** An annotation can identify a sound somewhere within a [segment](../recordings.md#segments), or use the boundaries to estimate the extent of the sound. Preserve this distinction when known. If it is unknown, leave it unknown.

## Attributes

An **attribute** describes a property of an observation or of an annotation about it. The same taxonomy concept can serve as a primary classification or as an attribute value. Its role depends on the question the researcher asks.

**Concept references.** An annotation and its attributes can refer directly to concepts from several taxonomies. Each reference identifies the concept and the taxonomy version that defines its meaning.

**Meaning.** A name and a value are sufficient to preserve an attribute. Include any available explanation, such as units, a scale or a taxonomy concept. Matching names do not establish that two studies measured the same thing. The standard has no scale for a reviewer's **confidence**, and a model score does not describe it.

**Counts.** Specify what a count measures, such as calls or individuals. The number of annotations establishes neither.

## Detection and uncertainty

**Conclusions about a target sound.** When a reviewer checks whether a target sound is audible, they can reach one of these conclusions.

| Conclusion | Meaning |
| --- | --- |
| Detected | The reviewer identified the target sound. |
| Not detected | The reviewer checked for the target sound and did not detect it. |
| Uncertain | The reviewer could not determine whether the target sound was audible. This does not say whether they heard a possible call. |

### Exhaustive reporting

**Inferring a non-detection.** A recipient can infer a non-detection for an omitted target only if both conditions hold:

- The reviewer assessed that target individually. An incidental observation or an instruction to report everything does not establish this.
- The contributor confirms that the shared results include every detection and uncertain identification of that target in the audio assessed.

A correction preserves this confirmation unless the contributor changes it. A retraction gives no basis for inferring a non-detection.

### Alternative identifications

**Uncertainty and groups.** A reviewer's uncertainty about which concept applies to an observation belongs to the annotation. A taxonomy can define a group of organisms or sounds as a single concept.

**Alternatives.** Alternative identifications do not require a new concept for the group.

**Alternatives for one observation.** Alternative identifications of one observation, such as Spotted Owl or Barred Owl, belong to a single annotation. None of them counts as an omitted target.

### Taxonomy hierarchies

**Broader classifications.** Preserve the original annotation. A recipient can use the [taxonomy hierarchy](hierarchies-and-mappings.md#hierarchies) to infer a broader classification, including one that all the alternatives share.

## Assistance and independent reviews

**Assistance.** When known, preserve which results from models or other reviewers the reviewer could see when they made an annotation or assessment. How the audio was selected does not establish this. Different reviewers did not necessarily reach their conclusions independently.

## Consensus and adjudication

**Consensus results.** A consensus or adjudication result is a new annotation. The original annotations stay unchanged. When known, its provenance identifies the annotations considered, the method used and the people or software responsible for the result.
