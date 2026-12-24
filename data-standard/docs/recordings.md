# Recordings and audio

[SoundHub data standard](../../README.md) · Draft for partner review

This specification defines individual dataset, recording, audio resource and deployment objects, recording identity and how to refer to the same interval across file versions. Partner agreement and packaging for collections remain open.

Definitions and rules record draft decisions. Examples, review guidance and open questions set no requirements. The [dataset](#dataset), [recording](#recording), [audio resource](#audio-resource) and [deployment](#deployment) tables state what partners must exchange. Other property lists define meanings. A listing alone does not say whether partners must supply a property.

**For reviewers** — Check which identities stay the same when a partner moves a file, converts it or corrects a timestamp. Cite the rule identifier or definition when you report a disagreement.

[Conceptual model](#conceptual-model) · [Concept specifications](#concept-specifications) · [Rules across concepts](#rules-across-concepts) · [Related material](#related-material)

## Conceptual model

The diagram and table summarise the definitions and rules linked below. Dashed arrows show optional links.

```mermaid
flowchart TD
    A[Audio resource] -->|represents| R[Recording]
    N[Annotation] -->|refers to| R
    N -.->|may refer to| S[Segment]
    X[Detection] -->|is a kind of| N
    S -->|selects an interval in| R
    R -->|belongs to exactly one| D[Source dataset]
    R -.->|at most one| P[Deployment]
    P -->|belongs to exactly one| D
```

| For one recording | Where to find the rule |
| --- | --- |
| Exactly one source dataset | [Minimum information (REC-01)](#recording) |
| Zero or more audio resources in an exchange | [Audio resource](#audio-resource) and [availability (AV-01)](#availability-and-access) |
| Zero or more segments | [Segment identity (SEG-01)](#segments) |
| At most one deployment | [Links (DEP-02)](#deployment) |
| One physical recorder, even if its identity is unknown | [Device (DEV-01)](#device) |

## Concept specifications

### JSON objects and conformance

The dataset, recording, audio resource and deployment tables below follow the [dataset schema](../schemas/dataset.schema.json), [recording schema](../schemas/recording.schema.json), [audio resource schema](../schemas/audio_resource.schema.json) and [deployment schema](../schemas/deployment.schema.json). Each schema defines a single object. All the schemas in this standard use the [shared definitions](../schemas/common.schema.json).

- Supply only the properties defined for each object. This rule also applies to nested objects. Omit unknown optional values. Explicit JSON `null` is invalid.
- The schemas check required properties, text, UUIDs and filenames. They also check timestamp notation, checksum notation, sample rates, counts and the notation, range and precision of decimal values.
- Full conformance also requires the written rules. Check calendar dates and named time zones as specified in REC-03. An invalid date, time or zone identifier is an error. A warning alone does not invalidate an object.

An individual object cannot establish global uniqueness or continuity of identity across changes.

### Dataset

A **dataset** is a collection of recordings that the contributor defines. Each dataset has a globally unique dataset identifier.

**DATA-01 — Membership.** A dataset contains only its own recordings. The contributor decides which recordings to group together, regardless of when they upload them.

**DATA-02 — Reuse.** Projects can use recordings from several datasets without changing their source datasets.

**DATA-03 — Minimum information.** Only the dataset identifier is required. Renaming a dataset preserves its identifier.

<!-- BEGIN GENERATED: dataset -->

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The stable, globally unique UUID of the dataset. |
| `name` | Text | No | A label for the dataset. |
| `description` | Text | No | Text that describes the collection. |

<!-- END GENERATED: dataset -->

### Recording

A **recording** represents a continuous interval of captured audio. One original audio file normally defines its boundaries, even when capture is continuous. See [Clips](#clips) for the case where the source recording is unknown.

**REC-01 — Minimum information.** Each recording has its own globally unique identifier and refers to exactly one source dataset by UUID. Partners can exchange a recording without including the dataset itself. Applications decide what additional information they need.

<!-- BEGIN GENERATED: recording -->

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The stable UUID that identifies the recording on its own. |
| `source_dataset_id` | Identifier | Yes | The UUID of the dataset that supplied the recording. |
| `contributor_reference` | Text | No | The contributor's own reference for this recording. |
| `contributed_filename` | string | No | The filename supplied when the contributor first added the recording to its source dataset. |
| `start_time` | Timestamp | No | The best available estimate of when capture began. |
| `duration_seconds` | string | No | The best available estimate of the captured interval in seconds. |
| `coordinates` | Coordinates | No | Capture coordinates in WGS 84 decimal degrees. |
| `deployment_id` | Identifier | No | The UUID of the deployment that the recording comes from. |

<!-- END GENERATED: recording -->

**REC-02 — Contributor references.** Preserve the contributor's reference even if it repeats within a dataset.

**REC-03 — Start time.**

A recording has at most one current start time. The `start_time` object requires a `datetime` string and permits an optional `time_zone` string.

- Use the ISO 8601 form `YYYY-MM-DDTHH:MM` with a valid Gregorian date, uppercase `T` and a 24-hour clock. For second precision, append `:SS`. For fractional seconds, follow the seconds with a decimal point and one to six digits.
- Preserve the supplied precision, including trailing zeros. A time reported to the minute has no seconds component.
- Preserve a known UTC offset. Append `Z` for UTC or `±HH:MM` for a nonzero offset. The offset determines the instant in UTC.
- If supplied, `time_zone` must identify a zone in the IANA time zone database. If the zone and offset disagree at that instant, report a warning and preserve both values.

**REC-04 — Unknown UTC offset.**

- Contributors can share a start time with an unknown UTC offset.
- Omit the offset suffix. Preserve the reported date and time even when a named zone is supplied. Never infer an offset from the zone.
- Readers must be able to distinguish it from a time that identifies an instant in UTC.

**REC-05 — Recording duration.**

- Express recording duration as a positive [decimal string](#decimal-strings) in seconds with up to six decimal places (microsecond precision). Preserve the supplied precision, including trailing zeros.
- Omit the duration if it is unknown.

See [Changes to a recording or file](#changes-to-a-recording-or-file) and [Availability and access](#availability-and-access).

[Open questions](../../QUESTIONS.md#recordings-and-audio) cover metadata history, uncertainty and duration.

### Audio resource

An **audio resource** is a particular representation of a complete recording. Partners can refer to zero or more audio resources for each recording in an exchange.

**RES-01 — Resource information.** Each audio resource has its own globally unique identifier and refers to exactly one recording by UUID. The other properties describe the file. Different resources for the same recording can have different values.

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The stable UUID that identifies this version of the file. |
| `recording_id` | Identifier | Yes | The UUID of the recording that the audio resource represents. |
| `sha256` | string | No | The SHA-256 checksum of the complete file, including its header. |
| `sample_rate` | number | No | The number of samples per second per channel. |
| `sample_count` | integer | No | The number of samples per channel. |
| `channel_count` | integer | No | The number of audio channels. |

- Write the sample rate as a positive number. It can have a fraction, such as `5512.5`.
- Write the sample count and channel count as positive whole numbers.
- The object cannot yet state the channel layout, which is the arrangement of the audio channels. It also cannot state links to other audio resources or which resource is the original.

**RES-02 — Original resource.**

- A contributor can identify the file that the recorder produced as the original resource.
- Upload order alone cannot establish which resource is the original.
- A recording can exist without a reference to the original resource.

**RES-03 — Checksum.** Write the checksum as 64 lowercase hexadecimal digits. A file with a different checksum is not this audio resource. See [ID-02 and ID-08](#changes-to-a-recording-or-file).

See [Changes to a recording or file](#changes-to-a-recording-or-file) and [Audio transformations](#audio-transformations).

### Audio transformations

An **audio transformation** is an activity that processes audio.

**TR-01 — Transformation type.** The type describes what the activity does.

- The vocabulary of types is extensible.
- The same types apply whether or not the application saves the output.

**TR-02 — Output.** A transformation can occur without creating a new audio resource. When it produces an audio resource, it links the input and output audio resources.

**TR-03 — Same recording.** Transformed audio qualifies as an audio resource for the same recording if it meets all three conditions.

| Condition | What fails the condition |
| --- | --- |
| The audio derives from a single recording. | Joining audio from different recordings combines sources. |
| The audio covers the complete recording. | Trimming the audio removes part of the recording. |
| Each point in the output corresponds to the same elapsed time in the original capture. | Time stretching changes the timeline. |

### Segments

A **segment** is a selection within one recording. A recording can have zero or more segments.

**SEG-01 — Identity.** The information below fully defines a segment.

| Information | Meaning |
| --- | --- |
| Recording | The recording that contains the selection, independent of its audio resources. |
| Start and end times | Both are elapsed times from the start of the recording. Segments can have different durations. |
| Frequency range | An optional band of frequencies within the selection. |

- Independent selections with identical bounds on the same recording describe the same segment.
- A segment has no separate identifier.
- A segment has no provenance of its own. See [Annotations](#annotations) for the provenance of results.
- A segment has no revision history.

**SEG-02 — Audio files.** A segment needs no separate audio file.

**SEG-03 — Segment object.** A record that refers to a segment names the recording and supplies a `segment` object.

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `start_seconds` | string | Yes | Elapsed time from the start of the recording. It can be `0`. |
| `end_seconds` | string | Yes | Elapsed time from the start of the recording. It is later than the start. |

Express both as [decimal strings](#decimal-strings) with up to six decimal places. Preserve the supplied precision. The object cannot state a frequency range yet.

See [Segment positions and sample intervals](#segment-positions-and-sample-intervals).

### Site

A **site** is a geographic grouping of monitoring locations that the contributor defines. This section describes the term only. No object links to a site yet.

**SITE-01 — Continuity.** Several deployments can use the same site. A site can persist across seasons, equipment changes and gaps in monitoring.

See [Deployment](#deployment) and [Coordinates](#coordinates).

### Device

SoundHub uses **device** and **microphone** as synonyms. Both refer to an individual physical recorder. This section describes the term only. No object links to a device yet.

**DEV-01 — Capture.** Each recording comes from exactly one device, even if the contributor cannot identify it. Recordings from different sites can come from the same device.

**DEV-02 — Identification.**

- Contributors can share the recorder model even when the device identity is unknown.
- Matching names or models alone do not establish device identity.

### Deployment

A **deployment** describes one recorder in one place for one period. Each deployment belongs to exactly one source dataset.

| Property | Type | Required? | Meaning |
| --- | --- | --- | --- |
| `id` | Identifier | Yes | The stable UUID that identifies the deployment. |
| `source_dataset_id` | Identifier | Yes | The UUID of the dataset that the deployment belongs to. |
| `name` | Text | No | A label for the deployment. |
| `start_time` | Timestamp | No | When the deployment started. |
| `end_time` | Timestamp | No | When the deployment ended. |
| `coordinates` | Coordinates | No | The coordinates of the recorder in WGS 84 decimal degrees. |

Write both times in the form that [REC-03 and REC-04](#recording) describe.

**DEP-01 — Period.** The contributor decides when each deployment starts and ends. If the recorder moves to another place, or another recorder replaces it, that is a new deployment. If only a date is known, write the start as `00:00` and the end as `23:59` on that day. The end must not be certainly before the start, given the precision and any unknown UTC offset. Without an end, the deployment may still be running, or its end may be unknown.

**DEP-02 — Links.** A recording can link to at most one deployment, from its own source dataset.

**DEP-03 — Times outside the period.** A recording remains valid if its start time is outside the period of its deployment. Preserve both values and the link. Report the conflict only if it is certain, given the precision and any unknown UTC offset. An unknown offset can be anything from −12:00 to +14:00. Treat each unknown offset separately.

See [Coordinates](#coordinates), [Availability and access](#availability-and-access) and the [open questions about field context and permission](../../QUESTIONS.md#recordings-and-audio).

## Rules across concepts

### Text values

**TEXT-01 — Text in these objects.** These rules apply to dataset names and descriptions, deployment names, contributor references and contributed filenames.

- Use Unicode text with at least one character other than whitespace. Omit unknown values.
- Reject text that contains the NUL character (U+0000). Some databases cannot store it.
- Preserve the supplied text, including case and leading zeros.
- These values can repeat. The standard sets no maximum length.

Supply the contributed filename without a directory path. Reject names that contain `/` or `\` and names equal to `.` or `..`. A file extension is optional. Later renames and conversions leave the contributed filename unchanged.

### Decimal strings

Use JSON strings for durations, coordinates, segments and scores. Write at least one digit before the decimal point. Omit unnecessary leading zeros. If a fraction is present, use a full stop followed by one or more digits. Preserve trailing fractional zeros. Use a minus sign for negative values. Do not use a plus sign or exponent notation.

### Identifiers

**ID-01 — Identifier type.** Each identifier that this standard defines is a [UUID version 4 (UUIDv4)](https://www.rfc-editor.org/rfc/rfc9562.html#section-5.4). Preserve each identifier as a lowercase, hyphenated UUID string without a type prefix. Applications may add a type prefix for display only.

### Changes to a recording or file

**ID-02 — File contents.** Any change to the file contents creates a new audio resource.

| Rule | Action | Recording identity | Audio resource identity |
| --- | --- | --- | --- |
| ID-03 | Move or rename a file, or make a byte-identical copy | Unchanged | Unchanged |
| ID-04 | Correct metadata in SoundHub only | Unchanged | Unchanged |
| ID-05 | Correct a timestamp in the file header | Unchanged | New resource |
| ID-06 | Convert the complete file without loss | Unchanged | New resource with the same samples |
| ID-07 | Resample the complete recording and preserve its timeline | Unchanged | New resource with different samples |

See [Audio transformations](#audio-transformations) for the conditions under which an output represents the same recording. See [Clips](#clips) for extracts.

**ID-08 — Independent contributions.** Independent contributions of the same file can have separate recording and audio resource identities. Matching file contents alone do not require contributors to merge records.

**ID-09 — Duplicate detection.** Applications decide whether and how to detect duplicates. The standard preserves established identities. It does not require applications to check that audio content is unique across contributions.

[Open question about metadata history](../../QUESTIONS.md#recordings-and-audio)

### Clips

| Rule | Source of a clip | How to interpret the clip |
| --- | --- | --- |
| CLIP-01 | The clip covers only part of an identified recording. | It is a segment export, even if the original file is lost or withheld. |
| CLIP-02 | The contributor cannot identify the source recording. | The contributor can use the clip to define a recording. If so, the clip is a complete audio resource for that recording. |

**CLIP-03 — Duration.** If a clip defines the recording, its duration is the length of the clip. The clip alone cannot establish the total survey effort.

[Open question about exchanging and tracing segment exports](../../QUESTIONS.md#recordings-and-audio)

### Segment positions and sample intervals

**POS-01 — Metadata corrections.** After a metadata correction, existing segments and annotations still refer to the same recording. Correcting the recording's start time leaves each segment at the same position in the recording.

**POS-02 — Sample intervals.**

- Applications calculate the sample interval separately for each audio resource.
- If the segment specifies a frequency range, applications determine whether the resource can represent that range.

**POS-03 — Resource and channel selection.** Changing the resource or channel selection leaves the segment and its frequency range unchanged.

[Open question about interval boundaries and rounding](../../QUESTIONS.md#recordings-and-audio)

### Coordinates

Capture **coordinates** describe where the recorder captured the audio.

**LOC-01 — Sources.**

- Coordinates are optional for both recordings and deployments.
- A site needs no coordinates.
- Knowing the site alone gives no basis for assigning coordinates to a deployment or recording.

**LOC-02 — Capture location.** Apply these steps in order.

1. Use the recording's coordinates if supplied.
2. Otherwise, use the linked deployment's coordinates if available.
3. If neither supplies coordinates, the capture coordinates are unknown.

**LOC-03 — Recording and deployment coordinates.**

- For a recording or a deployment, supply `coordinates` as an object with two [decimal strings](#decimal-strings), `latitude` and `longitude`. WGS 84 is implicit.
- Supply latitude and longitude together in WGS 84 decimal degrees.
- Latitude ranges from −90 to +90 degrees inclusive. Longitude ranges from −180 to +180 degrees inclusive.
- Preserve the supplied precision of each value, up to seven decimal places.
- If the location is unknown, omit both values. Do not use substitute coordinates.

### Availability and access

**AV-01 — Recording metadata.** A contributor can share recording metadata from the outset without sharing or referencing any audio resources.

**AV-02 — Unavailable audio.** The recording keeps its identity if all audio resources become unavailable. Derived results can still refer to it and use its metadata.

**AV-03 — Storage and access.**

- Applications manage storage locations and audio availability.
- Governance determines who may share or receive audio or its metadata.

**AV-04 — Resource metadata.** A contributor can share resource metadata without granting access to the audio or disclosing where copies are stored.

**AV-05 — Unrestricted fields.** These fields are unrestricted, as [PERM-08](../../governance-standard/docs/governance.md#permission) describes. All other fields are restricted.

| Object | Unrestricted fields |
| --- | --- |
| Dataset | `id`, `name`, `description` |
| Recording | `id`, `source_dataset_id` |
| Deployment | `id`, `source_dataset_id` |
| Audio resource | `id`, `recording_id`, `sample_rate`, `channel_count` |

Contributors choose a dataset's name and description knowing that they are unrestricted. Any other field can be unrestricted only if applications need it to identify, link or play something, and it reveals nothing about the place, time, people or content. The sample count is restricted because, with the sample rate, it gives the duration.

**AV-06 — Names for permission.** A deployment is part of its source dataset. By default, the agreement that covers the dataset also covers the deployment, as [ENT-01](../../governance-standard/docs/governance.md#entities) describes. An agreement uses these names to [permit viewing](../../governance-standard/docs/governance.md#document-format) of a recording and its deployment. Each name covers only the properties listed.

| Name | Recording | Deployment |
| --- | --- | --- |
| `deployment` | `deployment_id` | `name`, `start_time`, `end_time` |
| `coordinates` | `coordinates` | `coordinates` |

Each other restricted property of a recording has its own name, which is the name of the property. For example, `start_time` covers only the start time of the recording.

- **What `deployment` can reveal** — The name of a deployment can reveal a place, such as "Eagle nest, north ridge". The period can reveal the season of a recording, even to a party that may not view `start_time`. A steward who must protect either one leaves out `deployment`.
- **Locations from a deployment** — [LOC-02](#coordinates) can take the location of a recording from its deployment. An application may tell a party with permission for `coordinates` only that the location came from a deployment. It may not show which deployment.

See [Metadata fields](annotations.md#metadata-fields) for annotations and assessments.

[Open question about metadata retention and access when audio becomes unavailable](../../QUESTIONS.md#recordings-and-audio)

### Annotations

An [annotation](annotations.md#annotations) is a recorded claim about what is in the audio. A [detection](models.md#detection) is an annotation produced by a model run.

**ANN-01 — Shared segments.**

- Several annotations can refer to the same segment.
- Each annotation has its own identity and provenance.

**ANN-02 — Recording references.** An annotation can also refer directly to a recording. A recording-level identification alone does not imply that the sound occurred throughout the recording.

**ANN-03 — Provenance.**

- When known, the provenance identifies the audio resource and channels that the reviewer or model examined.
- If only the recording is known, preserve that link.

**ANN-04 — Boundary corrections.** If a reviewer [corrects the boundaries](annotations.md#corrections-and-retraction), the original annotation still refers to the original segment.

**ANN-05 — Detection clips.** Do not save a separate audio clip just because a model produces a detection.

## Related material

- [Open questions about recordings and audio](../../QUESTIONS.md#recordings-and-audio)
- [Annotations](annotations.md) · [Models and detections](models.md) · [Governance](../../governance-standard/docs/governance.md)
