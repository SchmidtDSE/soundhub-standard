from collections.abc import Mapping

from .annotations import Annotation, Assessment, Retraction, Review
from .models import ModelRun

# The names that an agreement can permit, and the properties that each one covers.
# For a run, `inputs` covers only the recordings that the party may see.
ANNOTATION_FIELDS: Mapping[str, Mapping[type, tuple[str, ...]]] = {
    "identification": {
        Annotation: (
            "id", "recording_id", "segment", "concept", "run_id", "review_id", "supersedes"
        ),
        Assessment: ("id", "assessed_annotation_id", "judgement", "review_id", "supersedes"),
        Review: ("id", "protocol", "reviewed_at"),
        Retraction: ("id", "retracted_id", "retracted_at"),
        ModelRun: (
            "id", "model_name", "model_version", "settings", "taxonomy_id", "taxonomy_version",
            "rule", "started_at", "inputs",
        ),
    },
    "score": {Annotation: ("score",)},
    "reviewer": {
        Review: ("reviewer_id", "acting_for", "audio_examined"),
        Retraction: ("retracted_by", "reason"),
    },
}
