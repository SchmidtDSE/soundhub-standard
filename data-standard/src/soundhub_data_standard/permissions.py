from collections.abc import Mapping

from .annotations import Annotation, Assessment, Retraction
from .models import ModelRun
from .recordings import Deployment, Recording

# Each mapping gives the names that an agreement can permit, and the properties that each covers.
# For a run, `inputs` covers only the recordings that the party may see.
ANNOTATION_FIELDS: Mapping[str, Mapping[type, tuple[str, ...]]] = {
    "identification": {
        Annotation: (
            "id", "recording_id", "segment", "concept", "run_id", "in_place_of", "supersedes",
            "protocol", "created_at",
        ),
        Assessment: (
            "id", "assessed_annotation_id", "judgement", "supersedes", "protocol", "created_at"
        ),
        Retraction: ("id", "retracted_id", "retracted_at"),
        ModelRun: (
            "id", "model_name", "model_version", "settings", "taxonomy_id", "taxonomy_version",
            "rule", "started_at", "inputs",
        ),
    },
    "score": {Annotation: ("score",)},
    "reviewer": {
        Annotation: ("created_by", "acting_for", "audio_examined"),
        Assessment: ("created_by", "acting_for", "audio_examined"),
        Retraction: ("retracted_by", "reason"),
    },
    "selection": {Annotation: ("selection_id",), Assessment: ("selection_id",)},
}

RECORDING_FIELDS: Mapping[str, Mapping[type, tuple[str, ...]]] = {
    "contributor_reference": {Recording: ("contributor_reference",)},
    "contributed_filename": {Recording: ("contributed_filename",)},
    "start_time": {Recording: ("start_time",)},
    "duration_seconds": {Recording: ("duration_seconds",)},
    "coordinates": {Recording: ("coordinates",), Deployment: ("coordinates",)},
    "deployment": {
        Recording: ("deployment_id",),
        Deployment: ("name", "start_time", "end_time"),
    },
}
