# Map of the records

[SoundHub data standard](../../README.md) · **Draft for discussion. These pages set no requirements.**

These pages show the whole planned shape of the data standard, so that an engineer can review it before we build more. They are a skeleton, not a specification. No schema or code supports the draft records. Where a choice is open, the page gives options and a recommendation. No recommendation is a decision.

[Diagram](#diagram) · [Pages](#pages) · [Governance](#where-governance-connects) · [One detection](#one-detection-from-audio-to-training) · [Problems found](#problems-found-in-existing-definitions) · [Questions for the reviewer](#questions-for-the-reviewer)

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

## Pages

[What exists and what is planned](../../../STATUS.md) lists every record and its status. These pages hold everything that is planned for the data standard:

| Page | What it adds | How far it is |
| --- | --- | --- |
| [Form](form.md) | What a reviewer was asked | Fields proposed |
| [Workflow](workflow.md) | A review with several stages | Outline |
| [Selection, collection and partition](selections.md) | What was chosen, and what it is for | Fields proposed |
| [Embedding](embeddings.md) | Numbers for similarity search | Fields proposed |
| [Model and training run](models-and-training.md) | What made a model | Fields proposed |
| [Richer annotations](richer-annotations.md) | Non-detections, counts, uncertain species and consensus | Rules only |
| [Hierarchies and mappings](hierarchies-and-mappings.md) | Broader groups, and links between taxonomies | Rules only |

Each table of fields says what a field is needed for:

| Need | What a researcher can do |
| --- | --- |
| Correcting a detection | Say whether a detection is correct, with a form that has a record |
| Reviewing a set | Review 100 detections one at a time, leave and return |
| Exporting | Export answers that someone can read without the App |
| Frozen collections | Freeze a collection and protect an evaluation set |
| Protocol design | Design and share a review protocol |
| Sampling | Draw a stratified sample and review by score |
| Similarity search | Find similar examples |
| Probes | Rank the next batch with a small classifier |
| Training | Train a model and compare it with the old one |

A [segment](../recordings.md#segments), a concept and a concept reference are parts of other records. A **review protocol** is the general name for a form or a workflow.

## Where governance connects

This section says how the parts meet today. It proposes no rules.

- **Agreements cover datasets** — By default, the agreement for a dataset also covers its recordings, deployments, audio files, detections, annotations and assessments ([ENT-01 to ENT-03](../../../governance-standard/docs/governance.md#entities)).
- **A selection can cross datasets** — Its items can therefore fall under different agreements. A list of detections also reveals that they exist. Without permission for `identification`, a party may not learn that ([FIELD-01](../annotations.md#metadata-fields)).
- **Nothing covers the draft records yet** — No text says which terms apply to a form, selection, partition or embedding. A model is not part of a recording. An agreement cannot yet express terms for derived results ([ENT-04](../../../governance-standard/docs/governance.md#entities)).
- **Some activities have no permission yet** — An agreement can permit a party to view, listen or annotate. It cannot yet permit a party to train, run a model or export.
- **Provenance** — An activity uses records in a role, such as training example, under one agreement version ([provenance](../../../governance-standard/docs/governance.md#provenance)). The model run and training run supply the scientific half of that history.
- **The stamp** — It travels with an export and names the sources of a result. It can name a form, a selection or a training run only if they have records.

## One detection, from audio to training

The drafts continue the story in the [test records](../../tests/owl-history/). BirdNET finds a Spotted Owl and a Great Horned Owl in recording A1 on 9 May. On 10 May, Jordan rejects the Spotted Owl and identifies a Barred Owl. The drafts reuse those identifiers and add these records. All are synthetic.

| Date in 2026 | Event | Record |
| --- | --- | --- |
| 8 May | The team assigns A1 to training and `nothing-found.wav` to test. `damaged.wav` stays unassigned. | Partition `6ada59e3…`, version 1 |
| 9 May | A selection for review takes both detections. | Selection `134909a5…` |
| 13 May | Alex plays seconds 21 to 24, and agrees with the Great Horned Owl detection. Only the drafts have this assessment. | Assessment `ef9520ef-e4d0-4433-baab-37df8a2048d5` of `20cbb351…`, form version 1 |
| 14 May | The team freezes both items with their answers. | Selection `4e8223db…` |
| 15 May | Training uses one item and excludes the other. | Training run `35145b2d…`, model `90946667…` |
| 17 or 25 May | Jordan retracts Barred Owl. The frozen selection and the training run do not change. | The retraction in `history-a.json` or `history-b.json` |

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

**Decide first** — These answers are needed soonest:

1. What should [version 1 of the form](form.md#open-questions) say? Before real answers name it.
2. Is a frozen collection [the same record as a selection](selections.md#open-questions)? Before the first saved review.
3. Should [an answer name its selection](selections.md#open-questions)? Before the first saved review.
