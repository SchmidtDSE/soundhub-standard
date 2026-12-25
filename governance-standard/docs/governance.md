# Governance

[SoundHub governance standard](../README.md) · Draft for partner review

The governance standard defines how parties describe and exchange the terms that govern entities and their use. Partners can use it independently of the data standard. It describes agreements with ODRL and activities with PROV. See [how they fit together](../README.md#built-on-prov-and-odrl). Partner agreement remains open.

Only the [Decision notes](#decision-notes) section records draft decisions. The overview, review guidance, examples and open questions set no requirements.

**For reviewers** — Check which activities the terms permit and what changes when a party withdraws permission. Cite the rule identifier or definition when you report a disagreement.

[Conceptual model](#conceptual-model) · [Decision notes](#decision-notes) · [Not yet covered](#not-yet-covered) · [Related material](#related-material)

## Conceptual model

The diagram and table summarise how agreements, entities and terms relate. The dashed arrow shows an optional link.

```mermaid
flowchart TD
    P[Party] -.->|may recognise or establish| A[Governance agreement]
    A -->|covers| R[Entity or collection]
    T[Governance term] -->|belongs to| A
    C[Condition] -->|specifies when a term applies| T
    T -->|permits| U[Activity]
```

| Review question | Where to find the rule |
| --- | --- |
| What does an agreement cover? | [Entities](#entities) |
| Who can receive permission or make a decision? | [People and groups](#people-and-groups) |
| What can a permission be for? | [Activities](#activities) |
| Which version of an agreement applies? | [Agreements and versions](#agreements-and-versions) |
| When may a party proceed? | [Permission](#permission) |
| What changes when permission ends? | [Withdrawal](#withdrawal) |
| What does a record of past activities show? | [Provenance](#provenance) |
| How is an agreement written down? | [Document format](#document-format) |

## Decision notes

### Purpose

The governance standard helps people, communities and organisations preserve their governance arrangements throughout the life of the data. It lets them exchange the information they need to exercise their rights and authority, understand their responsibilities and fulfil their commitments.

The standard supports Indigenous data sovereignty and the CARE Principles for Indigenous Data Governance. It also supports arrangements such as data sharing agreements between the US Forest Service and California State Parks.

### Entities

An **entity** is a thing with some fixed aspects, such as a dataset or an audio file. Governance terms can apply to any entity. An agreement can cover one entity or a collection, such as all recordings from a survey or all images from a camera trap project. Each project decides how to identify and organise its entities. The governance standard does not prescribe entity types.

**ENT-01 — Constituent parts.** By default, an entity's governance agreement covers its constituent parts. A part can have its own agreement. A use of the part is then permitted only when both agreements permit it. The part's agreement can narrow what the original agreement permits, but cannot widen it. An agreement about who may set terms does not count as one of the two.

**ENT-02 — Representations.** An entity represents another when it contains the complete content of the other in a particular form, such as a file format. By default, an agreement that covers an entity also covers what represents it. For example, an agreement for a dataset covers its recordings and the audio files that represent them. An extract represents only the part that it covers. The term is `https://example.org/soundhub/represents`. It is a kind of `prov:alternateOf`.

**ENT-03 — Annotations and assessments.** Annotations of a recording, including detections, and assessments of them are parts of that recording. By default, the agreement that covers the recording also covers them. They can have their own agreement, as [ENT-01](#entities) describes for any part. A model trained with a recording, or a report that uses it, is not part of it.

**ENT-04 — Terms for derived entities.** The source agreement specifies which of its terms extend to derived entities. Derivation alone does not make every source term apply. The [document format](#document-format) cannot express these terms yet. Until it can, an agreement gives no permission for derived entities. [PERM-03](#permission) still applies to any metadata field that a derived entity reveals. Parts of the dataset, including annotations and assessments, are not derived entities in this sense. The dataset's agreement covers them by default.

### People and groups

A **party** is a person, organisation, community or other group involved in a governance arrangement. A party can hold rights, authority or responsibilities without participating in an agreement. Software cannot be a party.

In [PROV](https://www.w3.org/TR/prov-o/), an agent is someone or something with responsibility for an activity.

**PARTY-01 — Identity.** A party needs a distinct identity only when a decision or relationship depends on it. A name may suffice for credit. Matching names alone do not establish identity.

**PARTY-02 — Kinds of agent.** The standard defines two kinds of agent so far.

| Agent | PROV class | Meaning |
| --- | --- | --- |
| Person | `prov:Person` | An individual human. |
| Group | A kind of `prov:Agent` | People who act together, such as a project, community, agency or lab. A group can receive permission as one party. |

A party is not another kind of agent. A person or group is a party when it is involved in a governance arrangement.

**PARTY-03 — Accounts.** An account identifies a person within one application. The person is the agent, not the account. One person can have accounts in several applications.

**PARTY-04 — Acting for a group.** A person can act for themselves or on behalf of a group. When they act for a group, only that group's permissions apply. Permissions from their other groups do not carry over.

When known, provenance identifies the group that the person acted for, using `prov:qualifiedDelegation`. Membership alone does not establish [authority](#rights-and-responsibilities).

#### Rights and responsibilities

| Concept | Meaning |
| --- | --- |
| Ownership | Who owns an entity under the applicable governance arrangements. The standard does not prescribe which rights ownership confers. |
| Authority | The right to make decisions about an entity within a particular scope. A party can hold authority without owning the entity. |
| Responsibility | What a party is accountable for in relation to an entity or its use. |
| Stewardship | Responsibility for the care and management of an entity. Stewardship alone does not establish authority. |
| Attribution | Who receives credit for a contribution and what they contributed. Credit alone establishes neither ownership nor authority. |

### Activities

**ACT-01 — Shared vocabulary.** An extension of [W3C PROV](https://www.w3.org/TR/prov-o/) will define a shared vocabulary of activities. Governance uses this vocabulary to describe which activities are permitted. Provenance uses it to describe which activities occurred. Some activities only use an entity, such as listening. Others produce a new result, such as running a model.

The vocabulary defines these activities so far:

| Activity | Identifier | Meaning | What permission covers |
| --- | --- | --- | --- |
| View | `https://example.org/soundhub/view` | A person reads an entity's metadata. | The listed metadata fields, including when they are sorted, filtered or summarised. |
| Listen | `https://example.org/soundhub/listen` | A person hears an entity's audio, or sees a picture of its sound, such as a spectrogram. | The audio, and what it reveals under [PERM-04](#permission). |
| Annotate | `https://example.org/soundhub/annotate` | A person records an [annotation or an assessment](../../data-standard/docs/annotations.md#annotations). | Adding annotations and assessments, including [corrections](../../data-standard/docs/annotations.md#corrections-and-retraction). |
| Retract | `https://example.org/soundhub/retract` | A contributor records that they no longer stand by their own annotation or assessment. See [RET-01](../../data-standard/docs/annotations.md#retraction). | Needs no permission. See [PERM-06](#permission). |

Each permission applies to members of the receiving party, inside an application that applies the terms. No permission includes another. For example, permission to annotate does not include permission to listen or to view. None includes downloading, sharing outside the party or training a model.

A model run can also produce an annotation, called a detection. That is part of running the model. It is not annotating.

The `action` in an agreement points to view, listen or annotate. Each of these identifiers is both a subclass of `prov:Activity` and an instance of `odrl:Action`. This is deliberate, and OWL 2 allows it. ODRL requires each new action to name a broader action with `includedIn`. For these activities, it is `odrl:use`. Retract is only a subclass of `prov:Activity`, because no agreement gives permission for it.

An activity can occur without permission, so its meaning does not include the limits of a permission. All terms that SoundHub defines share one address, `https://example.org/soundhub/`, which is a placeholder.

**ACT-02 — Separate activities.** Two activities have separate terms only when a party needs to permit one without the other, or when a reader cannot tell them apart from what they used and produced.

### Agreements and versions

A **governance agreement** describes the rights, authority, responsibilities and commitments that one or more parties recognise or establish in relation to entities and their use.

A **governance term** specifies what a party may do. In this draft, every term is a permission. Each term belongs to a governance agreement.

A **condition** specifies when a permission applies. The draft can express only when a version takes effect. See [PERM-02](#permission) for other conditions.

**AGR-01 — Establishing an agreement.** A single party can establish an agreement, including a public licence. Publication alone does not establish acceptance. The [document format](#document-format) cannot express a public licence yet, because each permission names the party that receives it.

**AGR-02 — Form and consent.** The parties decide how they agree, how they obtain consent and how they document both. The standard requires neither a signed document nor a separate consent record.

**AGR-03 — Identity and changes.**

- Each governance agreement has its own identity.
- Each version is immutable.
- A change to the terms creates a new version of the same agreement.
- Agreement versions are independent of versions of the governance standard.

**AGR-04 — Dates.** Each version states when it was issued, which is when a party issued this version of the document. It also states when its terms take effect, if known. For example, an old letter may have no date. If the effective date is unknown, leave it out. If the parties agree only a date, use the start of that day in the time zone that they agree.

**AGR-05 — Version in effect.**

- Each version states all the terms of the agreement. It replaces the whole of the previous version.
- A new version cancels any earlier version that has not yet taken effect. A cancelled version never applies.
- At any time, the most recently issued version that has taken effect applies. A version never applies before it was issued.
- If the effective date of a version is unknown, an application cannot tell whether that version applies. The agreement then gives no permission until a later version takes effect.

### Permission

**PERM-01 — Establishing permission.** A party may proceed only when the applicable governance terms establish permission for the proposed use. Anything that the terms do not permit is not permitted. An agreement contains no prohibitions. To rule out a use, it leaves out the permission. If the available information is insufficient, the party must resolve the uncertainty before proceeding.

**PERM-02 — Conditions that cannot be expressed.** If the standard cannot express a condition on a permission, the agreement leaves out that permission. A reader can therefore rely on each permission as written.

**PERM-03 — Revealing a metadata field.** An activity may reveal a restricted metadata field to a party only when that party has permission to view the field. This applies wherever the value occurs, including in file headers, search results, summaries and derived products. A refusal is the same whether or not the value or the audio exists, so that it does not reveal this.

**PERM-04 — Information in audio.** Permission to listen covers everything that can be heard in the audio or seen in a picture of its sound, and the length of the audio, even when the party may not view the same information as metadata. This is the only exception to PERM-03. It does not cover the file header.

**PERM-05 — Location information.** When known, preserve the distinction between an unknown location, a location that a party withheld and a location shared at reduced precision.

**PERM-06 — Retracting.** A contributor can always retract their own annotation or assessment, even after a party withdraws permission to annotate. Retracting is the only activity that needs no permission. It gives no permission to view, listen or annotate. Replacing it is a correction and needs permission to annotate.

**PERM-07 — Compliance.** Governance terms remain in effect even when an application cannot evaluate them, verify compliance or enforce them. Parties remain responsible for complying with the terms that apply to them.

**PERM-08 — Unrestricted fields.** Every metadata field is restricted unless the standard that defines it marks it as unrestricted. Any permission for an entity also lets the party see the entity's unrestricted fields. A party with no permission may not see them. A party may keep an identifier that it received while it had permission, so that its own records still make sense. An agreement does not need to list them. The definitions that the agreement names decide which fields are unrestricted.

### Withdrawal

**WITH-01 — Withdrawal.**

- A withdrawal creates a new version of the agreement. That version no longer gives the withdrawn permission.
- Withdrawal ends the specified permission when the withdrawal takes effect.
- It does not change whether earlier activities were permitted.
- The applicable governance terms determine what happens to existing copies and derived entities. The [document format](#document-format) cannot express this yet. The parties must settle it between themselves.

**WITH-02 — Restoration.** A new agreement version can restore permission under the same or revised terms. Restoration does not permit activities during the gap in permission.

**WITH-03 — Scientific retraction.** Withdrawal and [scientific retraction](../../data-standard/docs/annotations.md#retraction) are independent. Withdrawing permission to use a recording does not retract a finding about it.

### Provenance

Provenance describes what happened, using these relations from [PROV](https://www.w3.org/TR/prov-o/) and SoundHub:

| From | Relation | To | Source |
| --- | --- | --- | --- |
| Activity | `used` | Entity | PROV |
| Entity | `wasGeneratedBy` | Activity | PROV |
| Entity | `wasDerivedFrom` | Entity | PROV |
| Activity | `wasAssociatedWith` | Agent | PROV |
| Agent | `qualifiedDelegation`, for a named activity | Agent, such as a group | PROV |
| Use of an entity by an activity | `hadRole` | Role, such as training example | PROV |
| Use of an entity by an activity | `governedBy` | Agreement version | SoundHub |
| Entity | `isPartOf` | Entity | SoundHub |
| Entity | `represents` | Entity | SoundHub |

**TRACE-01 — Limits of provenance.** An agreement states what the parties agreed. Provenance records only what an application observed or what someone reported. An export is the last activity that the exporting application observes. Later use is unknown unless someone reports it. The standard does not track benefits or decisions that follow from an export.

**TRACE-02 — Role of each input.** When an activity can use entities for different purposes, provenance states the role of each one, such as training example, evaluation example or inference input. Scoring a recording with a model does not make the model depend on the recording.

**TRACE-03 — Exact derivation.** `wasDerivedFrom` links each result to the inputs that contributed to it. Two recordings scored in one run do not depend on each other, and neither do their results.

**TRACE-04 — Agreement in effect.**

- For each entity used in an activity, `governedBy` identifies the agreement version that applied at the time, when known.
- It belongs to the use of that entity (`prov:Usage`), not to the whole activity.
- It does not state that the version permitted the use. The standard does not require a separate record of the decision to permit each activity.
- Later changes to the agreement leave the reference unchanged.

For example, Jordan listens to a recording for Forest Survey, under version 1 of the agreement. In Turtle, a text format for PROV:

```turtle
:playback a shb:listen ;
    prov:startedAtTime "2026-05-10T09:00:00Z"^^xsd:dateTime ;
    prov:wasAssociatedWith :jordan ;
    prov:used :A1-file ;
    prov:qualifiedUsage [ a prov:Usage ; prov:entity :A1-file ; shb:governedBy terms:1 ] .
:jordan prov:qualifiedDelegation
    [ a prov:Delegation ; prov:agent :forest-survey ; prov:hadActivity :playback ] .
```

### Document format

**DOC-01 — Scope.** The standard defines governance terms that independent applications can evaluate automatically and consistently. Partners can use these terms to establish new agreements or describe existing ones. Provisions that the standard cannot express fall outside its scope.

**DOC-02 — ODRL profile.** Governance agreements use a small profile of the [W3C Open Digital Rights Language (ODRL) 2.2](https://www.w3.org/TR/odrl-model/). The profile uses a few ODRL terms and adds the terms that ODRL lacks. The activities come from the [shared vocabulary](#activities). There is one known departure from ODRL. ODRL requires each agreement to contain at least one rule. Here, a version with an empty list of permissions gives no permission. This lets a party withdraw the last permission.

**DOC-03 — Unsupported terms.** An application must reject an agreement that contains a term outside the profile. It must not ignore the term.

**DOC-04 — Metadata fields.** A permission to view lists the metadata fields it covers. The agreement identifies the published standard or vocabulary that defines the field names. It need not be the SoundHub data standard.

- The identifier can cover several compatible versions, such as every version 1 of a standard. Permission to view then continues across those versions.
- Versions are compatible only if an existing agreement would not reveal a new kind of information under the later one. Each field name keeps its meaning and covers nothing more. No restricted field becomes unrestricted. A new field is restricted.
- The standard that defines the names decides which versions are compatible. It gives each group of compatible versions its own identifier.
- If the identifiers differ, the agreement gives no permission to view, even when the names match. A steward can issue a new version of the agreement that names the later definitions.

**DOC-05 — Agreement document.** One JSON document describes one version of an agreement.

| Name | Source | Meaning |
| --- | --- | --- |
| `@context` | JSON-LD | The two addresses that define the names in the document, for ODRL and the profile. |
| `@type` | ODRL | Always `Agreement`. |
| `uid` | ODRL | The identifier of this version. No other version has the same identifier. |
| `isVersionOf` | Profile | The identifier of the agreement. It is the same in every version. The term is a kind of `prov:specializationOf`. |
| `profile` | ODRL | The version of the SoundHub profile that the agreement uses. |
| `issued` | Profile | When the party issued this version, with the date, the time to the second, with up to six decimal places, and the UTC offset, such as `2026-02-20T00:00:00Z`. |
| `effective` | Profile | When this version takes effect, in the same form as `issued`. Leave it out if it is unknown. |
| `fieldDefinitions` | Profile | The identifier of the definitions of the field names. It names one version, or a group of compatible versions. See DOC-04. |
| `permission` | ODRL | The permissions that this version gives. |
| `assigner` | ODRL | The party that gives the permission. |
| `assignee` | ODRL | The party that receives the permission. |
| `target` | ODRL | The entity that the permission covers. |
| `action` | ODRL | The permitted activity, from the [shared vocabulary](#activities). To view, its `refinement` lists the fields the activity covers, using the profile term `metadataField`. To listen or annotate, it has no `refinement`. |

Every name in the table is required, except `effective`.

#### Reference implementation

The [Python package](../README.md) is `soundhub-governance-standard`. Its import name is `soundhub_governance_standard`. It reads the documents that [DOC-05](#document-format) describes and accepts only the profile `https://example.org/governance/0.1.0.dev2`. It finds the version in effect, the metadata fields that a party may view and whether a party may listen or annotate. The permanent web address of the profile remains open.

The application must do the rest:

- Work out which agreement covers an entity ([ENT-01 to ENT-03](#entities)). The package compares only the identifier of the `target`.
- Supply the identifier of the definitions that its data uses ([DOC-04](#document-format)). The package checks only that it equals `fieldDefinitions`. It does not decide which versions are compatible.
- Apply the unrestricted fields ([PERM-08](#permission)). The package does not know which fields are unrestricted.
- Decide whether a person contributed the annotation or assessment that they want to retract ([PERM-06](#permission)).

The package rejects two versions with the same `issued` time, because their order is unknown.

**DOC-06 — Published specification.**

- Each published version of the governance standard will include a reference implementation for evaluating governance terms.
- Applications can use it or implement the specification independently.
- If the reference implementation and the published specification disagree, the specification takes precedence.

## Not yet covered

These topics are part of the intended standard. This draft leaves them out until a real case needs them. An agreement cannot express them yet. If a permission depends on one of them, the agreement leaves out that permission ([PERM-02](#permission)).

| Topic | Draft |
| --- | --- |
| Public licences, which give permission to anyone. This is a priority. | [Public licences](later-topics.md#public-licences) |
| Narrower kinds of activity, such as fine-tuning, and activities for models | [Kinds of activity](later-topics.md#kinds-of-activity) |
| Versions of datasets and groups | [Versions](later-topics.md#versions-of-entities-and-groups) |
| Who may set terms, and how a party delegates that authority | [Authority](later-topics.md#authority) |
| Purposes, required decisions, expiry dates and locations at reduced precision | [Conditions](later-topics.md#conditions) |
| Obligations, such as giving credit, returning results and sharing benefits | [Obligations](later-topics.md#obligations) |
| Terms for models and other derived results | [Derived results](later-topics.md#derived-results) |
| Export, onward sharing and reports of later use | [Export](later-topics.md#export) |
| Copies and results that remain after a withdrawal | [After a withdrawal](later-topics.md#after-a-withdrawal) |

## Related material

- [Four versions of one agreement](../tests/owl-correction/), and the [answers](../tests/test_owl_correction.py) that the package must give
- [Later topics](later-topics.md), which are drafts outside this specification
- [Open questions across domains](../../QUESTIONS.md#questions-across-domains)
