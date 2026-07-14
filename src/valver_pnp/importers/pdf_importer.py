from __future__ import annotations

from pathlib import Path
from typing import Any

from valver_pnp.importers.base import BaseImporter, ImportedDocument, ImportedShape
from valver_pnp.utils.errors import ImporterError

try:
    import fitz
except ModuleNotFoundError:  # pragma: no cover - exercised in dependency-limited environments.
    fitz = None  # type: ignore[assignment]


class PdfImporter(BaseImporter):
    def import_file(self, path: Path) -> ImportedDocument:
        if fitz is None:
            raise ImporterError("PyMuPDF no está instalado. Instale dependencias con pip install -e '.[dev]'.")
        try:
            doc = fitz.open(path)
        except Exception as exc:  # noqa: BLE001 - Importer boundary converts foreign exceptions.
            raise ImporterError(f"No se pudo abrir PDF/AI compatible con PDF: {exc}") from exc
        if doc.page_count == 0:
            raise ImporterError("El documento no contiene páginas.")
        page = doc[0]
        rect = page.rect
        shapes = [_shape_from_drawing(drawing) for drawing in page.get_drawings()]
        shapes.extend(_text_shapes(page))
        return ImportedDocument(path=path, width=rect.width, height=rect.height, unit="pt", shapes=shapes)


def _shape_from_drawing(drawing: dict[str, Any]) -> ImportedShape:
    rect = drawing.get("rect")
    if rect is None:
        bbox = (0.0, 0.0, 0.0, 0.0)
    else:
        bbox = (float(rect.x0), float(rect.y0), float(rect.x1), float(rect.y1))
    return ImportedShape(
        kind="path",
        bbox=bbox,
        stroke=_color_to_hex(drawing.get("color")),
        fill=_color_to_hex(drawing.get("fill")),
    )


def _text_shapes(page: Any) -> list[ImportedShape]:
    shapes: list[ImportedShape] = []
    for block in page.get_text("blocks"):
        x0, y0, x1, y1, text, *_ = block
        text = str(text).strip()
        if text:
            shapes.append(ImportedShape("text", (x0, y0, x1, y1), text=text))
    return shapes


def _color_to_hex(color: Any) -> str | None:
    if color is None:
        return None
    if isinstance(color, (tuple, list)) and len(color) >= 3:
        r, g, b = [max(0, min(255, round(float(channel) * 255))) for channel in color[:3]]
        return f"#{r:02X}{g:02X}{b:02X}"
    return str(color)
