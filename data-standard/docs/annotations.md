# Annotations

[SoundHub data standard](../../README.md) · Draft for partner review

The data standard defines scientific assertions about audio, the reviews that produce them and how to interpret changes to those assertions. Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The overview, examples, review guidance and open questions set no requirements.

**For reviewers** — Check what a report establishes about the search and its findings. Cite the rule identifier or definition when you report a disagreement.

[Conceptual model](#conceptual-model) · [Concept specifications](#concept-specifications) · [Rules across concepts](#rules-across-concepts) · [Related material](#related-material)

## Conceptual model

The diagram and table summarise the definitions and rules below. Dashed arrows show optional links.

```mermaid
flowchart TD
    P[Review protocol] -->|describes| Q[Scientific question]
    R[Review] -.->|may use| P
    R -->|examines audio to answer| Q
    R -.->|may produce| A[Annotation]
    R -.->|when known| C[Audio coverage]
    C -->|describes audio inspected in| T[Recording]
    A -.->|may describe| O[Observation]
    A -.->|may refer to| S[Segment]
    S -->|selects an interval in| T
    A -.->|may refer directly to| T
```

| Review question | Where to find the rule |
| --- | --- |
| What does a selection mean? | [Meaning of segment boundaries](#meaning-of-segment-boundaries) |
| What did the reviewer inspect? | [Audio coverage](#audio-coverage) |
| When can a recipient infer a non-detection? | [Exhaustive reporting](#exhaustive-reporting) |
| How does a correction refer to earlier assertions? | [Corrections and retraction](#corrections-and-retraction) |

## Decision notes

### Concept specifications

#### Annotations and observations

An **annotation** is a recorded scientific assertion about audio or its interpretation.

An **observation** is a sound or group of sounds that a reviewer distinguishes in the audio. A **judgement** is a conclusion about the audio or an observation. An annotation can describe an observation without giving it a separate identity.

**OBS-01 — Sources and identity.** A human judgement, a model detection rule or a consensus process can produce an annotation. Each annotation has its own [identity and provenance](recordings.md#annotations-and-detections).

**OBS-02 — Model scores.** A model score is a prediction. A detection rule can use the score to produce an annotation.

**OBS-03 — Overlapping sounds.** Annotations can describe sounds that overlap in time and frequency. Within one review, several annotations can refer to the same segment and taxonomy concept. Each keeps its own identity.

**OBS-04 — Matching observations.** Matching boundaries and species identifications alone do not establish that two annotations describe the same observation.

##### Meaning of segment boundaries

**BND-01 — Interpretation.** An annotation can identify a sound somewhere within a [segment](recordings.md#segments) or use the segment boundaries to estimate the extent of the sound in time or frequency. Preserve this distinction when known. The boundaries alone do not tell a reader how to interpret them.

**BND-02 — Search limits.** Use [audio coverage](#audio-coverage) to describe the limits of a search. The frequency range searched does not establish the frequency range of a sound.

**BND-03 — Historical selections.** If a historical survey supplies a time and frequency selection without explaining its boundaries, preserve the selection and leave its meaning unknown.

#### Reviews

A **review** is an examination of audio to answer a scientific question. It describes what the reviewer assessed and which audio they inspected, when known.

**REV-01 — Links to annotations.**

- A review can produce zero, one or several annotations.
- An annotation can stand alone.
- Preserve the link between a review and its annotations when known.

**REV-02 — Evidence of inspection.** A record that someone inspected audio is not by itself an annotation. A contributor can share an annotation even if the original review instructions are unknown.

##### Scientific questions

The **subject** of a scientific question describes which sounds, organisms or properties the reviewer should assess. The **objective** describes what the reviewer should determine about them.

**REV-03 — Incidental observations.** An incidental observation does not establish that the reviewer searched for other sounds of that kind.

##### Review protocols

**PROT-01 — Instructions and practice.** A review protocol describes a scientific question and the instructions for answering it. Preserve the link to the protocol when known. The protocol describes what reviewers should do. The review describes what they actually did.

**PROT-02 — Reuse.** Teams can use the same protocol in different applications.

**PROT-03 — Identity and revisions.**

- Each review protocol has its own identity.
- A published version is immutable.
- Any change to its content requires a new version.
- The contributor decides whether to revise an existing protocol or create a separate protocol.

**PROT-04 — Version used.** A review that refers to a protocol identifies the version used.

##### Audio coverage

**Audio coverage** describes the recording or [segments](recordings.md#segments) that the reviewer actually inspected. It can include several separate intervals and needs no separate identity.

**REV-04 — Scope of a review.** A review covers the same subject and objective throughout the audio inspected.

**REV-05 — Unknown coverage.** An annotation alone does not establish how much audio the reviewer inspected. If coverage is unknown, leave it unknown.

**REV-06 — Completion.** Applications manage task completion. The standard has no separate completion status.

#### Attributes

**ATTR-01 — Meaning and comparison.**

- A name and a value are sufficient to preserve an [attribute](taxonomies.md#classifications-and-attributes).
- Include any available explanation of its meaning, such as units, a scale or a reference to a taxonomy concept and its version.
- Matching names alone do not establish that two studies measured the same property in the same way.

**ATTR-02 — Reported confidence.** **Confidence** is an optional attribute. The standard prescribes no scale or threshold. Preserve the reported value even if the scale is unknown.

**ATTR-03 — Interpretation of confidence.** A reviewer can report high confidence that a call is audible and low confidence in the species identification. A model score for that species does not describe the reviewer's confidence.

**ATTR-04 — What a count measures.** **Counts** can describe calls, individuals or other quantities. Specify what the count measures.

**ATTR-05 — Counting annotations.** The number of annotations alone cannot establish the number of calls or individuals. One annotation can describe several calls, and several annotations can describe the same call.

### Rules across concepts

#### Detection and uncertainty

**DET-01 — Judgements.** When a reviewer checks whether a target sound is audible, each of these judgements can form an annotation.

| Judgement | Meaning |
| --- | --- |
| Detected | The reviewer identified the target sound. |
| Not detected | The reviewer checked for the target sound and did not detect it. |
| Uncertain | The reviewer could not determine whether the target sound was audible. |

**DET-02 — Interpreting uncertainty.** A reviewer might report *uncertain* because they heard a faint call or because wind masked the audio. They can explain why. The judgement alone does not tell us whether they heard a possible call. Missing findings alone establish neither uncertainty nor non-detection.

**DET-03 — Limits of non-detection.** A non-detection does not establish that the target sound did not occur or that the species was absent from the site.

##### Exhaustive reporting

**DET-04 — Inferring a non-detection.** A recipient can infer a non-detection for an omitted target only if the reviewer assessed that target individually and the contributor explicitly confirms exhaustive reporting. This means the shared results include all detections and uncertain identifications for that target in the audio assessed.

**DET-05 — Reporting instructions.** Instructions to report every detection do not establish that the shared results include them all.

##### Alternative identifications

**DET-06 — Alternatives for one observation.** [Alternative identifications](taxonomies.md#uncertainty-in-identification) of one observation belong to a single annotation. None of the alternatives counts as an omitted target when a recipient infers non-detections.

**DET-07 — Independent judgements.** Two independent annotations of *uncertain* for two different species do not establish that the reviewer heard either species.

**DET-08 — Multiple species.** A reviewer who hears two species can report both identifications without specifying how many calls they heard.

##### Taxonomy hierarchies

**DET-09 — Broader classifications.** Preserve the original assertion. A recipient can use the [taxonomy hierarchy](taxonomies.md#hierarchies) to infer a broader classification without a separate annotation.

**DET-10 — Shared category.** If all alternative identifications belong to the same broader category, the observation also belongs to that category.

**DET-11 — Limits of a broader identification.** A broader identification alone does not establish which species the reviewer assessed or whether they were uncertain about a particular species.

#### Provenance and interpretation

**PROV-01 — Incomplete provenance.** An annotation's provenance can be incomplete. Preserve what is known about its source and how it was produced. Leave missing details unknown.

##### Assistance and independent reviews

**PROV-02 — Assistance.** Use provenance to describe assistance. When known, preserve who or what produced the assertion, which results the reviewer could see when making their judgement and which assertion they explicitly assessed. This applies to results from models and other reviewers.

**PROV-03 — Selection method.** The selection method alone does not establish which results a reviewer could see.

**PROV-04 — Separate findings.** Preserve each reviewer's annotations separately, even when they conflict. Different reviewers may have seen each other's findings or the same model suggestion. Their identities alone do not establish that they reached their conclusions independently.

**PROV-05 — Apparent disagreement.** Different identifications in the same segment alone do not establish disagreement. Reviewers may have heard different calls.

##### Verification

**VERIFY-01 — Assessment of an existing annotation.** When a reviewer assesses an existing annotation, they record their judgement in a separate annotation that refers to the original. The original stays unchanged. The same rule applies whether a person or a model produced the original.

**VERIFY-02 — Reviewer judgement.** The reviewer can agree, disagree or report uncertainty without supplying a replacement identification or new boundaries. Disagreement alone does not establish a non-detection.

##### Consensus and adjudication

**VERIFY-03 — Consensus results.** A consensus or adjudication result is a new annotation. The original annotations stay unchanged. When known, its provenance identifies the annotations considered, the method used and the people or software responsible for the result.

##### Fitness for reuse

**PROV-06 — Evidence for reuse.** Researchers decide whether an annotation suits a particular use. Preserve the evidence for that decision, including how the audio was selected when known. The data selection domain covers sampling methods and selection criteria.

#### Corrections and retraction

**COR-01 — Superseding an annotation.**

- An annotation is immutable.
- A correction creates a new annotation with its own identity and provenance.
- It explicitly identifies which earlier annotation or annotations it supersedes.
- Earlier analyses retain their references to the original annotations.

**COR-02 — Disagreement.** Disagreement between reviewers alone does not supersede either annotation.

**COR-03 — Coverage and non-detections.** A correction preserves the review's coverage and any confirmation of exhaustive reporting unless the contributor explicitly revises or withdraws them. Recipients infer non-detections from the corrected results.

**COR-04 — Multiple annotations.** If a reviewer distinguishes two calls where they previously reported one, two new annotations can together supersede the original. One new annotation can also supersede several earlier annotations.

##### Retraction

**RET-01 — Effect of retraction.**

- A retraction records that a contributor no longer stands by an assertion.
- This provenance event identifies the annotation and, when known, who retracted it, when and why.
- The original annotation stays unchanged.
- A retraction supplies no replacement judgement.

**RET-02 — Non-detection.** Even if the original report was exhaustive, a recipient cannot infer a non-detection from the retraction.

**RET-03 — Permission.** Retraction and withdrawal of permission to use or share data are independent. The governance standard covers permission.

## Related material

- [Open questions across domains](../../QUESTIONS.md#questions-across-domains)
- [Recordings and audio](recordings.md) · [Taxonomies](taxonomies.md) · [Governance](../../governance-standard/docs/governance.md)
