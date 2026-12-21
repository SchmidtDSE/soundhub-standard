from typing import Annotated

from pydantic import Field
from pydantic.dataclasses import dataclass

from ._pydantic import DATACLASS_CONFIG
from .primitives import END_OF_STRING, DecimalValue, create_decimal_validator

LATITUDE_PATTERN = r"^-?(?:(?:[0-9]|[1-8][0-9])(?:\.[0-9]{1,7})?|90(?:\.0{1,7})?)" + END_OF_STRING
LONGITUDE_PATTERN = r"^-?(?:(?:[0-9]|[1-9][0-9]|1[0-7][0-9])(?:\.[0-9]{1,7})?|180(?:\.0{1,7})?)" + END_OF_STRING


@dataclass(frozen=True, kw_only=True, config=DATACLASS_CONFIG)
class Coordinates:
    latitude: Annotated[DecimalValue, create_decimal_validator(LATITUDE_PATTERN)] = Field(
        description="Latitude in WGS 84 decimal degrees."
    )
    longitude: Annotated[DecimalValue, create_decimal_validator(LONGITUDE_PATTERN)] = Field(
        description="Longitude in WGS 84 decimal degrees."
    )
