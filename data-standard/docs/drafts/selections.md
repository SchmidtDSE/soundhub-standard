# Selection, collection and partition

[Map of the records](README.md) · **Draft for discussion. This page sets no requirements.**

These three ideas overlap, so this page designs them together. All three say something about a set of examples:

| Idea | Question it answers | Can it change? |
| --- | --- | --- |
| **Selection** | Which items were chosen, in what order, and how? | No |
| **Frozen collection** | Which items and which exact answers did this experiment use? | No |
| **Partition** | Which recordings are for training, validation or test? | Only as a new version |

A frozen collection has everything that a selection has, plus the answers. This draft therefore uses one record, `Selection`, for both. An item in a frozen collection also lists its answers. The collection that a researcher edits from day to day is working state in an application, and has no record here.

A partition is a separate record. It covers recordings, not items, and it can exist before anyone chooses an item. One partition can protect many selections.

Answers need no separate revision numbers. Annotations and assessments never change, and a correction has a new identifier ([COR-01](../annotations.md#corrections-and-retraction)). A list of identifiers is therefore a list of exact revisions.

## Selection fields

| Property | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `id` | Yes | The UUID of the selection. | Reviewing a set |
| `created_at` | No | When the selection was made. It shows whether a test sample came before active learning. | Frozen collections |
| `items` | Yes | The items, in order. | Reviewing a set |
| `method` | No | How the items were chosen. Without it, the method is unknown. | Reviewing a set |
| `source_selection_ids` | No | Earlier selections that the items came from. | Frozen collections |
| `partition` | No | The `id` and `version` of the partition that the selection respected. | Frozen collections |

| Property of an item | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `id` | Yes | The UUID of the item. A training report refers to it. | Training |
| `annotation_id` | One of these | The detection or other annotation to review. It already names its recording and segment. | Reviewing a set |
| `recording_id`, with an optional `segment` | One of these | A recording, or part of one, that has no annotation. | Frozen collections |
| `answers` | No | The exact annotations and assessments that were frozen with the item. An absent list says nothing about whether answers exist. | Frozen collections |

| Property of the method | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `draw` | Yes | `all`, `first` or `random`. | Reviewing a set |
| `filters` | No | Names and values, as text, as in the settings of a [model run](../models.md#model-run). | Reviewing a set |
| `order` | No | The order used, in words. | Reviewing a set |
| `requested_count` | No | How many items were wanted. Fewer items means a shortfall. | Reviewing a set |
| `seed` | No | The seed of a random draw. | Frozen collections |
| `eligible_count` | No | How many items passed the filters. | Sampling |
| `strata` | No | For each stratum, its name, the eligible count and the requested count. | Sampling |
| `guided_by` | No | The confirmed example, or the [model](models-and-training.md), that ranked the items. | Similarity search, probes |

## Partition fields

| Property | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `id`, `version` | Yes | The UUID, which is the same in every version, and the version. | Frozen collections |
| `created_at` | No | When this version was made. | Frozen collections |
| `seed` | No | The seed, if the groups were assigned at random. | Frozen collections |
| `groups` | Yes | Recordings that must stay together. A recording appears in at most one group. | Frozen collections |

| Property of a group | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `recording_ids` | Yes | The recordings. | Frozen collections |
| `role` | No | `training`, `validation` or `test`. Without it, the group is unassigned and nobody uses it for any role. | Frozen collections |
| `reason` | No | Why these recordings belong together, such as "same deployment". | Frozen collections |

**Keeping training and test data apart** — Each item leads to one recording, and the partition gives that recording one role. A reader can therefore check a training run without the original application. The check covers every clip from the recording, in every selection. It must also cover the items in `guided_by`, because a test example must not steer the search.

## Links

- **From a selection** — To annotations or recordings, answers, earlier selections, a partition version and, later, a model.
- **From a partition** — To recordings only.
- **To a selection** — From a [training run](models-and-training.md). Answers do not name the selection that they were given in. See question 3.

## Example

On 8 May, before any model ran, the team assigned three recordings. On 9 May, a selection for review took both detections, highest score first. Jordan answered the first, and Alex the second. On 14 May, the team froze both items with their answers.

```json
{
  "partitions": [
    {
      "id": "6ada59e3-c040-430d-af3d-d60658e61ccd",
      "version": "1",
      "created_at": {"datetime": "2026-05-08T09:00:00Z"},
      "seed": "417",
      "groups": [
        {"role": "training", "recording_ids": ["3a84e217-6e82-4c90-a154-99e328dc461b"]},
        {"role": "test", "recording_ids": ["2bf5b7a2-98ef-4ce0-b777-9bb21329def7"]},
        {"recording_ids": ["711b5437-0c7c-48e6-b985-aff89b288e33"]}
      ]
    }
  ],
  "selections": [
    {
      "id": "134909a5-9644-441b-b9e4-1e106fdeb24e",
      "created_at": {"datetime": "2026-05-09T12:00:00Z"},
      "method": {
        "draw": "first",
        "filters": {"minimum_score": "0.4"},
        "order": "highest score first",
        "requested_count": 100
      },
      "items": [
        {"id": "a42d238e-9152-4d8a-8c2d-5abc9f0920ab", "annotation_id": "00bb6d28-9199-4c09-97c0-a089378249fa"},
        {"id": "e56d8c22-5362-4011-8c2c-2f3ca142c7a1", "annotation_id": "20cbb351-0089-4559-83ae-87ede50a7c9d"}
      ]
    },
    {
      "id": "4e8223db-f03f-45c6-9391-af6b333e6571",
      "created_at": {"datetime": "2026-05-14T09:00:00Z"},
      "source_selection_ids": ["134909a5-9644-441b-b9e4-1e106fdeb24e"],
      "partition": {"id": "6ada59e3-c040-430d-af3d-d60658e61ccd", "version": "1"},
      "method": {"draw": "all"},
      "items": [
        {
          "id": "4e569619-d3dd-4885-9357-28b7babbb490",
          "annotation_id": "00bb6d28-9199-4c09-97c0-a089378249fa",
          "answers": ["e1c4f580-5f15-45e5-8c35-61e401e788fe", "f099ef01-12cf-4962-95b2-9faf8e82b225"]
        },
        {
          "id": "1d14f787-a601-4268-99dc-9dc42a5e04b5",
          "annotation_id": "20cbb351-0089-4559-83ae-87ede50a7c9d",
          "answers": ["ef9520ef-e4d0-4433-baab-37df8a2048d5"]
        }
      ]
    }
  ]
}
```

- **Shortfall** — The first selection asked for 100 items and found 2.
- **Later change** — Jordan retracts Barred Owl on 17 May in history A, or on 25 May in history B. The frozen selection still names `f099ef01…`. A new selection can leave it out.

## Open questions

1. **How many records?**
   - *A* — `Selection` and `Partition`. A frozen collection is a selection with answers.
   - *B* — A separate record for each of the three.
   - *C* — One record. Each item also states its own role, and there is no partition record.
   - *Recommendation: A.* B repeats the items and their order in two records. In C, two selections could give one recording different roles.
2. **What does a partition assign?**
   - *A* — Recordings, listed one by one. Groups keep related recordings together.
   - *B* — Deployments. A new recording inherits the role of its deployment.
   - *Recommendation: A.* Some recordings have no deployment. With A, a new recording stays unassigned until someone publishes a new version. One group can hold several deployments in the same place, so this does not need a Site record.
3. **Should an answer name the selection that it was given in?** If one detection is in two reviews, today's records cannot say which review an answer belongs to.
   - *A* — Add an optional link from the answer to the selection item.
   - *B* — Add a record for each review, which lists its answers and says when the reviewer finished.
   - *C* — Leave this to each application.
   - *Recommendation: A, decided before the first saved review.* Nobody can reconstruct this link later with certainty.
4. **Does each item need a UUID?**
   - *A* — Yes. Training reports and answers can then name it.
   - *B* — No. Use the position in the list, because the selection never changes.
   - *Recommendation: A.* Position is smaller, but a count from 0 or from 1 is easy to confuse. Check the cost for selections with millions of items.
5. **May a recording change role in a later version?** A recording that a model trained on is no longer independent test data.
   - *A* — Allow any change. The reader compares versions.
   - *B* — Allow a move out of `test`, but never into it.
   - *Recommendation: B.* Apply it once a version has been used for training.
6. **How do we find the same sound under two recording identifiers?** Two partners can contribute the same file ([ID-08](../recordings.md#changes-to-a-recording-or-file)), and a clip can become its own recording ([CLIP-02](../recordings.md#clips)). A partition cannot see that they match.
   - *A* — The person who makes the partition puts known copies in one group.
   - *B* — Add a link between recordings that hold the same sound.
   - *Recommendation: A at first.* Matching checksums can suggest exact copies. They cannot find clips.
