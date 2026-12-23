from collections.abc import Mapping
from typing import Annotated, TypeVar

from pydantic import (
    AfterValidator,
    BeforeValidator,
    ConfigDict,
    Field,
    ValidationInfo,
    WrapSerializer,
)

DATACLASS_CONFIG = ConfigDict(extra="forbid", regex_engine="python-re")


def reject_json_null(value, info: ValidationInfo):
    if value is None and info.mode == "json":
        raise ValueError("Omit unknown values")
    return value


class FrozenMapping(Mapping):
    """A mapping that cannot change, so that a frozen record that holds it can be hashed."""

    def __init__(self, items: Mapping):
        self._items = dict(items)

    def __getitem__(self, key):
        return self._items[key]

    def __iter__(self):
        return iter(self._items)

    def __len__(self):
        return len(self._items)

    def __hash__(self):
        return hash(frozenset(self._items.items()))

    def __repr__(self):
        return repr(self._items)


T = TypeVar("T")
K = TypeVar("K")
V = TypeVar("V")
Frozen = Annotated[
    Mapping[K, V],
    AfterValidator(FrozenMapping),
    WrapSerializer(lambda value, serialize: serialize(dict(value))),
]
OptionalValue = Annotated[T | None, BeforeValidator(reject_json_null)]


def remove_null_from_schema(schema: dict) -> None:
    # Only Python uses None. JSON represents missing values by omission.
    (value,) = [choice for choice in schema.pop("anyOf") if choice != {"type": "null"}]
    schema.update(value)


def optional_field(description: str):
    return Field(
        default_factory=lambda: None,
        exclude_if=lambda value: value is None,
        json_schema_extra=remove_null_from_schema,
        description=description,
    )
