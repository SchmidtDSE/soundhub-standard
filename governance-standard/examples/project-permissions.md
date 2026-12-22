# Metadata permissions for two projects

This synthetic example tests the current Python package. It sets no requirements. Its agreements use an [earlier form](../docs/governance.md#reference-implementation). The [owl example](owl-correction.md) tests the current specification. The two examples are separate, although they use the same names.

The steward of Dataset A sets terms for two projects. The steward later withdraws and restores permission for Forest Survey. Each change creates a new version of the agreement.

## Parties

Each project is a [group](../docs/governance.md#people-and-groups) and a party with its own identifier, because another partner could also have a project called Forest Survey. Permission goes to the project. The project decides who its members are, so the agreement does not name them. A researcher who joins Forest Survey later has the same permission without a new version.

## Activity

The example uses one activity, [view](../docs/governance.md#activities).

A project that may not view coordinates may not filter by them or see a summary based on them. The results would reveal information about the coordinates.

## Terms

Each permission names Dataset A and lists the metadata it covers. The agreement identifies the version of the [data standard](../../data-standard/README.md) that defines the field names. In that version, the names are `start_time`, `duration_seconds` and `coordinates`. Anything not listed is not permitted. Each version states all the terms, and no version has an expiry date.

| Version | Takes effect in 2026 | Forest Survey may view | Regional Mapping may view |
| --- | --- | --- | --- |
| 1. Initial terms | 1 March | Start times and durations | Start times, durations and coordinates |
| 2. Withdrawal | 1 June | Nothing | Start times, durations and coordinates |
| 3. Restoration | 1 September | Durations | Start times, durations and coordinates |

Each version has its own document: [version 1](project-permissions/version-1.json), [version 2](project-permissions/version-2.json) and [version 3](project-permissions/version-3.json). Dates are in UTC. Addresses that start with `https://example.org/` are placeholders.

| Identifier | Party or entity |
| --- | --- |
| `2f0c6f6a-3f0e-4c55-8a1c-7f3b5e9d1a01` | Steward of Dataset A |
| `b7a1d3c4-91f2-4e0b-a7d8-1c2e3f4a5b01` | Forest Survey |
| `c8b2e4d5-02a3-4f1c-b8e9-2d3f4a5b6c02` | Regional Mapping |
| `8f129c74-2b48-4319-987f-ded7c7b25a42` | Dataset A |

## Expected answers

Any application that evaluates these terms should reach the same answers.

| Question | Answer | Rule |
| --- | --- | --- |
| Under version 1, may Forest Survey view coordinates? | No. The terms give no permission for coordinates. The answer is the same for a recording with no known coordinates. | [PERM-01](../docs/governance.md#permission) |
| Under version 1, may Forest Survey filter recordings by coordinates? | No. The results would reveal information about the coordinates. | [PERM-03](../docs/governance.md#permission) |
| Under version 1, may Forest Survey download durations? | No. The terms permit viewing only. | [ACT-01](../docs/governance.md#activities) |
| Under version 2, may Forest Survey view durations? | No | [WITH-01](../docs/governance.md#withdrawal) |
| After version 2 takes effect, was Forest Survey's use under version 1 permitted? | Yes | [WITH-01](../docs/governance.md#withdrawal) |
| Under version 2, may Regional Mapping still view coordinates? | Yes | [WITH-01](../docs/governance.md#withdrawal) |
| Under version 3, may Forest Survey view start times? | No. The restored permission covers durations only. | [PERM-01](../docs/governance.md#permission), [WITH-02](../docs/governance.md#withdrawal) |
| The steward issues version 2 on 20 May. On 25 May, may Forest Survey view durations? | Yes. Version 1 applies until 1 June. | [AGR-05](../docs/governance.md#agreements-and-versions) |
| On 1 February, may Regional Mapping view durations? | No. No version has taken effect. | [PERM-01](../docs/governance.md#permission), [AGR-05](../docs/governance.md#agreements-and-versions) |
| May a third project view anything? | No. The terms give it no permission. | [PERM-01](../docs/governance.md#permission) |
