from __future__ import annotations

from valver_pnp.domain.models import CandidateGeometry


def provisional_resistor_footprint(candidate: CandidateGeometry, scale_mm_per_unit: float) -> str | None:
    length = max(candidate.width, candidate.height) * scale_mm_per_unit
    if 0.8 <= length <= 1.2:
        return "0402"
    if 1.3 <= length <= 1.9:
        return "0603"
    if 1.8 <= length <= 2.3:
        return "0805"
    return None
