# Map of the records

[SoundHub data standard](../../README.md) · **Draft for discussion. These pages set no requirements.**

These pages show the whole planned shape of the data standard, so that an engineer can review it before we build more. They are a skeleton, not a specification. No schema or code supports the draft records. Where a choice is open, the page gives options and a recommendation. No recommendation is a decision.

[Diagram](#diagram) · [Records](#records) · [Governance](#where-governance-connects) · [One detection](#one-detection-from-audio-to-training) · [Problems found](#problems-found-in-existing-definitions) · [Questions for the reviewer](#questions-for-the-reviewer)

## Diagram

Each arrow starts at the record that holds the link. Many links are optional. The field tables on each page say which.

- **Green** — Implemented in the package
- **Yellow** — Described in words only
- **Blue, dashed border** — Draft in these pages

```mermaid
flowchart BT
    REC[Recording] --> DS[Dataset]
    REC --> DEP[Deployment]
    DEP --> DS
    AR[Audio resource] --> REC
    AG[Governance agreement] -->|covers| DS

    RUN[Model run] -->|processed| AR
    RUN -->|processed| REC
    RUN --> TAX[Taxonomy version]

    ANN["Annotation, including a detection"] --> REC
    ANN -->|detection made by| RUN
    ANN --> TAX
    ANN -->|protocol| FORM[Form]
    ANN -->|audio examined| AR
    ASM[Assessment] -->|judges| ANN
    ASM -->|protocol| FORM
    ASM -->|audio examined| AR
    RET[Retraction] -->|withdraws| ANN
    RET -->|withdraws| ASM

    FORM --> TAX
    WF[Workflow] --> FORM

    SEL["Selection, including a frozen collection"] -->|items and answers| ANN
    SEL -->|items| REC
    SEL -->|answers| ASM
    SEL --> PART[Partition]
    PART --> REC
    SEL -->|guided by| MOD[Model]

    EMB[Embedding] --> RUN
    EMB --> AR
    EMB --> REC

    TR[Training run] -->|submitted| SEL
    TR -->|labels| ANN
    TR -->|audio read| AR
    TR -->|embeddings from| RUN
    TR -->|started from| MOD
    MOD -->|made by| TR
    MOD --> TAX

    STAMP[Stamp] -->|describes exported| ANN
    STAMP -->|describes exported| SEL

    classDef done fill:#d5ecd4,stroke:#2f6b2f,color:#111
    classDef words fill:#fbeeb8,stroke:#8a6d00,color:#111
    classDef draft fill:#d9e6f7,stroke:#2b5797,color:#111,stroke-dasharray:5 3
    class DS,REC,DEP,AR,RUN,ANN,ASM,RET,TAX,AG done
    class STAMP words
    class FORM,WF,SEL,PART,EMB,TR,MOD draft
```

The diagram leaves out two things. Annotations, assessments and selections can also name other records of their own kind. Records described in words only, other than the stamp, have no links yet.

## Records

| Record | Status | Links to | Needed for |
| --- | --- | --- | --- |
| [Dataset](../recordings.md#dataset) | Implemented | None | In use |
| [Recording](../recordings.md#recording) | Implemented | Dataset, deployment | In use |
| [Audio resource](../recordings.md#audio-resource) | Implemented | Recording | In use |
| [Deployment](../recordings.md#deployment) | Implemented | Dataset | In use |
| [Taxonomy version](../taxonomies.md#taxonomy-version-record) | Implemented | None | In use |
| [Model run](../models.md#model-run) | Implemented | Recordings, audio resources, taxonomy version | In use |
| [Annotation](../annotations.md#annotation-record), including a [detection](../models.md#detection) | Implemented | Recording, taxonomy version, model run or protocol, audio examined, other annotations | In use |
| [Assessment](../annotations.md#assessment-record) | Implemented | Annotation, protocol, audio examined, other assessments | In use |
| [Retraction](../annotations.md#retraction-record) | Implemented | Annotation or assessment | In use |
| [Form](form.md) | Draft | Taxonomy version | Checkpoint 5 |
| [Selection](selections.md), including a frozen collection | Draft | Annotations or recordings, answers, other selections, partition, model | Checkpoint 9, milestone 2 |
| [Partition](selections.md#partition-fields) | Draft | Recordings | Milestone 2 |
| [Embedding](embeddings.md) | Draft | Model run, recording, audio resource | Milestone 6 |
| [Model](models-and-training.md) | Draft | Taxonomy version, training run | Milestones 7 and 8 |
| [Training run](models-and-training.md#training-run-fields) | Draft | Model, selection, annotations, audio resources, model run | Milestones 7 and 8 |
| [Workflow](workflow.md) | Draft, outline only | Form | Milestone 3 |
| [Site](../recordings.md#site), [device](../recordings.md#device) | Words only | | No planned need |
| [Audio transformation](../recordings.md#audio-transformations) | Words only | | No planned need |
| [Non-detection](../annotations.md#limits-of-non-detection) | Words only | | See [training, question 1](models-and-training.md#open-questions) |
| [Governance agreement](../../../governance-standard/docs/governance.md#document-format) | Implemented, in the governance standard | Dataset or other entity | In use |
| [Stamp](../../../governance-standard/docs/later-topics.md#the-stamp) | Words only, in the governance standard | The exported result and its sources | Checkpoint 11 |

A [segment](../recordings.md#segments), a concept and a concept reference are parts of other records. A **review protocol** is the general name for a form or a workflow.

[Later topics](../later-topics.md) holds draft rules for [hierarchies](../later-topics.md#hierarchies), [mappings](../later-topics.md#mappings), [counts](../later-topics.md#attributes) and [consensus](../later-topics.md#consensus-and-adjudication). These pages do not repeat them.

### What each need is

| Short name | What a researcher can do |
| --- | --- |
| Checkpoint 4 | Import detections from ROBIN |
| Checkpoint 5 | Correct an owl detection on the first research page |
| Checkpoint 9 | Review 100 detections one at a time, leave and return |
| Checkpoint 11 | Export answers that someone can read without the App |
| Milestone 2 | Freeze a collection and protect an evaluation set |
| Milestone 3 | Design and share a review protocol |
| Milestone 4 | Draw a stratified sample and review by score |
| Milestone 5 | Upload recordings and run an existing model |
| Milestone 6 | Find similar examples |
| Milestone 7 | Rank the next batch with a probe |
| Milestone 8 | Train a model and compare it with the old one |

Checkpoint 4 and milestone 5 use existing records, so these pages add none for them. Checkpoint 4 has its own open questions, about the identifiers of an imported detection and results that were left out.

## Where governance connects

This section says how the parts meet today. It proposes no rules.

- **Agreements cover datasets** — By default, the agreement for a dataset also covers its recordings, deployments, audio files, detections, annotations and assessments ([ENT-01 to ENT-03](../../../governance-standard/docs/governance.md#entities)).
- **A selection can cross datasets** — Its items can therefore fall under different agreements. A list of detections also reveals that they exist. Without permission for `identification`, a party may not learn that ([FIELD-01](../annotations.md#metadata-fields)).
- **Nothing covers the draft records yet** — No text says which terms apply to a form, selection, partition or embedding. A model is not part of a recording. An agreement cannot yet express terms for derived results ([ENT-04](../../../governance-standard/docs/governance.md#entities)).
- **Some activities have no permission yet** — An agreement can permit a party to view, listen or annotate. It cannot yet permit a party to train, run a model or export.
- **Provenance** — An activity uses records in a role, such as training example, under one agreement version ([provenance](../../../governance-standard/docs/governance.md#provenance)). The model run and training run supply the scientific half of that history.
- **The stamp** — It travels with an export and names the sources of a result. It can name a form, a selection or a training run only if they have records.

## One detection, from audio to training

The drafts continue the [owl example](../../examples/owl-history.md). They reuse its identifiers and add these records. All are synthetic.

| Date in 2026 | Event | Record |
| --- | --- | --- |
| 8 May | The team assigns A1 to training and `nothing-found.wav` to test. `damaged.wav` stays unassigned. | Partition `6ada59e3…`, version 1 |
| 9 May | A selection for review takes both detections. | Selection `134909a5…` |
| 13 May | Alex plays seconds 21 to 24, and agrees with the Great Horned Owl detection. Only the drafts have this assessment. | Assessment `ef9520ef-e4d0-4433-baab-37df8a2048d5` of `20cbb351…`, form version 1 |
| 14 May | The team freezes both items with their answers. | Selection `4e8223db…` |
| 15 May | Training uses one item and excludes the other. | Training run `35145b2d…`, model `90946667…` |
| 17 or 25 May | Jordan retracts Barred Owl. The frozen selection and the training run do not change. | The retraction of history A or B |

Follow the Spotted Owl detection:

| Step | Record | Link that leads there | Status |
| --- | --- | --- | --- |
| 1 | Audio resource `c1f5e0a7…` of recording A1 | Start here | Implemented |
| 2 | Model run `86f099e3…` | Its `inputs` name the audio and A1 | Implemented |
| 3 | Detection `00bb6d28…`, Spotted Owl | Its `run_id` names the run | Implemented |
| 4 | Selection `134909a5…`, first item | The item names the detection | Draft |
| 5 | Jordan's "disagree" `e1c4f580…` and Barred Owl `f099ef01…` | Both name the detection. **Neither names the selection.** | Implemented |
| 6 | Form `5e993d70…`, version 1 | Both answers name it in `protocol` | Draft form, implemented link |
| 7 | Frozen selection `4e8223db…`, first item | The item names the detection and both answers | Draft |
| 8 | Training run `35145b2d…` | `used` names the item, the label `f099ef01…` and the audio | Draft |
| 9 | Model `90946667…`, the owl classifier | It names the training run | Draft |
| 10 | Any later run of the owl classifier | **It names the model only as text** | Missing link |

## Missing links

| Link | Effect today | Where discussed |
| --- | --- | --- |
| Answer to selection | If a detection is in two reviews, a reader cannot tell which review an answer belongs to. | [Selections, question 3](selections.md#open-questions) |
| Model run to model | The trace from a training clip to later detections stops, except by matching text. | [Training, question 2](models-and-training.md#open-questions) |
| Answer to question | It is clear only while a form has one question of each kind. | [Form, question 3](form.md#open-questions) |
| Recording to a copy or clip of it | The same sound can be in both training and test data. | [Selections, question 6](selections.md#open-questions) |

In these drafts, each link points from the later record to the earlier one, so nobody edits an earlier record. The one open case is [training run and model](models-and-training.md#open-questions), question 3.

## Problems found in existing definitions

These need a decision. Nothing was changed.

1. **A model run needs a taxonomy and produces detections.** A run that only produces embeddings does not fit. See [embeddings, question 3](embeddings.md#open-questions).
2. **A model run names its model by text only.** See [Missing links](#missing-links).
3. **`protocol` can name a form or a workflow, and does not say which.** See [workflow, question 1](workflow.md#open-questions).
4. **A detection does not name its audio resource.** A reader finds it through the inputs of the run. No rule stops a run from listing one recording twice, with two files. The reader then cannot tell which file gave the detection.
5. **The example taxonomy is named version 2.4, but has only three owls.** A published version cannot change. The full BirdNET 2.4 list must therefore use a different taxonomy UUID, or the two will look like the same version.

## Questions for the reviewer

1. **Can you follow one detection from the audio to a training example using only these records?** Try the [steps above](#one-detection-from-audio-to-training) without the App. Then go back from the owl classifier to the audio. Where did you have to guess?
2. **Which links are missing or point the wrong way?** The [list above](#missing-links) is our own. What did it miss?
3. **What would be expensive to change after real data arrives?** These are our candidates. Which would you add or remove?

| Choice | Why it is hard to change later |
| --- | --- |
| The content of the form that real answers name first | Answers keep the version that they name. |
| Whether an answer names its selection | Nobody can add the missing link with certainty later. |
| The UUID and version of the published BirdNET taxonomy | Every detection names them. |
| Whether a model run names its model by UUID | Old runs could only be matched by name. |
| What a partition assigns, and whether a role can change | A model cannot forget a recording that it trained on. |
| How an embedding is identified | There can be many millions of them, and search indexes depend on it. |
| Which name for permission covers each new field | A change to an existing name [ends permission to view](../../README.md#compatible-versions) until a steward renews it. |

**Decide first** — The checkpoints need these answers soonest:

1. What should [version 1 of the form](form.md#open-questions) say? Before checkpoint 5.
2. Is a frozen collection [the same record as a selection](selections.md#open-questions)? Before checkpoint 9.
3. Should [an answer name its selection](selections.md#open-questions)? Before checkpoint 9.
