# Model and training run

[Map of the records](README.md) · **Draft for discussion. This page sets no requirements.**

A **training run** is an activity that uses examples to make a new model. A **model** here means one version of a model, such as BirdNET 2.4. Together, the two records let a reader trace a model back to the exact clips and answers that shaped it. They also let a reader trace a clip forward to every model that used it.

What a researcher submits and what the software uses can differ. For example, a file may fail to load. The [selection](selections.md) says what was submitted. The training run says what happened to each item. Three outcomes are possible:

| The item is in | Meaning |
| --- | --- |
| `used` | The training used it. |
| `excluded` | The training did not use it, for the reason given. |
| Neither list | Unknown. The report is incomplete. |

The same two records describe a **probe**, which is a small classifier that ranks the next batch for review.

## Model fields

| Property | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `id` | Yes | The UUID of this version of the model. | Milestones 7 and 8 |
| `name`, `version` | Yes | As in `model_name` and `model_version` of a [model run](../models.md#model-run). | Milestone 8 |
| `taxonomy_id`, `taxonomy_version` | Yes | The taxonomy version of the output classes. See [CLASS-01](../taxonomies.md#model-output-classes). | Milestone 8 |
| `training_run_id` | No | The training run that made it. Without it, the training data is unknown. | Milestones 7 and 8 |

## Training run fields

| Property | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `id` | Yes | The UUID of the training run. | Milestones 7 and 8 |
| `started_at` | No | When it started. | Milestone 8 |
| `base_model_id` | No | The model that it started from, when fine-tuning. | Milestone 8 |
| `embedding_run_id` | No | The model run whose [embeddings](embeddings.md) it learned from. | Milestone 7 |
| `selection_id` | Yes | The frozen selection that was submitted. It also names the partition. | Milestones 7 and 8 |
| `used` | Yes | The items that the training used. The list can be empty. | Milestones 7 and 8 |
| `excluded` | Yes | The items that it did not use. Each has an `item_id` and a `reason` in words. | Milestone 8 |

| Property of a used item | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `item_id` | Yes | The item in the selection. | Milestones 7 and 8 |
| `label_annotation_ids` | Yes | The annotations whose concepts the training used as labels. | Milestones 7 and 8 |
| `audio_resource_id` | No | The file that the training read, if known. | Milestone 8 |

## Links

- **From a model** — To its taxonomy version and its training run. The result names the activity, as a detection names its run.
- **From a training run** — To a base model, a selection, labels, audio resources and, for a probe, a model run.
- **To a model** — From a later training run, or from a selection that it guided. A model run names its model only by name and version. See question 2.

## Example

On 15 May, the team submitted the frozen selection of 14 May. ROBIN used one item and could not load the clip of the other. One example cannot train a useful model. It only shows the links.

```json
{
  "models": [
    {
      "id": "178741c5-fb7e-455d-94a0-7df2ef35526a",
      "name": "BirdNET",
      "version": "2.4",
      "taxonomy_id": "82479fc1-dfd7-45d5-8e56-5a19bf82775a",
      "taxonomy_version": "2.4"
    },
    {
      "id": "90946667-9e6a-41fb-a57b-7a888d42f110",
      "name": "Owl classifier",
      "version": "1",
      "taxonomy_id": "82479fc1-dfd7-45d5-8e56-5a19bf82775a",
      "taxonomy_version": "2.4",
      "training_run_id": "35145b2d-501e-458d-90c1-383002971790"
    }
  ],
  "training_runs": [
    {
      "id": "35145b2d-501e-458d-90c1-383002971790",
      "started_at": {"datetime": "2026-05-15T09:00:00Z"},
      "base_model_id": "178741c5-fb7e-455d-94a0-7df2ef35526a",
      "selection_id": "4e8223db-f03f-45c6-9391-af6b333e6571",
      "used": [
        {
          "item_id": "4e569619-d3dd-4885-9357-28b7babbb490",
          "label_annotation_ids": ["f099ef01-12cf-4962-95b2-9faf8e82b225"],
          "audio_resource_id": "c1f5e0a7-3d42-4b86-9a17-6e2d8b4f0c15"
        }
      ],
      "excluded": [
        {
          "item_id": "1d14f787-a601-4268-99dc-9dc42a5e04b5",
          "reason": "The clip could not be loaded."
        }
      ]
    }
  ]
}
```

- **The label is Jordan's, not the model's** — The item is the Spotted Owl detection. The label is Barred Owl, from the annotation that Jordan offered in its place.
- **After the retraction** — Jordan later retracts Barred Owl. The training run does not change. A reader can now find that the owl classifier learned from a retracted identification.
- **What stays unknown** — BirdNET has no training run here. Nobody can tell whether it trained on the test recording.

## Open questions

1. **How does the record hold an example that shows what a sound is not?** Jordan's "disagree" does not establish that no Spotted Owl called ([DET-01](../annotations.md#limits-of-non-detection)). A label is an annotation, and an annotation only says what is present.
   - *A* — First define a record for a [non-detection](../annotations.md#limits-of-non-detection), and let a label name it.
   - *B* — Let the training run say that it treated a "disagree" as a negative example.
   - *Recommendation: B for milestone 8.* It reports what the software did and makes no claim about the sound. Use A when a form asks whether a species is absent.
2. **Should a model run name its model by UUID?** Without that link, a reader cannot follow a training example to later detections, except by matching text.
   - *A* — Add an optional `model_id` to the model run, and keep the name and version.
   - *B* — Require each name and version to be unique.
   - *Recommendation: A.* Nobody controls names across partners. This changes an existing definition, so it needs its own decision.
3. **Which record holds the link between a training run and its model?**
   - *A* — The model names the training run. A failed run has no model.
   - *B* — The training run names the model.
   - *Recommendation: A.* It follows the pattern of detections, and one run can make several models.
4. **What if reviewers disagree about one item?**
   - *A* — The training run names the labels that it used. The selection keeps every answer.
   - *B* — Require one agreed answer first, as a [consensus result](../later-topics.md#consensus-and-adjudication).
   - *Recommendation: A.* It records what happened under any method. B can still supply the label.
5. **What if the software trained on a different interval?** A model may cut the item into its own windows.
   - *A* — Add an optional `segment` to a used item.
   - *B* — Say nothing, and let the reader assume the whole item.
   - *Recommendation: A.* Ask first whether ROBIN can report it.
