from typing import Annotated, TypeVar

from pydantic import BeforeValidator, ConfigDict, Field, ValidationInfo

DATACLASS_CONFIG = ConfigDict(extra="forbid", regex_engine="python-re")


def reject_json_null(value, info: ValidationInfo):
    if value is None and info.mode == "json":
        raise ValueError("Omit unknown values")
    return value


T = TypeVar("T")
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
