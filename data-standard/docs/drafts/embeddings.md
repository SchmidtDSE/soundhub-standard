# Embedding

[Map of the records](README.md) · **Draft for discussion. This page sets no requirements.**

An **embedding** is a list of numbers that a model calculates from one interval of audio. Similar sounds should have similar numbers. A researcher can start from one confirmed owl call and find others like it. A small classifier can also learn from embeddings instead of audio.

Numbers from different models, model versions or settings cannot be compared. The record must therefore lead to the model, the exact audio file and the interval. A [model run](../models.md#model-run) already describes the model, its version and its settings. This draft names the run and does not repeat them. In the same way, a detection names its run.

## Fields

| Property | Required? | Meaning | Needed for |
| --- | --- | --- | --- |
| `run_id` | Yes | The model run that produced it. The run gives the model, version and settings. | Similarity search |
| `recording_id` | Yes | The recording. | Similarity search |
| `audio_resource_id` | Yes | The exact file that the model read. Two files of one recording can give different numbers. | Similarity search |
| `segment` | Yes | The interval that the model read, written as in [SEG-03](../recordings.md#segments). | Similarity search |

The numbers themselves are not in the table. See question 2.

## Links

- **From an embedding** — To a model run, a recording and an audio resource.
- **To an embedding** — A [training run](models-and-training.md) names the run that produced the embeddings it used. With the audio and the interval, that leads to each embedding.
- **No link to a detection** — An embedding and a detection can come from the same window. A reader matches them by run, recording and segment. An embedding can exist where no detection does.

## Example

The run of 9 May also saved an embedding for seconds 12 to 15 of A1. This is the window of the Spotted Owl detection.

```json
{
  "run_id": "86f099e3-a0fa-4cae-8f1b-41101d1cfc84",
  "recording_id": "3a84e217-6e82-4c90-a154-99e328dc461b",
  "audio_resource_id": "c1f5e0a7-3d42-4b86-9a17-6e2d8b4f0c15",
  "segment": {"start_seconds": "12.0", "end_seconds": "15.0"}
}
```

A search starts from Jordan's Barred Owl annotation, which has the same recording and segment. It compares this embedding with others from the same model, version and settings.

## Open questions

1. **Does an embedding need its own UUID?**
   - *A* — No. The run, the audio resource and the interval identify it, in the same way that a [segment](../recordings.md#segments) has no identifier.
   - *B* — Yes, as for a detection.
   - *Recommendation: A.* One recording has many windows, so UUIDs add much storage. Nothing planned refers to one embedding on its own. This needs a rule that a run gives at most one embedding for each file and interval.
2. **Where do the numbers go?**
   - *A* — In the record, as a JSON list.
   - *B* — In a separate file of many embeddings. This record says what each row means.
   - *Recommendation: B.* JSON is large and slow for this. The file format stays open until someone needs to exchange embeddings.
3. **Can a model run describe a run that only produces embeddings?** ROBIN has such runs. The current definition says that a run produces detections, and it requires a taxonomy version. A model without classes has none.
   - *A* — Widen the definition, and make the taxonomy optional.
   - *B* — Add a separate record for these runs.
   - *Recommendation: A.* One BirdNET run can produce both. Making the taxonomy optional changes an existing definition, so decide it before real runs are exchanged.
4. **Which channel, and what about a window that ends in silence?** The Standard cannot name a channel yet. It also has an open question about windows that pass the end of the recording. Both change what "the exact audio" means. *Recommendation:* settle both before similarity search. A1 has one channel, so this example avoids the problem.
