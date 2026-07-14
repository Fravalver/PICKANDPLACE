from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DetectionRules:
    min_area: float = 0.1
    max_area: float = 10_000.0
    min_width: float = 0.0
    max_width: float = 10_000.0
    min_height: float = 0.0
    max_height: float = 10_000.0
    max_aspect_ratio: float = 10.0
    target_color: str | None = None
    color_tolerance: float = 0.0
    max_pad_distance: float | None = None
    expected_pads: int | None = None
    layer_name: str | None = None
    min_confidence: float = 0.0
