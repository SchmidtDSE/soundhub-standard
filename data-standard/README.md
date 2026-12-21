# SoundHub data standard

`soundhub-data-standard` defines how to represent bioacoustic datasets and recordings so different applications can exchange them.

## Python reference implementation

Pydantic dataclasses define the fields and validate values when you create a Python object. SoundHub generates [JSON Schemas](schemas/) from those definitions. Applications in any language can use a JSON Schema Draft 2020-12 validator to check the structure of each dataset or recording. The [specification](docs/recordings.md) defines what the fields mean and how records relate to each other.

## Public types

- `Dataset` identifies a collection of recordings.
- `Recording` describes one recording and identifies its source dataset.
- `Coordinates` stores latitude and longitude at the supplied precision.
- `Timestamp` stores a date and time, its precision and an optional time zone.
- `TimePrecision` specifies the precision of a timestamp, from minutes to microseconds.
