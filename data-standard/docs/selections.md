# Selections

[SoundHub data standard](../README.md) · Draft for partner review

The data standard defines how to record what a person chose to review, and in what order. Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The examples and the other sections set no requirements.

**For reviewers** — Check whether a reader can tell which review an answer belongs to. Cite the rule identifier when you report a disagreement.

[Decision notes](#decision-notes) · [Examples](#examples) · [Not yet covered](#not-yet-covered)

## Decision notes

A **selection** is a fixed, ordered list of items that someone chose. An application makes one when a review starts.

**SEL-01 — Fixed.** A selection never changes. Leaving and resuming the review, or editing the collection that it came from, has no effect on it. The order is the one in which the items were chosen. An application can play them in another order.

**SEL-02 — One for each review.** Each review that starts makes its own selection, even if the items are the same as in an earlier one. Resuming a review makes no new selection. To compare answers from two reviews, use the annotation that both lists name.

**SEL-03 — What an item names.** An item names one annotation, such as a detection, or one recording with an optional segment. Each appears once.

- The annotation already names its recording and segment, so the item does not repeat them.
- An item needs no score or species.
- Two detections in the same segment are two items.
- If a newer model run replaces a detection, the item still names the original.

**SEL-04 — Answers.** An annotation or assessment given in a review names the selection in [`selection_id`](annotations.md#the-reviewers-work). The annotation that it judges or replaces shows which item it is about. Nobody can add this link later with certainty.

**SEL-05 — Permission.** A selection does not change when permission for an item ends. The item keeps its place, and shows a reader only that it is not available. Nothing replaces it, and it does not count as answered. No agreement can yet permit a selection as a whole, because one selection can cover several datasets. Until then, only the group that made it can open it.

### Selection record

The [selection schema](../schemas/selection.schema.json) checks this record. It cannot check that each item appears once, or that a segment ends after it starts. The Python package checks these.

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The UUID of the selection. |
| `created_at` | Timestamp | No | When it was made. For a review, this is when the review started. |
| `created_by` | Identifier | No | The person who made it. |
| `acting_for` | Identifier | No | The group that the person acted for. |
| `items` | List of items | Yes | At least one item, in the order chosen. |

| Property of an item | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `annotation_id` | Identifier | Unless it has `recording_id` | The annotation. |
| `recording_id` | Identifier | Unless it has `annotation_id` | The recording. |
| `segment` | [Segment](recordings.md#segments) | No, and only with `recording_id` | The part of the recording. Without it, the item is the whole recording. |

## Examples

A model finds a Pacific Tree Frog and a California Red-legged Frog in the same three seconds. Casey reviews both detections:

```json
{
  "id": "0b0c6c55-3f0e-4c1c-9a53-6f1f6f1d2a01",
  "created_at": {"datetime": "2027-01-12T17:00:00Z"},
  "created_by": "5d1a8a0e-7c55-4a35-8d0b-2f7b1c9e4b02",
  "acting_for": "c7e2f6b4-1d5f-4e0b-b6a1-90d3a4f7ce03",
  "items": [
    {"annotation_id": "7d9f1b3c-5e7a-4c9d-b1f3-5a7c9e1b3d08"},
    {"annotation_id": "2c8e4f6a-9b1d-4e3f-a5c7-d9e1f3a5b706"}
  ]
}
```

A review can also start from audio that no model has processed. This one has 10 seconds at a pond:

```json
{
  "id": "3e5a7c9b-1d2f-4b4c-8e6a-9c0b2d4f6e11",
  "items": [
    {
      "recording_id": "d8f0b2c4-6e7a-4c9b-8d1f-5a7c9e0b2d13",
      "segment": {"start_seconds": "600", "end_seconds": "610"}
    }
  ]
}
```

## Not yet covered

- How the items were chosen, such as at random or by hand. A reader must treat this as unknown. An application should save it when the review starts, because nobody can recover it later.
- Which of two overlapping segments an answer is about
- [Frozen collections and partitions](drafts/selections.md)
