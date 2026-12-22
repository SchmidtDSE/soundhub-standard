# Withdrawal

[SoundHub governance standard](../README.md) · Draft, not part of the specification

Review this draft when the rest of the standard is drafted. It sets no requirements. The agreed rules are in the specification, under [Withdrawal](governance.md#withdrawal) and [AGR-05](governance.md#agreements-and-versions).

This file collects every open question about what happens when permission ends.

## Four different events

The word "withdraw" has been used for several events. This file covers the first one.

| Event | What it means | Where it is defined |
| --- | --- | --- |
| **Withdrawal of permission** | A party ends a permission that it gave. | This file, and [WITH-01](governance.md#withdrawal) |
| Withdrawal of a recording or dataset | A steward excludes it from new work in every project. | SoundHub App. The standard does not define it. |
| Scientific retraction | A contributor no longer stands by an assertion. | [RET-01](../../data-standard/docs/annotations.md#retraction) |
| Expiry | A permission reaches its end date. | [Conditions](later-topics.md#conditions) |

## What the agreement should state

Proposed. Each row is a question that an agreement answers before anyone relies on it. If the agreement is silent, the answer is unknown. A party must then resolve it before new use ([PERM-01](governance.md#permission)).

| Affected thing | Question |
| --- | --- |
| Activity in progress | Must it stop, or may it finish? |
| Copies that a recipient holds | May the recipient keep them, or must it delete them? |
| Annotations and detections | May the recipient keep, use and share them? |
| A model trained with the data | May the recipient keep it, run it on new data, train it further or share it? |
| Exports already shared | Must the recipient be told? May it continue to use them? |
| Credit and other obligations | Which ones continue? |

An agreement answers these questions with permissions and duties for kinds of activity, such as keep, delete or run ([obligations](later-topics.md#obligations) and [derived results](later-topics.md#derived-results)). A withdrawal needs no special kind of term.

**Terms used in the [wolf example](../examples/wolf-classifier-draft.md).** After the withdrawal, the lab may keep the model. It may not run the model on new data. These are one community's terms, not a default.

## Open questions

1. **Existing results.** May a new agreement version reduce what a party may do with a result that already exists, such as a model? In the wolf example, it does.
2. **Authority.** Who may withdraw permission, and how does a recipient check that?
3. **Effective time.** The standard lets a withdrawal take effect on a later date. The App design says that access stops immediately when a steward withdraws permission. Do these agree when the date is in the future?
4. **Earlier dates.** May a withdrawal take effect before the date it was issued? WITH-01 says earlier activities stay permitted.
5. **Chains.** If a model was trained with withdrawn data, and a second model was trained from it, how far do the terms reach?
6. **Mixed sources.** What happens to a result that depends on data from two partners when only one withdraws?
7. **Deletion.** If a party requires deletion, may the provenance record remain? What may it still reveal?
8. **Notice.** Who tells known recipients of an export? Unknown recipients cannot be told.
9. **Restoration.** Does restored permission also restore use of a model trained earlier?

Partners and the relevant authorities must review these questions, including Indigenous partners.
