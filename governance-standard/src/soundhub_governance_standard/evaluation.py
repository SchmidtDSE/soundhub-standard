from collections.abc import Iterable
from datetime import datetime

from .agreements import RETRACT, VIEW, Agreement


def permitted_fields(
    versions: Iterable[Agreement],
    *,
    party: str,
    entity: str,
    field_definitions: str,
    at: datetime,
) -> frozenset[str]:
    """Return the metadata fields that the version in effect lets a party view."""
    agreement = version_in_effect(versions, at)
    if agreement is None or agreement.field_definitions != field_definitions:
        return frozenset()
    return frozenset(
        field
        for action in _permitted_actions(agreement, party, entity)
        for field_list in action.refinement
        for field in field_list.right_operand
    )


def is_permitted(
    versions: Iterable[Agreement],
    *,
    party: str,
    activity: str,
    entity: str,
    at: datetime,
) -> bool:
    """Return whether the version in effect lets a party listen or annotate."""
    if activity == VIEW:
        raise ValueError("Permission to view depends on the field. Use permitted_fields")
    if activity == RETRACT:
        raise ValueError(
            "An agreement does not decide who may retract an annotation. "
            "Only the person who contributed an annotation may retract it"
        )
    agreement = version_in_effect(versions, at)
    return agreement is not None and any(
        action.activity.id == activity for action in _permitted_actions(agreement, party, entity)
    )


def version_in_effect(versions: Iterable[Agreement], at: datetime) -> Agreement | None:
    """Return the version of one agreement that applies at a time, if any."""
    if at.tzinfo is None:
        raise ValueError("The time needs a UTC offset")
    versions = list(versions)
    _reject_unclear_history(versions)
    issued = [version for version in versions if version.issued <= at]
    deadline = at
    for version in sorted(issued, key=lambda version: version.issued, reverse=True):
        if version.effective is None:
            # This version may have replaced the earlier ones, so none of them applies.
            return None
        if version.effective <= deadline:
            return version
        # This version cancels any earlier one that had not taken effect when it was issued.
        deadline = version.issued
    return None


def _reject_unclear_history(versions: list[Agreement]) -> None:
    if len({version.is_version_of for version in versions}) > 1:
        raise ValueError("The versions belong to different agreements")
    if len({version.uid for version in versions}) < len(versions):
        raise ValueError("Two versions have the same identifier")
    if len({version.issued for version in versions}) < len(versions):
        raise ValueError("Two versions were issued at the same time")


def _permitted_actions(agreement: Agreement, party: str, entity: str):
    return [
        action
        for permission in agreement.permission
        if permission.assignee == party and permission.target == entity
        for action in permission.action
    ]
