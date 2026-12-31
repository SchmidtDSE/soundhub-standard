# SoundHub standards

SoundHub is developing two standards to help research teams exchange data and understand how they may use it.

- The [data standard](data-standard/README.md) describes how to exchange bioacoustic recordings, metadata, annotations, model runs and taxonomies.
- The [governance standard](governance-standard/README.md) describes who may use or share data, for which purposes and under what conditions.

A field team can use the data standard to share recordings with a lab while keeping its existing agreements. A camera trap project can use the governance standard to set conditions for sharing images.

The governance standard builds on two existing web standards, PROV and ODRL. See [how they fit together](governance-standard/README.md#built-on-prov-and-odrl).

## What the standard is

The core of the data standard is a set of [Pydantic](https://docs.pydantic.dev/) classes, and the [JSON Schemas](data-standard/schemas/) that a script exports from them. There is one class and one schema for each kind of record, such as a recording, an annotation or a model run. Each class gives the fields of the record, their types and the values that they accept.

- **In Python**, install the package and create the objects. Pydantic checks the values and reads and writes JSON.
- **In any other language**, use the JSON Schemas to check the structure of the same JSON. You do not need Python.

Two more parts complete the data standard:

- **The specifications** in [`data-standard/docs/`](data-standard/docs/) say what the fields mean and how records relate to each other. A schema cannot say this.
- **A few Python functions** read several records together. For example, they [find broken links](data-standard/README.md#reading-a-history) between records.

The governance standard also has Pydantic classes, which define the form of an agreement, and functions that say what an agreement permits. It does not export JSON Schemas. An agreement is a JSON document that uses terms from ODRL, as its [specification](governance-standard/docs/governance.md#document-format) describes.

Neither standard includes a database, an API or a user interface. Each application chooses its own, and exchanges records in the standard form.

## Why these are standards and not part of an application

A detection or a reviewer's answer can outlive the application that made it. Another team must be able to read it, and say which recording, model and species list it refers to, without that application. The definitions are therefore separate from any database, API or page.

The two standards are separate because each is useful alone. They are in one repository because they still change together.

## Where to start

1. Read the [example](data-standard/README.md#example): a model finds a Spotted Owl, and a person disagrees.
2. See [what exists and what is planned](STATUS.md).
3. Read [how an agreement works](governance-standard/README.md#how-they-fit-together).
4. Read [decisions to revisit](DECISIONS.md) for the main choices, and the reason for each.
5. Look up exact rules in the specifications when you need them: [recordings](data-standard/docs/recordings.md), [taxonomies](data-standard/docs/taxonomies.md), [models](data-standard/docs/models.md), [annotations](data-standard/docs/annotations.md), [forms](data-standard/docs/forms.md), [selections](data-standard/docs/selections.md) and [governance](governance-standard/docs/governance.md). [What sets a requirement](data-standard/README.md#what-sets-a-requirement) says how to read them.

To use or change the Python packages, see [Python packages](#python-packages).

## Status

Both standards are drafts.

- [What exists and what is planned](STATUS.md)
- [Decisions to revisit](DECISIONS.md), if something gets in your way
- [Open questions](QUESTIONS.md)

## Python packages

Each standard has a Python package, which needs Python 3.12 or later. The packages are not on PyPI. Install one from a Git tag, for example with [uv](https://docs.astral.sh/uv/):

```bash
uv add "soundhub-data-standard @ git+https://github.com/SchmidtDSE/soundhub-standard@data-standard-v0.1.0.dev8#subdirectory=data-standard"
```

For the governance package, use its own name, tag and folder.

### Change a definition

Each package has its own environment. Run its tests from its folder, `data-standard/` or `governance-standard/`:

```bash
uv run pytest
```

In the data standard, the Python classes define the fields, and a script writes the JSON Schemas from them. After you change a class, run this in `data-standard/`:

```bash
uv run python scripts/generate.py
```

A test fails if the schemas are out of date. The tables in `docs/` are written by hand, so change them too. Then check whether the change needs a [new version](data-standard/README.md#versions), and update [STATUS.md](STATUS.md).
