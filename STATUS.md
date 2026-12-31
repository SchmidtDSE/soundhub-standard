# What exists and what is planned

Both standards are drafts, and partners have not agreed to them. Any development version can change.

| Word | Meaning |
| --- | --- |
| **Exists** | The definition, the Python package and its tests support it. |
| **Draft** | A page proposes fields and lists open questions. No code supports it. |
| **Idea** | Described in words only. |

## Data standard

| Record | Status | What it is for |
| --- | --- | --- |
| [Dataset](data-standard/docs/recordings.md#dataset), [recording](data-standard/docs/recordings.md#recording), [audio resource](data-standard/docs/recordings.md#audio-resource) | Exists | Which audio, from whom, and in which file |
| [Deployment](data-standard/docs/recordings.md#deployment) | Exists | One recorder in one place for one period |
| [Taxonomy version](data-standard/docs/taxonomies.md#taxonomy-version-record) | Exists | What each species or sound name means |
| [Model run](data-standard/docs/models.md#model-run) and [detection](data-standard/docs/models.md#detection) | Exists | What a model found, and how it ran |
| [Annotation](data-standard/docs/annotations.md#annotation-record), [assessment](data-standard/docs/annotations.md#assessment-record), [retraction](data-standard/docs/annotations.md#retraction-record) | Exists | What a person identified, judged or no longer stands by |
| [Form](data-standard/docs/forms.md) | Exists | The questions that a reviewer answered |
| [Selection](data-standard/docs/selections.md) | Exists | Which items were chosen for review, and in what order |
| [Form design](data-standard/docs/drafts/form.md) | Draft | Questions about the type of a call, counts and notes |
| [Workflow](data-standard/docs/drafts/workflow.md) | Draft, outline only | A review with several stages |
| [How items were chosen](data-standard/docs/selections.md#not-yet-covered) | Idea | Whether a sample was random, and the query behind it |
| [Frozen collection](data-standard/docs/drafts/selections.md) | Draft | Which items and exact answers an experiment used |
| [Partition](data-standard/docs/drafts/selections.md#partition-fields) | Draft | Which recordings are for training, validation or test |
| [Embedding](data-standard/docs/drafts/embeddings.md) | Draft | Similarity search |
| [Model and training run](data-standard/docs/drafts/models-and-training.md) | Draft | Which examples made a model |
| [Non-detection](data-standard/docs/drafts/richer-annotations.md#detection-and-uncertainty), [counts and attributes](data-standard/docs/drafts/richer-annotations.md#attributes), [alternative identifications](data-standard/docs/drafts/richer-annotations.md#alternative-identifications), [consensus](data-standard/docs/drafts/richer-annotations.md#consensus-and-adjudication) | Idea | Richer answers from reviewers |
| [Hierarchies](data-standard/docs/drafts/hierarchies-and-mappings.md#hierarchies) and [mappings](data-standard/docs/drafts/hierarchies-and-mappings.md#mappings) | Idea | Broader groups, and links between taxonomies |
| [Site](data-standard/docs/recordings.md#site), [device](data-standard/docs/recordings.md#device), [audio transformation](data-standard/docs/recordings.md#audio-transformations) | Idea | More about how audio was made |
| Packages of several records | Not started | Sending a whole dataset to another team |

The [map of the records](data-standard/docs/drafts/README.md) shows how the existing and draft records link to each other.

## Governance standard

| Part | Status |
| --- | --- |
| [Agreements](governance-standard/docs/governance.md#document-format) with versions, withdrawal and an effective date | Exists |
| Permission to view named fields, listen (which includes seeing a spectrogram) or annotate | Exists |
| [Retracting](governance-standard/docs/governance.md#permission) your own work, which needs no permission | Rule exists. The application checks who made the record. |
| [Provenance relations](governance-standard/docs/governance.md#provenance) | Rules exist. The package does not write or read them. |
| [Permission to run a model, train or export](governance-standard/docs/later-topics.md#kinds-of-activity) | Idea |
| [Public licences](governance-standard/docs/later-topics.md#public-licences) | Idea, and a priority |
| [Purposes and expiry dates](governance-standard/docs/later-topics.md#conditions), [obligations](governance-standard/docs/later-topics.md#obligations), [authority](governance-standard/docs/later-topics.md#authority) | Idea |
| [Terms for models and other results](governance-standard/docs/later-topics.md#derived-results), [export and its stamp](governance-standard/docs/later-topics.md#export), [what happens after a withdrawal](governance-standard/docs/later-topics.md#after-a-withdrawal) | Idea |

## Where to read next

- [Decisions to revisit](DECISIONS.md) lists the choices that are most likely to get in your way.
- [Open questions](QUESTIONS.md) lists what nobody has decided.
