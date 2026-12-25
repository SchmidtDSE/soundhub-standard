# Forms

[SoundHub data standard](../README.md) · Draft for partner review

The data standard defines how to record the questions that a reviewer answered. Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The example and the other sections set no requirements.

**For reviewers** — Check whether a reader can tell what an answer means from the form alone. Cite the rule identifier when you report a disagreement.

[Decision notes](#decision-notes) · [Example](#example) · [Not yet covered](#not-yet-covered)

## Decision notes

A **form** holds the questions that a reviewer answers, and the answers that they may choose. It is one kind of [review protocol](annotations.md#review-protocols). Annotations and assessments name it in `protocol`, with the version that the reviewer used.

**FORM-01 — Versions.** A form has the same `id` in every version. As [PROT-02](annotations.md#review-protocols) says, a published version cannot change. Any change to the wording, the answers or the taxonomy needs a new version. Existing answers keep the version that they name.

**FORM-02 — Which question an answer belongs to.** Each question has a `key`. An annotation or assessment names the key of its question in `protocol.question`. A form can therefore have several questions that create the same kind of record. If a record names no question and the form has only one question that creates such a record, it answers that one. Otherwise, its question is unknown.

**FORM-03 — Questions that depend on an answer.** `ask_when` names an earlier question with a fixed list of answers, and one of those answers. The reviewer sees the question only after that answer. If `ask_when` is absent, the question is always asked.

**FORM-04 — Taxonomy of a question.** A question that records a concept names the taxonomy version that the reviewer chooses from, in one of two ways:

- `taxonomy_of: "assessed_annotation"` means the taxonomy version of the annotation that the reviewer assesses. One form then works for detections from several models.
- `taxonomy_id` and `taxonomy_version` name one fixed version. The question then works without an existing annotation.

**FORM-05 — Replacements.** With `offered_in_place_of: "assessed_annotation"`, the reviewer offers the new annotation [in place of](annotations.md#verification) the assessed one, and the concept of the assessed annotation is not an allowed answer. Without it, the new annotation replaces nothing. For example, "Which other species do you hear?" has no `offered_in_place_of`.

### Form record

The [form schema](../schemas/form.schema.json) checks this record. It cannot check that each `key` and each answer appears once, or that `ask_when` follows FORM-03. The Python package checks these. The application checks that an answer uses the taxonomy of its question and that a replacement follows FORM-05.

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The UUID of the form. Answers name it in `protocol.id`. |
| `version` | Text | Yes | The version. Answers name it in `protocol.version`. |
| `questions` | List of questions | Yes | At least one question, in the order asked. |

#### Question

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `key` | Text | Yes | A short name, unique in the form. Answers name it in `protocol.question`. |
| `text` | Text | Yes | The exact wording that the reviewer saw. |
| `records` | `judgement` or `concept` | Yes | What an answer creates: an [assessment](annotations.md#assessment-record), or an [annotation](annotations.md#annotation-record). |
| `required` | Boolean | Yes | Whether the reviewer must answer when asked. |
| `ask_when` | Object | No | The `key` of the `question` and the `value` of the `answer` that lead to this question. See FORM-03. |
| `answers` | List | Only for `judgement` | At least one answer, in the order shown. Each has a `value`, which is `agree`, `disagree` or `uncertain`, and the `text` that the reviewer saw. |
| `taxonomy_of` | `assessed_annotation` | For `concept`, unless it names a fixed version | See FORM-04. |
| `taxonomy_id`, `taxonomy_version` | Identifier, Text | For `concept`, unless it has `taxonomy_of` | See FORM-04. |
| `offered_in_place_of` | `assessed_annotation` | No, and only for `concept` | See FORM-05. |

## Example

Version 2 of a form for correcting a detection:

```json
{
  "id": "5e993d70-cea9-48a2-9a59-72cad5baf215",
  "version": "2",
  "questions": [
    {
      "key": "correct",
      "text": "Is this detection correct? Judge only the highlighted part.",
      "records": "judgement",
      "required": true,
      "answers": [
        {"value": "agree", "text": "Correct"},
        {"value": "disagree", "text": "Incorrect"},
        {"value": "uncertain", "text": "Uncertain"}
      ]
    },
    {
      "key": "replacement",
      "text": "What is it instead?",
      "records": "concept",
      "required": false,
      "ask_when": {"question": "correct", "answer": "disagree"},
      "taxonomy_of": "assessed_annotation",
      "offered_in_place_of": "assessed_annotation"
    }
  ]
}
```

Jordan rejects a Spotted Owl detection and chooses Barred Owl. The assessment `disagree` names the question `correct`. The Barred Owl annotation names the question `replacement`. If Jordan chooses only "Incorrect", a reader knows that Jordan was asked for a replacement and gave none.

Another form can ask about a clip with no detection. Its question "Which species do you hear?" records a concept, and has `taxonomy_id` and `taxonomy_version` in place of `taxonomy_of` and `offered_in_place_of`.

## Not yet covered

The [draft for form design](drafts/form.md) lists what a form cannot express yet, such as a question about the type of a call, a count or a note.
