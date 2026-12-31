from typing import Self

from pydantic import ConfigDict, Field, model_validator
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG, OptionalValue, optional_field
from .annotations import Segment
from .primitives import Identifier
from .timestamps import Timestamp


@dataclass(
    frozen=True, kw_only=True,
    config=ConfigDict(**DATACLASS_CONFIG, json_schema_extra={
        "dependentRequired": {"segment": ["recording_id"]},
        "oneOf": [{"required": ["annotation_id"]}, {"required": ["recording_id"]}],
    }),
)
class SelectionItem:
    annotation_id: OptionalValue[Identifier] = optional_field(
        "The UUID of the annotation, such as a detection."
    )
    recording_id: OptionalValue[Identifier] = optional_field(
        "The UUID of the recording, for an item without an annotation."
    )
    segment: OptionalValue[Segment] = optional_field(
        "The part of the recording. Without it, the item is the whole recording."
    )

    @model_validator(mode="after")
    def name_one_thing(self) -> Self:
        if (self.annotation_id is None) == (self.recording_id is None):
            raise ValueError("Supply either annotation_id or recording_id")
        if self.segment is not None and self.recording_id is None:
            raise ValueError("Only an item that names a recording has a segment")
        return self


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Selection:
    id: Identifier = Field(description="The UUID of the selection.")
    created_at: OptionalValue[Timestamp] = optional_field("When it was made.")
    created_by: OptionalValue[Identifier] = optional_field("The UUID of the person who made it.")
    acting_for: OptionalValue[Identifier] = optional_field(
        "The UUID of the group that the person acted for."
    )
    items: tuple[SelectionItem, ...] = Field(
        min_length=1, description="The items, in the order chosen. Each appears once."
    )

    @model_validator(mode="after")
    def reject_repeated_items(self) -> Self:
        if len(set(self.items)) < len(self.items):
            raise ValueError("An item appears once in a selection")
        return self
