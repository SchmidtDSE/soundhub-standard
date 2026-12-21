from collections.abc import Iterable
from datetime import datetime

from .agreements import Agreement


def permitted_fields(
    versions: Iterable[Agreement],
    *,
    party: str,
    activity: str,
    resource: str,
    field_definitions: str,
    at: datetime,
) -> frozenset[str]:
    """Return the fields that the version in effect lets a party use."""
    agreement = _version_in_effect(list(versions), at)
    if agreement is None or agreement.field_definitions != field_definitions:
        return frozenset()
    return frozenset(
        field
        for permission in agreement.permission
        if permission.assignee == party and permission.target == resource
        for action in permission.action
        if action.activity.id == activity
        for field in action.refinement[0].right_operand
    )


def _version_in_effect(versions: list[Agreement], at: datetime) -> Agreement | None:
    if at.tzinfo is None:
        raise ValueError("The time needs a UTC offset")
    if len({version.is_version_of for version in versions}) > 1:
        raise ValueError("The versions belong to different agreements")
    if len({version.uid for version in versions}) < len(versions):
        raise ValueError("Two versions have the same identifier")
    if len({version.effective for version in versions}) < len(versions):
        raise ValueError("Two versions take effect at the same time")
    started = [version for version in versions if version.effective <= at]
    return max(started, key=lambda version: version.effective, default=None)
