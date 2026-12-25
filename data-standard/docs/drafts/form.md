# Form

[Map of the records](README.md) · **Draft for discussion. This page sets no requirements.**

A **form** holds the questions that a reviewer answers, and the answers that they may choose. It is one kind of [review protocol](../annotations.md#review-protocols). Annotations and assessments can already name a protocol and its version. The test records name version 1 of protocol `5e993d70…`, but no record says what it asked. Without that record, a reader cannot tell whether a missing replacement means "not asked" or "asked, but not identified".

This draft keeps the existing reference. The form has the same `id` in every version, as a taxonomy does. [PROT-02](../annotations.md#review-protocols) already says that a published version cannot change. Any change to the wording, the answers or the taxonomy therefore needs a new version. Existing answers keep the version that they name.

## Fields

| Property | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `id` | Yes | The UUID of the form. It is the same in every version. Answers name it in `protocol.id`. | Correcting a detection |
| `version` | Yes | The version. Answers name it in `protocol.version`. | Correcting a detection |
| `questions` | Yes | The questions, in the order asked. | Correcting a detection |

| Property of a question | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `key` | Yes | A short name, unique in the form. Other questions refer to it. | Correcting a detection |
| `text` | Yes | The exact wording that the reviewer saw. | Correcting a detection, exporting |
| `records` | Yes | What an answer creates: `judgement` for an assessment, or `concept` for an annotation in place of the detection. | Correcting a detection |
| `required` | Yes | Whether the reviewer must answer when asked. | Correcting a detection |
| `answers` | For `judgement` | The allowed values, each with the wording shown. | Correcting a detection, exporting |
| `taxonomy_id`, `taxonomy_version` | For `concept` | The taxonomy version that the reviewer chooses from. | Correcting a detection |
| `ask_when` | No | The earlier question and the answer that leads to this one. Without it, the question is always asked. | Correcting a detection |

## Links

- **From a form** — To one taxonomy version for each `concept` question.
- **To a form** — From annotations and assessments, through `protocol`. Later, from a [workflow](workflow.md).

## Example

Version 1 of the form that Jordan used on 10 May. The wording is that of the App's developer page.

```json
{
  "id": "5e993d70-cea9-48a2-9a59-72cad5baf215",
  "version": "1",
  "questions": [
    {
      "key": "correct",
      "text": "Is this detection correct?",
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
      "text": "Replacement",
      "records": "concept",
      "required": false,
      "ask_when": {"question": "correct", "answer": "disagree"},
      "taxonomy_id": "82479fc1-dfd7-45d5-8e56-5a19bf82775a",
      "taxonomy_version": "2.4"
    }
  ]
}
```

Jordan's "disagree" answers `correct`. Jordan's Barred Owl answers `replacement`.

## Open questions

1. **What should version 1 say?** The test records describe the second question as "which class made the sound". The developer page shows only the word "Replacement".
   - *A* — Version 1 matches the developer page. The first research page publishes version 2.
   - *B* — Leave version 1 without content, and start at version 2.
   - *Recommendation: A.* The synthetic answers then have a readable form. Version 2 can improve the wording and name the full BirdNET taxonomy.
2. **Does the form fix the taxonomy?** The App design says that each question fixes its taxonomy and version. The developer page instead uses the taxonomy of each detection.
   - *A* — The form fixes it. A new taxonomy version needs a new form version.
   - *B* — The form says "the taxonomy of the detection". One form then works for detections from several models.
   - *Recommendation: A.* A reader can list the allowed answers from the form alone. The three-owl taxonomy and the full BirdNET list then need different form versions.
3. **Should an answer name its question?** Today the kind of record shows which question it answers. That fails when a form has two questions that both create annotations.
   - *A* — Add the `key` of the question to annotations and assessments before anyone can design a form.
   - *B* — Allow at most one question of each kind.
   - *Recommendation: B now, and A before anyone can design a form.* Real answers saved before then stay clear, because their forms have one question of each kind.

**Left for protocol design** — Other kinds of question, a subset of a taxonomy, default answers, marks and written instructions.
