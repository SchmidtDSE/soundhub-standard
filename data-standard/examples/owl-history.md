# Following an owl identification

This synthetic example tests the definitions of [taxonomies](../docs/taxonomies.md), [model runs and detections](../docs/models.md) and [annotations](../docs/annotations.md). It sets no requirements. The governance standard uses the [same story](../../governance-standard/examples/owl-correction.md) to test permissions.

A model finds a Spotted Owl in a recording. Jordan listens, disagrees and identifies a Barred Owl. Later, Jordan listens again. The story then has two possible endings.

## The records

| File | What it holds |
| --- | --- |
| [first-review.json](owl-history/first-review.json) | The dataset, the recording, its audio, the taxonomy, the model run, its two detections and Jordan's first review |
| [history-a.json](owl-history/history-a.json) | What the first ending adds |
| [history-b.json](owl-history/history-b.json) | What the second ending adds |
| [second-run.json](owl-history/second-run.json) | Another run, with a stricter rule and more recordings |

Read history A or history B together with the first review, never both. The way these files group records is only for this example. The standard does not define how to package several records.

Dates are in 2026 and in UTC. The recording is A1, which lasts 30 seconds.

## The first review

| Date | Event | Records |
| --- | --- | --- |
| 9 May | BirdNET 2.4 processes A1. Its rule accepts scores of 0.1 or more. It accepts Spotted Owl at seconds 12 to 15, with a score of 0.948, and Great Horned Owl at seconds 21 to 24, with a score of 0.412. | A model run and two annotations |
| 10 May | Jordan, acting for Forest Survey, plays seconds 10 to 17. Jordan disagrees with the Spotted Owl detection and identifies a Barred Owl. | An assessment and an annotation |

