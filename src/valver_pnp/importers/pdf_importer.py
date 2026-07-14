from pathlib import Path
import fitz
from valver_pnp.importers.base import BaseImporter, ImportedDocument, ImportedShape
from valver_pnp.utils.errors import ImporterError

class PdfImporter(BaseImporter):
    def import_file(self, path: Path) -> ImportedDocument:
        try: doc=fitz.open(path)
        except Exception as exc: raise ImporterError(f"No se pudo abrir PDF/AI compatible con PDF: {exc}") from exc
        page=doc[0]; rect=page.rect; shapes=[]
        for d in page.get_drawings():
            r=d.get("rect")
            if r: shapes.append(ImportedShape("path", (r.x0,r.y0,r.x1,r.y1), str(d.get("color")), str(d.get("fill"))))
        for block in page.get_text("blocks"):
            x0,y0,x1,y1,text,*_=block; shapes.append(ImportedShape("text", (x0,y0,x1,y1), text=str(text).strip()))
        return ImportedDocument(path=path,width=rect.width,height=rect.height,unit="pt",shapes=shapes)
