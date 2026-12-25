# Workflow

[Map of the records](README.md) · **Draft for discussion. This page sets no requirements.**

A **workflow** describes a review with one or more stages. It says which form each stage uses and what decides the next stage. It is needed for protocol design. This page is only an outline, because a workflow depends on the [form](../forms.md).

## Outline

| Part | Purpose |
| --- | --- |
| `id`, `version` | Identify one version. It cannot change after publication, like any [review protocol](../annotations.md#review-protocols). |
| Stages, in order | Each names one version of a form. |
| Input of a stage | The original items, or the items with a given answer in one earlier stage. |
| What the reviewer may see | Such as the predicted species, the score or earlier answers. A workflow can only hide what the terms permit a person to see. |
| Sequence | Stage by stage, item by item or batch by batch. |

A workflow names no recordings and no [selection](selections.md). A colleague can then use it on their own recordings, without access to the original ones.

**In the owl story** — Stage 1 uses the owl form. Stage 2 receives only the detections marked "Incorrect", and asks a second reviewer to identify the sound.

## Open questions

1. **What does an answer name, the form or the workflow?** `protocol` holds one reference, and the current text permits either one. It does not say which kind it is.
   - *A* — `protocol` always names the form. A second link leads to the workflow and stage.
   - *B* — `protocol` names the workflow, and the reader finds the form through the stage.
   - *Recommendation: A.* An answer then leads directly to its question. Answers saved before workflows exist need no change.
2. **Does each use of a workflow need a record?** Someone must be able to say which version was used on which selection. This is the same question as [question 3 about selections](selections.md#open-questions). *Recommendation:* decide both together.
