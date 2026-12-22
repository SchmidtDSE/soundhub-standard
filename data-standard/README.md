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

Each version from `0.1.0.dev1` has a Git tag, such as `data-standard-v0.1.0.dev1`. Never move a tag. `0.1.0.dev0` does not identify one set of definitions. Do not cite it.
