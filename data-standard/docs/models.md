# Models and detections

[SoundHub data standard](../../README.md) · Draft for partner review

The data standard defines how to describe one run of a model and the detections that it produced. Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The overview, examples, review guidance and open questions set no requirements.

**For reviewers** — Check what the absence of a detection tells a reader. Cite the rule identifier when you report a disagreement.

[Conceptual model](#conceptual-model) · [Decision notes](#decision-notes) · [Not yet covered](#not-yet-covered) · [Related material](#related-material)

## Conceptual model

The diagram and table summarise the definitions and rules below. Dashed arrows show optional links.

```mermaid
flowchart TD
    M[Model run] -.->|when known, used| G[Settings]
    M -.->|may apply| R[Detection rule]
    M -->|predicts concepts in| T[Taxonomy version]
    M -.->|may produce| D[Detection]
    M -->|processed| E[Recording]
    M -.->|when known, used| A[Audio resource]
    A -->|represents| E
    D -->|identifies| C[Concept]
    C -->|belongs to| T
    D -->|refers to| E
    D -.->|may refer to| S[Segment]
    S -->|selects an interval in| E
```

| Review question | Where to find the rule |
| --- | --- |
| Why did a score become a detection? | [Model run](#model-run) |
| Can I compare the scores of two runs? | [Model run](#model-run) |
| Was a recording processed? | [Model run](#model-run) |
| What did the model predict? | [Detection](#detection) |

## Decision notes

### Model run

A **model run** is an activity in which one version of a model processes one or more recordings and produces detections.

**RUN-01 — One configuration.** Everything in a run uses the same model version, settings, taxonomy version and detection rule. A change to any of them is a different run.

- If the name or version of the model is unknown, leave it out. Do not invent one.
- A reader then cannot conclude that two runs used the same model, even if every known value matches. Do not compare or combine their scores as if one model gave them.
- For example, two files of toad detections name "ToadNet" without a version. A person who knows that one model with one configuration made both can describe them as one run.

**RUN-02 — Settings.** The same version of a model can give different results with different settings.

- The settings are the choices beyond the model version that can change its scores or segments. Examples are the overlap between windows, how the audio was resampled and the saved embeddings that the model read.
- Leave out choices that change only speed or memory, such as the batch size. The detection rule has its own property, because it selects from the scores and does not change them.
- Preserve the names that the software uses. The same name can mean different things for two models.
- If the settings are absent or incomplete, the reader cannot conclude that two runs were configured in the same way.

The [model run schema](../schemas/model_run.schema.json) checks this record. It cannot check that each recording appears once.

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The UUID of the run. |
| `model_name` | Text | No | The name of the model, such as `BirdNET`. |
| `model_version` | Text | No | The version of the model, such as `2.4`. |
| `settings` | Object | No | The known settings. Each property is the name of a setting, and its value is text. Write numbers as [decimal strings](recordings.md#decimal-strings). |
| `taxonomy_id`, `taxonomy_version` | Identifier, text | Yes | The taxonomy version that defines the model's output classes. See [CLASS-01](taxonomies.md#model-output-classes). |
| `rule` | Object | No | How the run selected detections from the scores. It has a `minimum_score`, `highest_scores_per_window` or both. A score must meet every limit given. Without a `rule`, the reader does not know how the run selected them. |
| `started_at` | Timestamp | No | When the run started. |
| `inputs` | List | Yes | Recordings that the model finished processing. There is at least one. See [RUN-04](#model-run). |

| Property of an input | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `recording_id` | Identifier | Yes | The recording. |
| `audio_resource_id` | Identifier | No | The audio resource that the model processed. |

**RUN-03 — Missing detections.** A missing detection is not evidence of absence.

- If a run lists a recording and the reader has every detection from that run, a recording with no detections means that the run produced none.
- If the reader does not know whether they have every detection, they cannot conclude this.
- If a run does not list a recording, the run gives no result for it. The list may be partial, the model may have failed, or nobody may have tried.

**RUN-04 — Recordings in a run.**

- The `inputs` can be a partial list, and can grow. No other property of a run changes.
- Each recording appears once.
- A detection refers to a recording in the `inputs` of its run, and to the taxonomy version of its run. If the record of the run is absent, the reader cannot check this.

### Detection

A **detection** is an [annotation](annotations.md#annotation-record) produced by a model run. It names the run in `run_id`. When a model scores audio in windows, the segment is the whole window that it scored, even if the window ends after the recording does. The sound can be anywhere in that window.

## Not yet covered

- Scores that the rule did not accept, and embeddings
- Recordings that a run tried and failed to process
- How a sender says that some detections were left out
- Shared names for settings, such as the window length
- Silent windows
- Training and model files

## Related material

- [Example records](../README.md#example), and the [longer history](../tests/owl-history/) that the tests use
- [Annotations](annotations.md) · [Taxonomies](taxonomies.md) · [Recordings and audio](recordings.md)
- [Open questions across domains](../../QUESTIONS.md#questions-across-domains)
