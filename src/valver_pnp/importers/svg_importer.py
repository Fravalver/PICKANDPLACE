from pathlib import Path
from xml.etree import ElementTree as ET
from valver_pnp.importers.base import BaseImporter, ImportedDocument, ImportedShape

class SvgImporter(BaseImporter):
    def import_file(self, path: Path) -> ImportedDocument:
        root=ET.parse(path).getroot(); w=_num(root.get("width", "0")); h=_num(root.get("height", "0"))
        if (not w or not h) and root.get("viewBox"):
            parts=[float(p) for p in root.get("viewBox", "0 0 0 0").replace(',', ' ').split()]; w,h=parts[2],parts[3]
        shapes=[]
        for el in root.iter():
            tag=el.tag.split('}')[-1];
            if tag in {"rect","circle","ellipse","path","line","polygon","polyline","text"}:
                shapes.append(ImportedShape(tag, _bbox(el, tag), el.get("stroke"), el.get("fill"), el.text, el.get("id")))
        return ImportedDocument(path=path,width=w,height=h,unit="svg",shapes=shapes)
def _num(v: str | None) -> float:
    if not v: return 0.0
    return float(''.join(ch for ch in v if ch.isdigit() or ch in '.-') or 0)
def _bbox(el, tag):
    x=_num(el.get('x') or el.get('cx') or el.get('x1')); y=_num(el.get('y') or el.get('cy') or el.get('y1'))
    w=_num(el.get('width') or el.get('r') or el.get('rx')); h=_num(el.get('height') or el.get('r') or el.get('ry'))
    return (x-w if tag in {'circle','ellipse'} else x, y-h if tag in {'circle','ellipse'} else y, x+w if tag in {'circle','ellipse'} else x+w, y+h if tag in {'circle','ellipse'} else y+h)
