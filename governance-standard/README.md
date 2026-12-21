# SoundHub governance standard

`soundhub-governance-standard` reads governance agreements and reports which metadata a party may use. The [specification](docs/governance.md) defines the rules and the form of an agreement. It is a draft for partner review.

## Example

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

## Limits

- The package rejects any term outside the supported subset, including prohibitions, purposes and expiry dates.
- It evaluates one agreement at a time.
- It cannot check who issued an agreement or whether a later version is missing.
- It lists the permitted fields. Your application must keep filters and summaries from revealing the others.
