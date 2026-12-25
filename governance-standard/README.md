# SoundHub governance standard

The governance standard describes who may do what with data, and what was done with it. The [specification](docs/governance.md) defines the rules and the form of an agreement. It is a draft for partner review.

## Built on PROV and ODRL

The standard builds on two existing standards from the World Wide Web Consortium (W3C), which also publishes the standards for web pages. You do not need to know either one to read the specification.

**[PROV](https://www.w3.org/TR/prov-o/) describes what happened.** The name is short for provenance, the history of a thing. PROV describes that history with three ideas:

- An **entity** is a thing, such as a recording.
- An **activity** is something that happens and uses or produces entities, such as listening.
- An **agent** is responsible for an activity, such as a person or a group.

**[ODRL](https://www.w3.org/TR/odrl-model/) describes what is permitted.** The name is short for Open Digital Rights Language. In ODRL, an agreement contains permissions. Each permission says who gives it, who receives it, what they may do and to which thing.

### How they fit together

A permission refers to the same kinds of things that PROV records. For example, a steward lets Forest Survey listen to Dataset A. Jordan, a member, later listens to one of its recordings.

| | What is permitted (ODRL) | What happened (PROV) |
| --- | --- | --- |
| **Who** | Forest Survey (`assignee`) | Jordan, on behalf of Forest Survey (agent) |
| **Does what** | Listen (`action`) | Jordan listened on 10 May (activity) |
| **To what** | Dataset A (`target`) | An audio file for a recording in Dataset A (entity) |

Both sides use the same terms, so a reader can compare what happened with what was permitted.

### What SoundHub adds

PROV and ODRL are general. They do not define listening to a recording, or permission to see some metadata fields and not others. SoundHub adds only what they lack:

| Standard | What SoundHub adds |
| --- | --- |
| PROV | [Four activities](docs/governance.md#activities): view, listen, annotate and retract. One [kind of agent](docs/governance.md#people-and-groups): group. PROV already defines a person. |
| ODRL | A small [profile](docs/governance.md#document-format), which is ODRL's own way to adapt it for a community. It uses a few ODRL terms and adds others, such as a list of metadata fields. |

## Python package

`soundhub-governance-standard` reads governance agreements. It reports which metadata fields a party may view, and whether a party may listen to audio or annotate it. See [what it leaves to your application](docs/governance.md#reference-implementation).

### Example

```python
from datetime import UTC, datetime

from soundhub_governance_standard import LISTEN, is_permitted, permitted_fields, read_agreement

versions = [read_agreement(document) for document in documents]
now = datetime.now(UTC)
fields = permitted_fields(
    versions,
    party=project,
    entity=dataset,
    field_definitions=definitions,
    at=now,
)
may_listen = is_permitted(versions, party=project, activity=LISTEN, entity=dataset, at=now)
```

`documents` holds the JSON text of every version of one agreement. `field_definitions` identifies the [definitions of the field names](docs/governance.md#document-format) that your data uses. It can cover several compatible versions. An empty result means that the agreement gives no permission to view those fields. The party may still have permission to listen or annotate.

Use `ANNOTATE` in place of `LISTEN` to ask about annotating. `is_permitted` raises an error for viewing, because that depends on the field. It also raises an error for retracting, because an agreement does not decide that. Only the person who contributed an annotation or assessment [may retract it](docs/governance.md#permission), and your application must check who that is.

`version_in_effect(versions, at)` returns the version that applies at a given time, or `None`.

`read_agreement` raises an error for a document it cannot support. If it rejects any version, do not evaluate the others. The rejected version could withdraw a permission.

The [test documents](tests/owl-correction/) are four versions of one agreement, which start with a [first version](tests/owl-correction/version-1.json). The [tests](tests/test_owl_correction.py) give the expected answers.

### Limits

- The package rejects any term outside the supported profile, including prohibitions, purposes and expiry dates.
- It evaluates one agreement at a time.
- It cannot check who issued an agreement or whether a later version is missing.
- It lists the fields that the agreement permits. It does not add the [unrestricted fields](docs/governance.md#permission). Your application must keep filters and summaries from revealing the others.
