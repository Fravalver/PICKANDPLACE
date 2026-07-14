from __future__ import annotations

import re
from pathlib import Path
from xml.etree import ElementTree as ET

from valver_pnp.importers.base import BaseImporter, ImportedDocument, ImportedShape


class SvgImporter(BaseImporter):
    def import_file(self, path: Path) -> ImportedDocument:
        root = ET.parse(path).getroot()
        width, height = _svg_size(root)
        shapes = []
        for element in root.iter():
            tag = element.tag.split("}")[-1]
            if tag in {"rect", "circle", "ellipse", "path", "line", "polygon", "polyline", "text"}:
                shapes.append(
                    ImportedShape(
                        kind=tag,
                        bbox=_bbox(element, tag),
                        stroke=element.get("stroke"),
                        fill=element.get("fill"),
                        text=(element.text or "").strip() or None,
                        layer=element.get("id") or element.get("inkscape:label"),
                        rotation=_rotation(element.get("transform")),
                    )
                )
        return ImportedDocument(path=path, width=width, height=height, unit="svg", shapes=shapes)


def _svg_size(root: ET.Element) -> tuple[float, float]:
    width = _number(root.get("width"))
    height = _number(root.get("height"))
    view_box = root.get("viewBox")
    if (not width or not height) and view_box:
        parts = [float(part) for part in view_box.replace(",", " ").split()]
        if len(parts) == 4:
            width, height = parts[2], parts[3]
    return width, height


def _number(value: str | None) -> float:
    if not value:
        return 0.0
    match = re.search(r"-?\d+(?:\.\d+)?", value)
    return float(match.group(0)) if match else 0.0


def _bbox(element: ET.Element, tag: str) -> tuple[float, float, float, float]:
    if tag == "line":
        x1 = _number(element.get("x1"))
        y1 = _number(element.get("y1"))
        x2 = _number(element.get("x2"))
        y2 = _number(element.get("y2"))
        return min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)
    if tag in {"circle", "ellipse"}:
        cx = _number(element.get("cx"))
        cy = _number(element.get("cy"))
        rx = _number(element.get("r") or element.get("rx"))
        ry = _number(element.get("r") or element.get("ry"))
        return cx - rx, cy - ry, cx + rx, cy + ry
    x = _number(element.get("x"))
    y = _number(element.get("y"))
    width = _number(element.get("width"))
    height = _number(element.get("height"))
    return x, y, x + width, y + height


def _rotation(transform: str | None) -> float:
    if not transform:
        return 0.0
    match = re.search(r"rotate\((-?\d+(?:\.\d+)?)", transform)
    return float(match.group(1)) if match else 0.0
