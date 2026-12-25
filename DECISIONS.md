# Decisions to revisit

These choices shape what an application can do. Each one had a reason, but few have been tested in real research. If one gets in your way, note what you tried to do. That is more useful than a workaround that nobody sees.

This page sets no requirements. The linked definitions do.

## Choices that we made

| Choice | Why | Signs that it is wrong | What a change affects |
| --- | --- | --- | --- |
| **Records never change.** An edit adds a new annotation or assessment that [supersedes](data-standard/docs/annotations.md#corrections-and-retraction) the old one. | An earlier analysis can still find exactly what it used. | Simple edits or undo need a lot of code, or readers often show an old answer by mistake. | Every saved answer, and all code that finds the current one |
| **A judgement is separate from an identification.** "Incorrect" is an [assessment](data-standard/docs/annotations.md#verification). "Barred Owl instead" is an annotation. | A reviewer can reject a detection without naming a species, and can change one part alone. | Saving or showing one answer always needs both records. | Saved answers, and the review code |
| **A judgement is only `agree`, `disagree` or `uncertain`.** | It covers the correction of a detection. | Reviewers want a scale of confidence, or another answer such as "bad audio". | A new accepted value is an incompatible change |
| **A species is named by [taxonomy, version and concept](data-standard/docs/taxonomies.md#concept-reference), not by text.** | The same name can mean different things in two lists. | People expect one search for "Spotted Owl" to cover every model. | Every annotation and search |
| **A detection covers the [whole window](data-standard/docs/models.md#detection) that the model scored.** | The model does not say where in the window the sound is. | One call appears as several detections, or a box does not fit the call. | Playback, counts, and links between detections |
| **A run has [one configuration](data-standard/docs/models.md#model-run).** A new threshold is a new run with new detections. | A reader can tell which scores are comparable. | A small change of threshold copies thousands of detections, and earlier reviews do not carry over. | Every detection names its run |
| **Unknown stays unknown.** A missing value or detection is [never read as "none"](data-standard/docs/models.md#model-run). | Old records are often incomplete. | Pages show "unknown" so often that nobody can use the result. | How each application shows missing values |
| **Every field is [restricted](governance-standard/docs/governance.md#permission) unless marked otherwise**, also in filters, counts and sorting. | A filter can reveal a value that nobody may see. | Useful summaries leave out whole datasets, or stewards permit everything to avoid trouble. | Access rules in every application |
| **No permission [includes another](governance-standard/docs/governance.md#activities).** Annotating does not include listening. | A steward can permit exactly what they intend. | Stewards forget one, and pages work only in part. | Agreements in use, and the meaning of each activity |
| **Listening includes [seeing a spectrogram](governance-standard/docs/governance.md#activities).** | A picture of the sound reveals much of what the sound does. | A steward wants to permit pictures but not sound. | Agreements in use, and the meaning of each activity |
| **A question records only [a judgement or a species](data-standard/docs/forms.md#question).** | An annotation has no field for other answers. | A review asks for the type of a call, a count or a note. | Forms, annotations and names for permission |
| **The link, name and period of a deployment share [one permission](data-standard/docs/recordings.md#availability-and-access).** | It is simple, and nobody has needed to split it. | A project needs to sample evenly across recorders, but may not learn their names. | Splitting it ends existing permission until a steward renews it |
| **An agreement with an [unknown term](governance-standard/docs/governance.md#document-format) is refused as a whole.** | Ignoring the term could give more permission than the party agreed. | An application cannot use real agreements. | The package, and any new kind of permission |

## What has no place yet

These are gaps, not choices against the idea. A prototype can store them in its own way.

| You may want to | What happens today |
| --- | --- |
| Draw a box on a spectrogram | A [segment](data-standard/docs/recordings.md#segments) has a start and an end in time, but no frequencies. |
| Record "Spotted or Barred Owl" | An annotation names exactly one concept. |
| Record "I checked, and heard none" | No record says this. [No annotation does not mean absence](data-standard/docs/annotations.md#limits-of-non-detection). |
| Save counts, call types or notes with an answer | An annotation has no field for them. |
| Know which review an answer belongs to | An answer names its form, but not its [selection](data-standard/docs/drafts/selections.md#open-questions). |
| Run a model only for embeddings | A [run](data-standard/docs/models.md#model-run) needs a taxonomy, and has no place for embeddings. |
| Say that a recording failed to process | A run lists only the recordings that it finished. |
| Follow a model from its training to its detections | A run names its model [only as text](data-standard/docs/drafts/README.md#missing-links). |
| Permit training, running a model or export | An agreement can permit only viewing, listening and annotating. |

## Hard to change after real use

- **Identifiers of a published taxonomy** — Every detection names them.
- **The form that the first real answers name** — They keep the version that they name.
- **Names for permission** — A change to what a name covers [ends permission](data-standard/README.md#compatible-versions) until a steward renews it.
- **The meaning of an activity** — A change of meaning needs a new version of the governance profile. The meaning of "listen" changed once without one, on 25 December 2026, because no agreements existed outside test data. After the first agreement, this is no longer possible.
- **Links that were never saved** — For example, nobody can say with certainty later which review an old answer belonged to.
