# Open questions

These questions guide review of the [draft standards](README.md). They do not set requirements.

## Recordings and audio

Review the [recording definitions](data-standard/docs/recordings.md#recording) against field data. Where would a contributor need more information to identify the recording or interpret a result?

- **Signed zero in coordinates.** Should the data standard preserve the sign of zero, or is preservation of the numerical value and supplied decimal precision sufficient? The reference implementation preserves `-0.00`, while PostgreSQL `NUMERIC` stores it as `0.00`. The archived prototype design accepts this normalisation and preserves decimal precision. This application decision does not settle the portable standard.
- **Field context.** A recorder moves between sites and its clock drifts. What must travel with the recording, what can a deployment log supply later and how should readers handle conflicting evidence?
- **Permission for deployments.** Should the name, link and period of a deployment have separate [names for permission](data-standard/docs/recordings.md#availability-and-access)? For example, a project samples evenly across recorders but must not learn of an eagle nest.
- **Metadata history.** How should we preserve corrections, previous values and reasons for changes, including changes to start time? How should we correct a recording that refers to the wrong source dataset?
- **Uncertainty.** How should we describe uncertainty across metadata, including recording start time?
- **Retention and access.** What metadata may users retain and access when audio becomes unavailable?
- **Duration.** How should we handle differences between reported and measured duration?
- **Audio file locations.** How should one partner tell another where to get the file for an audio resource? The audio resource object has no location, because [moving a file](data-standard/docs/recordings.md#changes-to-a-recording-or-file) does not change the resource, and a contributor can [share its metadata without disclosing where copies are stored](data-standard/docs/recordings.md#availability-and-access). One option is a separate object in an exchange that links the audio resource identifier to a web address or to a path in the package. The sender could omit it when the recipient may not have the audio.
- **Segment exports.** How should we exchange exported clips and trace them to their sources?
- **Channels examined.** How should an annotation or assessment say which channels a person heard or saw? The standard does not say how channels are numbered, such as from 0 or from 1.
- **Sample intervals.** How should applications handle interval boundaries and rounding when converting elapsed time to samples?

## Questions across domains

Suppose a model scores recordings from two partners. One partner later withdraws permission.

- Can a recipient trace each score to the recording, audio resource, channel, samples and model run?
- What history must accompany a result? How should a reader handle gaps in that history?
- Can they distinguish a completed survey with no detections from missing audio or failed processing?
- Could a partner permit review but decline training? How would a second project check the terms before reusing a recording?
- Which terms applied when the model ran? Which results does the withdrawal affect? Check the other partner's score and the model weights that existed before the run.

### Exchange and provenance

- Some systems identify a detection, run or model configuration in their own form, such as a checksum. Should a record preserve that identifier beside its UUID, so that a repeated import finds the same detection?
- How should a sender say that some detections were left out? Without this, a reader [cannot treat a recording with no detections as a result](data-standard/docs/models.md#model-run). A count of detections would answer it, but would also reveal that restricted detections exist.
- Can an independent reader recover both recording identities and source datasets without SoundHub? What happens if a package is incomplete, references an external taxonomy or uses an older version?
- Can the reader recover the original score after a threshold changes? Can they distinguish the detection, the audio heard or seen for context and the later annotations and assessments?
- Can the reader trace a result back to its inputs and an input forward to affected results? When does a standalone reference need to identify its type?
- Can the reader recover the eligible pool, sampling method, exclusions and examples actually used for training? Which annotation revisions were used? Could related examples compromise independent evaluation?
- Can the reader distinguish a [scientific retraction](data-standard/docs/annotations.md#retraction) from a change in permission? What evidence shows whether a withdrawn recording contributed to model weights?

### Governance and partner review

Review the [governance draft](governance-standard/docs/governance.md) with partners and relevant authorities. Can a camera trap project apply the terms with its own data model and accounts?

| No. | Topic | Question for review |
| --- | --- | --- |
| 1 | Authority and stewardship | Who can act for the contributor or change the terms? |
| 2 | Agreements and revisions | Which commitments applied at the time of use? |
| 3 | Consent and purpose | Does permission to review also permit inference or training? |
| 4 | Access and disclosure | Who can see which information, at what precision? |
| 5 | Attribution and obligations | Who receives credit or returned findings? |
| 6 | Derived results | Which terms apply to annotations, detections, reports and models? |
| 7 | Withdrawal and restoration | What may teams retain, reuse or share after a change? |
| 8 | Decisions and audit | Can a reader distinguish what was authorised from what occurred? |
| 9 | Independent exchange | Can another application interpret the terms and explain its decision? |

### ODRL

- **Several receivers.** ODRL says that an agreement has one assigner and one assignee. It also allows some properties to repeat. The [test agreements](governance-standard/tests/owl-correction/) give permission to two groups in one agreement. Does ODRL allow this?

## Publication

- **Permanent web addresses.** Which permanent address should identify each standard, its versions, each group of [compatible versions](data-standard/README.md#compatible-versions) and the governance profile? Agreements contain these addresses and cannot change after a party issues them. Choose the addresses before anyone stores a real agreement. An address should redirect to the files wherever they are stored.
- **Separate repositories.** Should each standard have its own repository? Review this when partners start a formal review of the governance standard, or when a team wants to use only one standard. Separate repositories would let each standard have its own reviewers, permissions, licence and release schedule. For now the two standards change together. Choose the permanent addresses before any move, because the test agreements point to a path in this repository.
