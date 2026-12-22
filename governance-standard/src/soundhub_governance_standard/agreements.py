import json
import re
from datetime import datetime
from typing import Annotated, Literal, Self

from pydantic import AwareDatetime, BaseModel, BeforeValidator, ConfigDict, Field, model_validator

VIEW = "https://example.org/soundhub/view"
LISTEN = "https://example.org/soundhub/listen"
ANNOTATE = "https://example.org/soundhub/annotate"
RETRACT = "https://example.org/soundhub/retract"

Context = tuple[
    Literal["http://www.w3.org/ns/odrl.jsonld"],
    Literal["https://example.org/governance/context.jsonld"],
]
DATE_TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,6})?(Z|[+-][0-9]{2}:[0-9]{2})")


def parse_date_time(value):
    # Pydantic reads a string of digits, such as "20260601", as seconds since 1970.
    if not isinstance(value, str) or not DATE_TIME.fullmatch(value):
        raise ValueError("Give the date, time and UTC offset, such as 2026-06-01T00:00:00Z")
    return datetime.fromisoformat(value)


IssuedTime = Annotated[AwareDatetime, BeforeValidator(parse_date_time)]
# The validator rejects an explicit JSON null. Only an omitted date is None.
EffectiveTime = Annotated[AwareDatetime | None, BeforeValidator(parse_date_time)]
Identifier = Annotated[str, Field(pattern=r"^[A-Za-z][A-Za-z0-9+.-]*:\S+$")]


class Term(BaseModel):
    """Reject any name outside the supported ODRL subset."""

    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)


class FieldList(Term):
    left_operand: Literal["https://example.org/soundhub/metadataField"] = Field(alias="leftOperand")
    operator: Literal["isAnyOf"]
    right_operand: tuple[Annotated[str, Field(min_length=1)], ...] = Field(alias="rightOperand", min_length=1)


class Activity(Term):
    id: Literal[VIEW, LISTEN, ANNOTATE] = Field(alias="@id")


class Action(Term):
    activity: Activity = Field(alias="rdf:value")
    # A document that includes a refinement must give exactly one. Only an omitted one is empty.
    refinement: tuple[FieldList] = ()

    @model_validator(mode="after")
    def require_fields_only_to_view(self) -> Self:
        if self.activity.id == VIEW and not self.refinement:
            raise ValueError("Permission to view needs a list of metadata fields")
        if self.activity.id != VIEW and self.refinement:
            raise ValueError("Only permission to view can list metadata fields")
        return self


class Permission(Term):
    assigner: Identifier
    assignee: Identifier
    target: Identifier
    action: tuple[Action]


class Agreement(Term):
    """One version of a governance agreement."""

    context: Context = Field(alias="@context")
    type: Literal["Agreement"] = Field(alias="@type")
    uid: Identifier
    is_version_of: Identifier = Field(alias="isVersionOf")
    profile: Literal["https://example.org/governance/0.1.0.dev2"]
    issued: IssuedTime
    effective: EffectiveTime = None
    field_definitions: Identifier = Field(alias="fieldDefinitions")
    permission: tuple[Permission, ...]


def _reject_repeated_names(pairs):
    names = [name for name, _ in pairs]
    if len(names) != len(set(names)):
        raise ValueError("A JSON object repeats a name")
    return dict(pairs)


def read_agreement(document: str) -> Agreement:
    """Read one version of an agreement and reject anything outside the supported subset."""
    json.loads(document, object_pairs_hook=_reject_repeated_names)
    return Agreement.model_validate_json(document)
