# Annotations

[SoundHub data standard](../../README.md) · Draft for partner review

The data standard defines annotations of audio, assessments of those annotations, how reviewers produce both and how to interpret later changes. Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The overview, examples, review guidance and open questions set no requirements.

**For reviewers** — Check what a report establishes about the search and its findings. Cite the rule identifier or definition when you report a disagreement.

[Conceptual model](#conceptual-model) · [Concept specifications](#concept-specifications) · [Rules across concepts](#rules-across-concepts) · [Related material](#related-material)

## Conceptual model

The diagram and table summarise the definitions and rules below. Dashed arrows show optional links.

```mermaid
flowchart TD
    P[Review protocol] -->|describes| Q[Scientific question]
    R[Reviewer] -.->|may make| A[Annotation]
    R -->|makes| X[Assessment]
    A -.->|may name| P
    X -.->|may name| P
    A -.->|when known| C[Audio examined]
    X -.->|when known| C
    C -->|is part of| U[Audio resource]
    U -->|represents| T[Recording]
    M[Model run] -.->|may produce| A
    A -->|identifies| K[Concept]
    K -->|belongs to| V[Taxonomy version]
    A -->|refers to| T
    A -.->|may refer to| S[Segment]
    A -.->|may be offered in place of| A
    S -->|selects an interval in| T
    X -->|judges| A
    W[Retraction] -->|withdraws| A
    W -->|or withdraws| X
```

| Review question | Where to find the rule |
| --- | --- |
| What did the reviewer inspect? | [Audio coverage](#audio-coverage) |
| What does a missing finding show? | [Limits of non-detection](#limits-of-non-detection) |
| What did the reviewer offer in place of an annotation? | [Verification](#verification) |
| How does a correction refer to earlier records? | [Corrections and retraction](#corrections-and-retraction) |

## Decision notes

### Concept specifications

#### Annotations

An **annotation** is a recorded claim about what is in the audio. It says which concept was identified, and where. A [detection](models.md#detection) is an annotation produced by a model run.

An **assessment** is a reviewer's recorded opinion of an existing annotation. Its **judgement** is `agree`, `disagree` or `uncertain`. An assessment is not an annotation.

**OBS-01 — Sources and identity.** A person or a model run can produce an annotation. Each annotation has its own [identity and provenance](recordings.md#annotations). A model score alone is a prediction, not an annotation.

**OBS-02 — Same place, different sounds.** Annotations can overlap in time and frequency. Matching boundaries or species do not establish that two annotations describe the same sound. Different species do not establish that two reviewers disagree.

**OBS-03 — One source.** An annotation comes from a run or from a reviewer, never both. If it names a run, it has none of the properties that describe [the reviewer's work](#the-reviewers-work). If it has neither, its source is unknown. Only a detection can have a score.

#### Reviewers

A **reviewer** is a person who makes an annotation or an assessment.

**REV-01 — The reviewer's work.** An annotation from a person, and every assessment, can say who made it, for which group, when, with which protocol and after examining which audio. Each one says so itself, because these can differ between two results of the same task.

##### Review protocols

A **review protocol**, such as a [form](forms.md) or workflow, describes a scientific question and the instructions for answering it. The **subject** of the question describes which sounds, organisms or properties the reviewer should assess. The **objective** describes what the reviewer should determine about them.

**PROT-01 — Instructions and practice.** The protocol describes what reviewers should do. An annotation or assessment describes what the reviewer actually did.

**PROT-02 — Identity and versions.** Each protocol has its own identity. A published version is immutable, and any change to its content requires a new version. An annotation or assessment that refers to a protocol identifies the version used.

##### Audio coverage

**Audio coverage** describes the recording or [segments](recordings.md#segments) that the reviewer actually inspected. It can include several intervals and needs no separate identity. Intervals can overlap.

An interval can say how the reviewer used the audio:

- `listening` means that the reviewer heard it.
- `spectrogram` means that a spectrogram of it was shown to the reviewer. It does not mean that they studied it.
- Without a method, it is unknown.

For example, Jordan sees seconds 9 to 18 as a spectrogram and plays seconds 12 to 15. The answer has one interval for each. The governance activity [Listen](../../governance-standard/docs/governance.md#activities) is wider than the method `listening`. It covers both.

### Rules across concepts

#### Limits of non-detection

A **non-detection** is a reviewer's conclusion that they checked for a sound and did not detect it. It has no record yet.

**DET-01 — Limits of non-detection.** Missing findings, disagreement and retraction do not establish a non-detection. A non-detection does not establish that the sound did not occur or that the species was absent from the site.

**DET-02 — Examining audio.** [Provenance](../../governance-standard/docs/governance.md#provenance) can say that a person listened to audio, or saw a picture of its sound, even if they recorded no finding. That does not say which sounds they checked for, so it does not establish a non-detection.

#### Provenance and interpretation

**PROV-01 — Incomplete provenance.** Preserve what is known about the source of an annotation or assessment and how it was produced. Leave missing details unknown, including how much audio the reviewer inspected.

##### Verification

**VERIFY-01 — Assessment of an existing annotation.** When a reviewer assesses an existing annotation, they record their judgement in an assessment that refers to it. The annotation stays unchanged. The same rule applies whether a person or a model produced the annotation. The assessment applies only to the annotation that it names. If another run finds the same call, that detection has not been assessed.

**VERIFY-02 — Reviewer judgement.** The reviewer can agree, disagree or report uncertainty without supplying a replacement identification or new boundaries.

**VERIFY-03 — Annotation offered in place of another.** A reviewer who offers an annotation in place of an existing one names the existing one in `in_place_of`. For example, a reviewer rejects a Spotted Owl detection and identifies a Barred Owl instead.

- The link alone does not state a judgement. The reviewer states that in an assessment.
- The existing annotation still [stands](#changes-to-annotations-and-assessments). Only `supersedes` replaces an annotation.
- Both annotations refer to the same recording. Their segments can differ.
- If the reviewer later changes the annotation that they offered, the new one supersedes it and names the same existing annotation in `in_place_of`.
- Without this link, the relationship is unknown. A shared reviewer, protocol, time or segment does not establish it.

#### Corrections and retraction

**COR-01 — Superseding.** Annotations and assessments are immutable. A correction creates one or more new records and identifies each earlier one that they supersede. An annotation can supersede only annotations, and an assessment only assessments. Earlier analyses retain their references to the originals.

##### Retraction

**RET-01 — Effect of retraction.** A retraction records that a contributor no longer stands by an annotation or assessment. It identifies that record and, when known, who retracted it, when and why. The original record stays unchanged. A retraction supplies no replacement.

### Records

Omit any optional value that is unknown. The schemas for an [annotation](../schemas/annotation.schema.json), an [assessment](../schemas/assessment.schema.json) and a [retraction](../schemas/retraction.schema.json) check each record. They cannot check that an end is later than its start, that a record does not supersede itself, or that an annotation is not offered in place of itself.

#### Annotation record

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The UUID of the annotation. |
| `recording_id` | Identifier | Yes | The recording. |
| `segment` | Segment | No | See [SEG-03](recordings.md#segments). Without a segment, the annotation refers to the [recording](recordings.md#annotations). The segment of a [detection](models.md#detection) can end after the recording does. |
| `concept` | Concept reference | Yes | See [Concept reference](taxonomies.md#concept-reference). |
| `run_id` | Identifier | No | The [model run](models.md#model-run) that produced it. See [RUN-04](models.md#model-run) for how a detection must agree with its run. |
| `score` | Decimal string | No | The model's score, as supplied. Models use different scales, so it can be negative or greater than 1. |
| `in_place_of` | Identifier | No | The existing annotation that the reviewer offers this one in place of. See [VERIFY-03](#verification). |
| `supersedes` | List of identifiers | No | Earlier annotations that this one replaces. |

An annotation from a person can also describe [the reviewer's work](#the-reviewers-work).

#### The reviewer's work

An annotation from a person, and every assessment, can have these properties. See [REV-01](#reviewers).

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `protocol` | Object | No | The `id` and `version` of the [review protocol](#review-protocols), such as a form or workflow. For a form, `question` can give the key of the [question](forms.md#decision-notes) that the record answers. |
| `created_by` | Identifier | No | The reviewer. It identifies the person, not their name. |
| `acting_for` | Identifier | No | The group that the reviewer acted for. |
| `created_at` | Timestamp | No | When the reviewer submitted it. |
| `audio_examined` | List | No | The known [audio coverage](#audio-coverage). Each entry has an `audio_resource_id`, and can have `start_seconds` and `end_seconds`, written as in a [segment](recordings.md#segments). It can also have a `method`, which is `listening` or `spectrogram`. It cannot state the channels yet. It can extend beyond the segment of the annotation. |
| `selection_id` | Identifier | No | The [selection](selections.md) that the reviewer was working through. See [SEL-04](selections.md#decision-notes). |

A [form](forms.md) records what a reviewer was asked. A workflow has no record yet.

#### Assessment record

See [Verification](#verification).

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The UUID of the assessment. |
| `assessed_annotation_id` | Identifier | Yes | The annotation that the reviewer assessed. |
| `judgement` | `agree`, `disagree` or `uncertain` | Yes | Whether the reviewer considers the annotation correct. `uncertain` means that they cannot tell. |
| `supersedes` | List of identifiers | No | Earlier assessments that this one replaces. |

An assessment can also describe [the reviewer's work](#the-reviewers-work).

#### Retraction record

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The UUID of the retraction. |
| `retracted_id` | Identifier | Yes | The annotation or assessment that the contributor no longer stands by. |
| `retracted_by` | Identifier | No | The person who retracted it. |
| `retracted_at` | Timestamp | No | When. |
| `reason` | Text | No | Why. |

#### Changes to annotations and assessments

**STAND-01 — Which records stand.** An annotation or assessment stands unless a later one supersedes it or a retraction names it. Retracting the later one does not restore the earlier one. Disagreement does not change whether an annotation stands. Standing does not mean that a record is correct.

#### Metadata fields

**FIELD-01 — Names for permission.** An agreement uses these names to [permit viewing](../../governance-standard/docs/governance.md#document-format). All are restricted. Each name covers only the properties listed. A property that is not listed needs its own name.

| Name | Record | Properties |
| --- | --- | --- |
| `identification` | Annotation | `id`, `recording_id`, `segment`, `concept`, `run_id`, `in_place_of`, `supersedes`, `protocol`, `created_at` |
| | Assessment | `id`, `assessed_annotation_id`, `judgement`, `supersedes`, `protocol`, `created_at` |
| | Retraction | `id`, `retracted_id`, `retracted_at` |
| | [Model run](models.md#model-run) | `id`, `model_name`, `model_version`, `settings`, `taxonomy_id`, `taxonomy_version`, `rule`, `started_at`, and the entries in `inputs` for recordings that the permission covers |
| `score` | Annotation | `score` |
| `reviewer` | Annotation, Assessment | `created_by`, `acting_for`, `audio_examined` |
| | Retraction | `retracted_by`, `reason` |
| `selection` | Annotation, Assessment | `selection_id` |

Without permission for `identification`, a party may not learn that any of these records exists. [Compatible versions](../README.md#compatible-versions) do not add properties to these names.

**FIELD-02 — Hidden values.** An application that omits a restricted value says so beside the record. Otherwise the reader would take it as unknown.

## Related material

- [Example records](../README.md#example), and the [longer history](../tests/owl-history/) that the tests use
- [Draft: richer annotations](drafts/richer-annotations.md), such as non-detections, counts and consensus
- [Open questions across domains](../../QUESTIONS.md#questions-across-domains)
- [Recordings and audio](recordings.md) · [Forms](forms.md) · [Selections](selections.md) · [Models and detections](models.md) · [Taxonomies](taxonomies.md) · [Governance](../../governance-standard/docs/governance.md)
