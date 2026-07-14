from __future__ import annotations

import math
from dataclasses import dataclass

from valver_pnp.domain.models import CandidateGeometry


@dataclass(frozen=True)
class RadialPattern:
    center: tuple[float, float]
    radius: float
    angles_deg: list[float]
    confidence: float


def estimate_radial_pattern(candidates: list[CandidateGeometry]) -> RadialPattern | None:
    if len(candidates) < 3:
        return None
    cx = sum(candidate.center[0] for candidate in candidates) / len(candidates)
    cy = sum(candidate.center[1] for candidate in candidates) / len(candidates)
    distances = [math.hypot(candidate.center[0] - cx, candidate.center[1] - cy) for candidate in candidates]
    radius = sum(distances) / len(distances)
    if radius == 0:
        return None
    spread = max(abs(distance - radius) for distance in distances) / radius
    angles = [math.degrees(math.atan2(candidate.center[1] - cy, candidate.center[0] - cx)) for candidate in candidates]
    confidence = max(0.0, min(1.0, 1.0 - spread))
    return RadialPattern(center=(cx, cy), radius=radius, angles_deg=angles, confidence=confidence)
