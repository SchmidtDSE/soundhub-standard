from collections.abc import Iterable
from uuid import UUID

from .annotations import Annotation, Assessment, Retraction


def find_standing(
    annotations: Iterable[Annotation],
    assessments: Iterable[Assessment],
    retractions: Iterable[Retraction],
) -> frozenset[UUID]:
    """Return the annotations and assessments that are neither superseded nor retracted."""
    retracted = {retraction.retracted_id for retraction in retractions}
    # An annotation supersedes only annotations, and an assessment only assessments.
    return (_find_not_superseded(annotations) | _find_not_superseded(assessments)) - retracted


def _find_not_superseded(records: Iterable[Annotation] | Iterable[Assessment]) -> frozenset[UUID]:
    records = list(records)
    superseded = {earlier for record in records for earlier in record.supersedes or ()}
    return frozenset(record.id for record in records) - superseded
