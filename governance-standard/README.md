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

`soundhub-governance-standard` reads governance agreements and reports which metadata a party may use. It supports an earlier version of the draft. See the [differences](docs/governance.md#reference-implementation).

### Example

```python
from datetime import UTC, datetime

from soundhub_governance_standard import VIEW, permitted_fields, read_agreement

versions = [read_agreement(document) for document in documents]
fields = permitted_fields(
    versions,
    party=project,
    activity=VIEW,
    resource=dataset,
    field_definitions=definitions,
    at=datetime.now(UTC),
)
```

`documents` holds the JSON text of every version of one agreement. `field_definitions` identifies the version of the standard or vocabulary that your data uses. An empty result means that the agreement gives no permission.

`read_agreement` raises an error for a document it cannot support. If it rejects any version, do not evaluate the others. The rejected version could withdraw a permission.

The [worked example](examples/project-permissions.md) has three versions of an agreement and the expected answers.

### Limits

- The package rejects any term outside the supported profile, including prohibitions, purposes and expiry dates.
- It evaluates one agreement at a time.
- It cannot check who issued an agreement or whether a later version is missing.
- It lists the permitted fields. Your application must keep filters and summaries from revealing the others.
