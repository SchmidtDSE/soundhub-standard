# SoundHub data standard

`soundhub-data-standard` defines how to represent bioacoustic recordings, taxonomies, model runs, annotations and assessments so different applications can exchange them.

## Classes and schemas

Pydantic dataclasses define the fields and validate values when you create a Python object. SoundHub generates [JSON Schemas](schemas/) from those definitions. Applications in any language can use a JSON Schema Draft 2020-12 validator to check the structure of each object. The specification defines what the fields mean and how records relate to each other. It covers [recordings](docs/recordings.md), [taxonomies](docs/taxonomies.md), [model runs](docs/models.md), [annotations](docs/annotations.md), [forms](docs/forms.md) and [selections](docs/selections.md).

## What sets a requirement

The specifications mix rules with explanations. Only some parts set requirements, and all of them are still draft decisions:

| Page | What sets a requirement |
| --- | --- |
| [Taxonomies](docs/taxonomies.md), [models](docs/models.md), [annotations](docs/annotations.md), [forms](docs/forms.md), [selections](docs/selections.md) | Only the section "Decision notes" |
| [Recordings](docs/recordings.md) | The definitions, and the rules with an identifier such as REC-01. This page has no "Decision notes". |
| [Drafts](docs/drafts/README.md) | Nothing |

Examples, review guidance and open questions never set requirements.

## Public types

- `Dataset` identifies a collection of recordings.
- `Recording` describes one recording and identifies its source dataset.
- `AudioResource` describes one version of the audio file for a recording.
- `Deployment` describes one recorder in one place for one period and identifies its source dataset.
- `Coordinates` stores latitude and longitude at the supplied precision.
- `TaxonomyVersion` lists the concepts in one version of a taxonomy, with their labels and any external identifiers. `ConceptReference` refers to one of them.
- `ModelRun` describes one run of a model, its settings and the recordings that it processed.
- `Annotation` says which concept a person or a model run identified, and where. `Segment` gives the part of the recording.
- `Assessment` gives a reviewer's judgement of an annotation. Like an annotation from a person, it can say who made it, when, with which protocol and after examining which audio.
- `Retraction` records that a contributor no longer stands by an annotation or assessment.
- `Form` holds the questions that a reviewer answered, with the exact wording and the answers offered.
- `Selection` lists the items that someone chose to review, in order.
- `Timestamp` stores a date and time, its precision and an optional time zone.
- `TimePrecision` specifies the precision of a timestamp, from minutes to microseconds.

## Example

A model finds a Spotted Owl at seconds 12 to 15. Jordan listens and disagrees. The first record is an annotation and the second is an assessment:

```json
{
  "id": "00bb6d28-9199-4c09-97c0-a089378249fa",
  "recording_id": "3a84e217-6e82-4c90-a154-99e328dc461b",
  "segment": {"start_seconds": "12.0", "end_seconds": "15.0"},
  "concept": {
    "taxonomy_id": "82479fc1-dfd7-45d5-8e56-5a19bf82775a",
    "taxonomy_version": "2.4",
    "concept_id": "317392b4-74ac-40bf-a4da-d63ef43b8e47"
  },
  "run_id": "86f099e3-a0fa-4cae-8f1b-41101d1cfc84",
  "score": "0.948"
}
```

```json
{
  "id": "e1c4f580-5f15-45e5-8c35-61e401e788fe",
  "assessed_annotation_id": "00bb6d28-9199-4c09-97c0-a089378249fa",
  "judgement": "disagree",
  "created_at": {"datetime": "2026-05-10T09:05:00Z"}
}
```

The detection does not change. If Jordan identifies a Barred Owl instead, that is a new annotation that names the detection in `in_place_of`. The [test records](tests/owl-history/) hold the whole story, with its dataset, recording, taxonomy, model run and later changes.

## Reading a history

Each object is checked on its own. These functions read several records together:

- `find_standing(annotations, assessments, retractions)` returns the identifiers of the annotations and assessments that are neither superseded nor retracted.
- `find_broken_links(records)` returns a `BrokenLink` for each reference to a record that is absent or of the wrong kind. It also reports different records that share an identifier, records that supersede each other, annotations offered in place of one from another recording, recordings linked to a deployment of another dataset, detections that [disagree with their run](docs/models.md#model-run), answers that do not fit the [question](docs/forms.md#decision-notes) that they name, and answers about nothing in the [selection](docs/selections.md) that they name. Each `BrokenLink` gives the record, the field, the identifier and the problem. The function does not check references to people or groups, because the standard has no records for them. It does not report an absent review protocol either, because a protocol can be a workflow, which has no record.

## Checking a period

`starts_outside_period(recording, deployment)` says whether a recording certainly starts before or after [the period of its deployment](docs/recordings.md#deployment). A missing time gives no conflict. An unknown UTC offset could be anything from −12:00 to +14:00, and a time to the minute could be any moment in that minute. If any possible time is inside the period, there is no conflict. The function does not check that the recording links to the deployment.

## Names for permission

Two mappings give the properties that each name in an agreement covers:

- `RECORDING_FIELDS` covers [recordings and deployments](docs/recordings.md#availability-and-access).
- `ANNOTATION_FIELDS` covers [annotations, assessments, retractions and model runs](docs/annotations.md#metadata-fields).

## Versions

The version in `pyproject.toml` identifies one set of definitions. Change it whenever a field, a rule or an accepted value changes. Wording fixes and internal code changes do not need a new version. The definitions are still a draft, so the next development version can change any of them.

### Compatible versions

Governance agreements name the definitions of the [metadata fields](docs/annotations.md#metadata-fields) that a party may view. [Permission continues across compatible versions](../governance-standard/docs/governance.md#document-format). An incompatible version ends permission to view until a steward renews it, so make incompatible changes rarely.

| Change | Compatible? |
| --- | --- |
| Add an optional field with its own new name for permission. The field is restricted. | Yes |
| Add information to an existing name for permission | No |
| Make a restricted field unrestricted | No |
| Rename or remove a field, or make an optional field required | No |
| Change the meaning, type or accepted values of a field | No |

- **From version 1.0** — Versions with the same first number are compatible. An incompatible change raises the first number.
- **Before version 1.0** — Versions with the same first two numbers are compatible, such as 0.1.0 and 0.1.1. An incompatible change raises the second number.
- **Development versions** — A version with `dev` in its number is compatible with no other version. An agreement names that exact version.

Each version from `0.1.0.dev1` has a Git tag, such as `data-standard-v0.1.0.dev1`. Never move a tag. `0.1.0.dev0` does not identify one set of definitions. Do not cite it.
