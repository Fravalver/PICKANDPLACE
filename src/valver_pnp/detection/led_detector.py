from __future__ import annotations

from valver_pnp.domain.enums import ComponentType
from valver_pnp.domain.models import CandidateGeometry


def classify_led_candidate(candidate: CandidateGeometry) -> ComponentType | None:
    aspect = max(candidate.width, candidate.height) / max(min(candidate.width, candidate.height), 1e-9)
    if 1.2 <= aspect <= 2.2:
        return ComponentType.LED_TOP_VIEW
    if 2.2 < aspect <= 4.0:
        return ComponentType.LED_SIDE_VIEW
    return None
