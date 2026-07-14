from __future__ import annotations

from valver_pnp.domain.models import CandidateGeometry
from valver_pnp.importers.base import ImportedDocument


def detect_candidates(
    document: ImportedDocument,
    min_area: float = 0.1,
    max_area: float = 10_000.0,
    min_confidence: float = 0.0,
) -> list[CandidateGeometry]:
    candidates: list[CandidateGeometry] = []
    for shape in document.shapes:
        x0, y0, x1, y1 = shape.bbox
        width = abs(x1 - x0)
        height = abs(y1 - y0)
        area = width * height
        if not min_area <= area <= max_area:
            continue
        confidence = _confidence(shape.kind, width, height, area)
        if confidence < min_confidence:
            continue
        candidates.append(
            CandidateGeometry(
                bounding_box=shape.bbox,
                center=((x0 + x1) / 2.0, (y0 + y1) / 2.0),
                width=width,
                height=height,
                area=area,
                orientation=shape.rotation,
                layer_name=shape.layer,
                source_type=shape.kind,
                confidence=confidence,
            )
        )
    return candidates


def _confidence(kind: str, width: float, height: float, area: float) -> float:
    if area <= 0 or width <= 0 or height <= 0:
        return 0.0
    aspect = max(width, height) / min(width, height)
    base = 0.45 if kind in {"rect", "path", "circle", "ellipse"} else 0.25
    if 0.5 <= aspect <= 4.0:
        base += 0.25
    return min(base, 0.9)
