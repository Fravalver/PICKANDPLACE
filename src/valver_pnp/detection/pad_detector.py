from __future__ import annotations

from valver_pnp.domain.models import CandidateGeometry


def looks_like_pad(candidate: CandidateGeometry) -> bool:
    if candidate.area <= 0:
        return False
    aspect = max(candidate.width, candidate.height) / max(min(candidate.width, candidate.height), 1e-9)
    return aspect <= 5.0 and candidate.confidence >= 0.4
