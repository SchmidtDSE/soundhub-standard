# SoundHub data standard

`soundhub-data-standard` defines how to represent bioacoustic datasets, recordings and audio resources so different applications can exchange them.

## Python reference implementation

Pydantic dataclasses define the fields and validate values when you create a Python object. SoundHub generates [JSON Schemas](schemas/) from those definitions. Applications in any language can use a JSON Schema Draft 2020-12 validator to check the structure of each object. The [specification](docs/recordings.md) defines what the fields mean and how records relate to each other.

## Public types

- `Dataset` identifies a collection of recordings.
- `Recording` describes one recording and identifies its source dataset.
- `AudioResource` describes one version of the audio file for a recording.
- `Coordinates` stores latitude and longitude at the supplied precision.
- `Timestamp` stores a date and time, its precision and an optional time zone.
- `TimePrecision` specifies the precision of a timestamp, from minutes to microseconds.

## Versions

The version in `pyproject.toml` identifies one set of definitions. Change it whenever a field, a rule or an accepted value changes. Wording fixes and internal code changes do not need a new version. The definitions are still a draft, so the next development version can change any of them.

### Compatible versions

Governance agreements name the definitions of the [metadata fields](docs/annotations.md#metadata-fields) that a party may view. [Permission continues across compatible versions](../governance-standard/docs/governance.md#document-format). An incompatible version ends permission to view until a steward renews it, so make incompatible changes rarely.

| Change | Compatible? |
| --- | --- |
| Add an optional field with its own new name for permission. The field is restricted. | Yes |
| Add information to an existing name for permission | No |
| Make a restricted field unrestricted | No |
| Rename or remove a field, or make an optional field required | No |
| Change the meaning, type or accepted values of a field | No |

- **From version 1.0** — Versions with the same first number are compatible. An incompatible change raises the first number.
- **Before version 1.0** — Versions with the same first two numbers are compatible, such as 0.1.0 and 0.1.1. An incompatible change raises the second number.
- **Development versions** — A version with `dev` in its number is compatible with no other version. An agreement names that exact version.

Each version from `0.1.0.dev1` has a Git tag, such as `data-standard-v0.1.0.dev1`. Never move a tag. `0.1.0.dev0` does not identify one set of definitions. Do not cite it.
