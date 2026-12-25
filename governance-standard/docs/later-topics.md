# Later topics

[SoundHub governance standard](../README.md) · Draft, not part of the specification

This draft collects ideas that the [specification](governance.md) does not cover yet. They set no requirements. A topic moves into the specification when a real case needs it. Partners have not reviewed any of it.

Each topic separates draft decisions, which are agreed as a direction, from proposed wording, which is not agreed.

[Public licences](#public-licences) · [Kinds of activity](#kinds-of-activity) · [Versions of entities and groups](#versions-of-entities-and-groups) · [Authority](#authority) · [Conditions](#conditions) · [Obligations](#obligations) · [Derived results](#derived-results) · [Export](#export) · [After a withdrawal](#after-a-withdrawal)

## Public licences

**Draft decision** — The standard will support public licences soon. A single party can already establish one ([AGR-01](governance.md#agreements-and-versions)). The document format cannot express it, because each permission names the party that receives it.

For example, a steward wants to let anyone listen to a dataset but let only one group view its coordinates.

**Open questions**

- How does a permission say that anyone may receive it? An ODRL offer can reach a wide audience without naming a receiver, but ODRL says that an offer does not grant permission.
- Does a public permission also cover a person who acts for a group? [PARTY-04](governance.md#people-and-groups) says that only that group's permissions apply.
- Can one agreement give some permissions to anyone and others to named groups?
- How does an agreement refer to an existing licence, such as Creative Commons?

## Kinds of activity

The specification defines [four activities](governance.md#activities). More will follow, and some will be narrower kinds of others.

**Draft decision** — Permission follows the hierarchy. Permission to train covers fine-tuning. Permission to fine-tune does not cover other training.

**Proposed**

- Each new kind of entity, activity or agent names its parent. The parent is a PROV class or an existing SoundHub kind. A reader that does not know the new kind can use the parent.
- Each new kind has a definition and an example. [ACT-02](governance.md#activities) states when to add a kind of activity.
- Kinds of activity follow one hierarchy. If fine-tuning is a kind of training in PROV, ODRL also includes it in training. In ODRL, each kind names its broader kind with `includedIn`. At the top, that is `odrl:use`.
- Before a party agrees to a permission, an application shows every kind of activity that it includes.
- An agreement identifies the version of the vocabulary that it uses. A kind added later does not change what the agreement permits.

**Open problem** — Suppose fine-tuning becomes its own kind after a party agrees to permit training. The last proposal could then remove a permission that the party already gave.

### First list of activities

Agreed as a starting point. Partners, including Indigenous partners, should help define the final list. The names are placeholders.

| Broad kind | Narrower kinds | Meaning |
| --- | --- | --- |
| Infer | Embed | Run a model |
| Train | Fine-tune, calibrate | Change a model by using data |
| Evaluate | | Test a model without changing it. It is not a kind of training. |
| Share | Export, publish | Make something available outside the party |
| Add data | | Add recordings or other data |
| Keep | | Continue to hold a copy or a result |
| Delete | | Remove a copy or a result |
| Set terms | Give permission, withdraw | Change an agreement |
| Return results | | Give results to a named party |

### Other fields of research

An extension defines its own kinds of entity, activity and agent. The bioacoustic extension adds datasets, recordings and audio files. A camera trap project could add images and use the same standard.

**Draft decision** — Each extension states which of its entities are parts of others and which represent others.

## Versions of entities and groups

**Draft decisions**

- An entity that can change has a lasting identity and fixed versions. Each completed change creates a new version, linked to the lasting entity with `isVersionOf`. One upload of many recordings to a dataset is one change.
- Provenance refers to the version used, when known.
- Each kind of entity states which changes create a version. Some kinds never change, such as an audio file.
- By default, terms that cover an entity also cover its versions. An agreement can cover one version only.
- A group has versions, and a change of members creates a new one. When known, provenance identifies the version of the group that a person acted for. A version uses `hadMember` to list its members.

With the time of the activity, the version of the group lets a reader check two things:

- whether the person was a member at the time
- which permissions the group had at the time, from the agreement versions then in effect

The second check does not rely on `governedBy`, so it can confirm that `governedBy` names the right version. Permissions stay in agreements. A change of permission creates a new agreement version, not a new version of the group. An export can identify the version of the group without listing its members.

## Authority

**Draft decisions**

- An agreement can state who may set the terms for an entity. Setting terms is an activity, so the same rules for permission and provenance apply to it.
- When known, each agreement version uses `authorityFrom` to identify the agreement or claim that gave its issuer this authority.
- A party holds authority in one of two ways: it claims the authority, or a party that holds it delegates it. Every chain of authority starts with a claim.
- The claimant states the reason in their own words. Ownership is the most common reason, but it is not required.
- A recorded claim does not prove the authority. When claims conflict, provenance keeps each one, and the parties resolve the conflict.
- Delegation occurs when a party grants another party authority to make specified decisions on its behalf. A party can delegate only authority it holds. Delegation does not transfer ownership.
- To set terms for a group, two things must hold: the group has the authority, and it has allowed the person to use it.

**Proposed** — An agreement version is an entity. A change to the terms is an activity that produces a new version. `wasRevisionOf` links that version to the previous one.

**Open problem** — A steward can get authority in two ways: from permission to set terms, or by acting for a community. Choose one. It then becomes clear whether the `assigner` is the community or the steward.

## Conditions

**Draft decisions**

- A permission can be limited by purpose, location precision and dates. An agreement contains no plain-text terms.
- **Purposes.** The parties define the purposes in the agreement. The standard does not prescribe a vocabulary of purposes.
- **Declared purpose.** When an agreement limits an activity to a purpose, provenance records the purpose that the responsible agent declared, using `hasPurpose`. An application can evaluate the declared purpose without verifying it. The declaration does not prove that the activity served that purpose.
- **Decisions by parties.** A term can require a decision by a person, organisation or community.
- **Expiry dates.** An agreement version can specify when its terms expire. An expiry date is optional. If the date is unknown, leave it unknown. When the version in effect expires, its permissions end. An earlier version does not apply again. An agreement can also describe how long each party's consent lasts.
- **Outcomes.** An application can reach three conclusions about a condition.

| Outcome | What the available information establishes |
| --- | --- |
| Satisfied | The condition holds. |
| Not satisfied | The condition does not hold. |
| Unknown | There is too little information to tell whether the condition holds. |

## Obligations

An **obligation** is something that a party must do. ODRL calls it a duty.

**Draft decisions**

- An agreement can require parties to report uses, return results, acknowledge contributions and share benefits. The parties determine what benefits they expect and how to fulfil these obligations.
- Each obligation is a duty for a kind of activity.

| What the parties want | Term |
| --- | --- |
| Return the results | A duty to return results, to a named party |
| Give credit | A duty to attribute, to a named party |
| Ask before publishing | A duty to obtain consent before publishing |

- An obligation can continue after permission expires, a party withdraws permission or a group ends. The applicable governance terms determine when the obligation ends.
- Producing results alone does not establish that the intended recipient received them.
- A duty can apply even when nobody can observe whether it was met. The answer is then unknown.
- When a part has its own agreement, the obligations of both agreements apply.

**Open problems**

- A duty inside a permission disappears when a new version removes the permission. The obligation should be able to continue.
- ODRL treats a duty inside a permission as a precondition. If nobody can tell whether the duty was met, [PERM-01](governance.md#permission) stops the use.

ODRL also allows a duty that stands beside the permissions. This may solve both problems.

## Derived results

**Draft decision** — A permission can cover the results of a kind of activity that used an entity, such as models trained with a dataset. It then covers results that do not exist yet. Provenance shows which results it covers. A result is covered when that kind of activity generated it and it derives from the entity, its versions or its parts. The agreement describes the group of results with `resultOf` for the kind of activity and `madeWith` for the entity.

**Open problem** — If a model is trained with a dataset and a second model is trained from the first, does the permission cover the second?

## Export

**Draft decisions**

- **Permission.** Permission to use an entity does not by itself grant permission to export it. The applicable governance terms continue to apply after export.
- **Contents.** An export under the governance standard includes the applicable terms and identifies the entities they govern. It identifies the version of each standard used.
- **Independent reading.** Recipients must be able to interpret the governance information using only the export and the published standards. When partners use both standards, this also applies to the data.
- **Later changes.** The export alone cannot establish whether the terms have changed since export.
- **Confirmation.** An agreement can specify when and how a recipient must confirm that permission remains current.
- **Onward sharing.** When the terms permit onward sharing, a recipient can grant only permissions it holds and may pass on.
- **Reports of use.** Agreements can require recipients to record and report how they use entities. The standards define how to describe and exchange that history. Applications track activities. They can trace results back to their sources and sources forward to the results they helped produce.

### The stamp

**Proposed** — A stamp is a portable record of how one result, or one batch of results, was produced. It travels with an export. A recipient can trace the result back to its sources without access to the application that made it.

| A stamp contains | Why |
| --- | --- |
| The identifier and version of the result | Shows what the stamp describes |
| The activity that produced it, with the time, the responsible agents and the software or model version | Shows how it was made |
| Each source, with its role and the agreement version that governed its use | Shows what it depends on and under which terms |
| The credit that the terms require | Lets the recipient give credit |
| Who issued the terms and where to check for changes | Lets the recipient check whether the terms are current |
| Any source that is unknown or withheld | Shows that the history is incomplete |

- A stamp is a copy of part of the provenance record. It adds no facts of its own.
- A stamp does not change after it is issued. It cannot show whether the terms changed later.
- A stamp follows a result back to its sources. It does not list what others made from the result.
- A stamp is a `prov:Bundle`, which is a kind of entity. An agreement can therefore cover it. This matters when a list of sources would reveal something sensitive.
- Work outside the application can cite the stamp. This lets someone report later use and connect it to the earlier history.

The file format is open.

## After a withdrawal

What happens to copies and results when permission ends. The agreed rules are in the specification, under [Withdrawal](governance.md#withdrawal) and [AGR-05](governance.md#agreements-and-versions).

### Four different events

The word "withdraw" has been used for several events. This section covers the first one.

| Event | What it means | Where it is defined |
| --- | --- | --- |
| **Withdrawal of permission** | A party ends a permission that it gave. | This section, and [WITH-01](governance.md#withdrawal) |
| Withdrawal of a recording or dataset | A steward excludes it from new work in every project. | SoundHub App. The standard does not define it. |
| Scientific retraction | A contributor no longer stands by an annotation or assessment. | [RET-01](../../data-standard/docs/annotations.md#retraction) |
| Expiry | A permission reaches its end date. | [Conditions](#conditions) |

### What the agreement should state

Proposed. Each row is a question that an agreement answers before anyone relies on it. If the agreement is silent, the answer is unknown. A party must then resolve it before new use ([PERM-01](governance.md#permission)).

| Affected thing | Question |
| --- | --- |
| Activity in progress | Must it stop, or may it finish? |
| Copies that a recipient holds | May the recipient keep them, or must it delete them? |
| Annotations, including detections, and assessments | May the recipient keep, use and share them? |
| A model trained with the data | May the recipient keep it, run it on new data, train it further or share it? |
| Exports already shared | Must the recipient be told? May it continue to use them? |
| Credit and other obligations | Which ones continue? |

An agreement answers these questions with permissions and duties for kinds of activity, such as keep, delete or run ([obligations](#obligations) and [derived results](#derived-results)). A withdrawal needs no special kind of term.

### Open questions

1. **Existing results.** May a new agreement version reduce what a party may do with a result that already exists, such as a model? For example, a community lets a lab keep a model trained with its recordings, but no longer run it.
2. **Authority.** Who may withdraw permission, and how does a recipient check that?
3. **Effective time.** The standard lets a withdrawal take effect on a later date. The App design says that access stops immediately when a steward withdraws permission. Do these agree when the date is in the future?
4. **Chains.** If a model was trained with withdrawn data, and a second model was trained from it, how far do the terms reach?
5. **Mixed sources.** What happens to a result that depends on data from two partners when only one withdraws?
6. **Deletion.** If a party requires deletion, may the provenance record remain? What may it still reveal?
7. **Notice.** Who tells known recipients of an export? Unknown recipients cannot be told.
8. **Restoration.** Does restored permission also restore use of a model trained earlier?

Partners and the relevant authorities must review these questions, including Indigenous partners.
