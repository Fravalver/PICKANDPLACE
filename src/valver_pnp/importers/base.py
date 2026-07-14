from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class ImportedShape:
    kind: str
    bbox: tuple[float, float, float, float]
    stroke: str | None = None
    fill: str | None = None
    text: str | None = None
    layer: str | None = None
    rotation: float = 0.0


@dataclass(frozen=True)
class ImportedDocument:
    path: Path
    width: float
    height: float
    unit: str
    shapes: list[ImportedShape] = field(default_factory=list)
    page_number: int = 0


class BaseImporter:
    def import_file(self, path: Path) -> ImportedDocument:
        raise NotImplementedError