| Question | Answer | Rule |
| --- | --- | --- |
| What did the model predict? | Spotted Owl at seconds 12 to 15, with a score of 0.948. | [Detection](../docs/models.md#detection) |
| Why is that a detection? | It names the run that produced it. The score meets the rule of that run, which is at least 0.1. | [Model run](../docs/models.md#model-run) |
| Which Spotted Owl? | The concept in version 2.4 of the named taxonomy. The label alone would not say. | [TAX-01, CONCEPT-03](../docs/taxonomies.md#concepts-and-labels) |
| Is it the same as GBIF's Spotted Owl? | It names GBIF taxon key 2497487 as related. That does not establish that both include exactly the same owls. | [CONCEPT-04](../docs/taxonomies.md#concepts-and-labels) |
| What does Jordan conclude? | The Spotted Owl detection is incorrect. The sound at seconds 12 to 15 is a Barred Owl. | [Records](../docs/annotations.md#records) |
| Which detection does Jordan offer Barred Owl in place of? | The Spotted Owl detection. The Barred Owl annotation names it in `in_place_of`. | [VERIFY-03](../docs/annotations.md#verification) |
| Which interval did Jordan assess? | Seconds 12 to 15. Playing seconds 10 to 17 gave context and did not change it. | [The reviewer's work](../docs/annotations.md#the-reviewers-work) |
| Who assessed it, when and what did they play? | Jordan, for Forest Survey, on 10 May, after playing seconds 10 to 17. The assessment and the Barred Owl annotation each say so. | [REV-01](../docs/annotations.md#reviewers) |
| Did Jordan assess the Great Horned Owl detection? | No. Nothing refers to it. | [Assessment record](../docs/annotations.md#assessment-record) |
| What did the form ask? | Whether the Spotted Owl detection is correct and, if not, which class made the sound. The assessment and the annotation both name version 1 of the form. The standard has no record for its content yet. | [PROT-02](../docs/annotations.md#review-protocols) |
| Does the disagreement show that no Spotted Owl called? | No. | [DET-01](../docs/annotations.md#limits-of-non-detection) |

## Two endings

| | History A | History B |
| --- | --- | --- |
| Date | 17 May | 25 May |
| Event | Jordan plays seconds 12 to 15 again and can no longer tell whether the detection is correct. | Jordan still considers the detection incorrect, but can no longer name the call. |
| Records added | An assessment of "uncertain" that supersedes "disagree". A retraction of the Barred Owl identification. | A retraction of the Barred Owl identification |

| Question | History A | History B | Rule |
| --- | --- | --- | --- |
| What does Jordan now conclude about the detection? | Uncertain | It is incorrect. | [STAND-01](../docs/annotations.md#changes-to-annotations-and-assessments) |
| Does Jordan still identify a Barred Owl? | No | No | [RET-01](../docs/annotations.md#retraction) |
| Does the Spotted Owl detection still stand? | Yes. Nobody superseded or retracted it. That does not make it correct. | The same | [STAND-01](../docs/annotations.md#changes-to-annotations-and-assessments) |
| Can a reader still see what Jordan concluded on 10 May? | Yes. Every earlier record is unchanged. | The same | [COR-01](../docs/annotations.md#corrections-and-retraction) |
| Does the history show that no Barred Owl called? | No | No | [DET-01](../docs/annotations.md#limits-of-non-detection) |

## Cases that look alike

The second run used the same model on 12 May. Its rule accepts a score of 0.5 or more, from the five highest scores in each window.

| Question | Answer | Rule |
| --- | --- | --- |
| Both runs give Spotted Owl a score of 0.948. Is that one detection? | No. Each run produced its own. | [ANN-01](../docs/recordings.md#annotations) |
| Can a reader compare the scores of the two runs? | Yes, as far as the records show. Both name the same model version and the same settings. Only the rule differs. | [RUN-02](../docs/models.md#model-run) |
| Suppose that a third run used a `window_overlap` of 1.5 seconds. Is a different score a different version of the model? | No. The version is the same, but the model scored different windows. | [RUN-02](../docs/models.md#model-run) |
| The second run has no Great Horned Owl detection in A1. Did the score change? | Unknown. A score of 0.412 would not meet this rule, so the same score would also give no detection. | [RUN-03](../docs/models.md#model-run) |
| `nothing-found.wav` has no detections. Was it processed? | Yes. The second run lists it. These files hold every detection of both runs, so the rule accepted no score. This does not show that no owl called. | [RUN-03](../docs/models.md#model-run) |
| Jordan disagreed with the first run's Spotted Owl detection. Has Jordan assessed the second run's? | No. | [Assessment record](../docs/annotations.md#assessment-record) |
| Suppose that only the Spotted Owl detection of the first run is shared. Can a reader tell? | No. The standard has no way to say this yet. | [RUN-03](../docs/models.md#model-run) |
| `damaged.wav` has no detections. What does that say about owls? | Nothing. Neither run lists it. The list may be partial, the model may have failed, or nobody may have tried. | [RUN-03](../docs/models.md#model-run) |
| Suppose that Jordan rejected both detections, one after the other, and offered an annotation in place of each. Which belongs to which? | Each annotation names its own detection in `in_place_of`. The same reviewer, form and day would not say. | [VERIFY-03](../docs/annotations.md#verification) |
| Suppose that Jordan later changes only Barred Owl to Great Horned Owl. What is added? | One annotation. It supersedes Barred Owl and names the same Spotted Owl detection in `in_place_of`. The disagreement stays as it was. | [VERIFY-03, COR-01](../docs/annotations.md#rules-across-concepts) |
| Suppose that the Barred Owl annotation does not say who created it. Who identified the Barred Owl? | Unknown, even though Jordan made the assessment. The annotation still stands, and still names the detection that it was offered in place of. | [PROV-01](../docs/annotations.md#provenance-and-interpretation) |

## Tracing in both directions

- **Back** — From the Barred Owl identification to the detection that it was offered in place of, and to the audio played. From the detection to its run, then to the audio resource and recording A1.
- **Forward** — From A1 to the runs that processed it, their detections, the assessments of them and the annotations offered in their place.
