from valver_pnp.domain.models import CandidateGeometry
from valver_pnp.importers.base import ImportedDocument

def detect_candidates(doc: ImportedDocument, min_area: float = 0.1, max_area: float = 10_000.0) -> list[CandidateGeometry]:
    out=[]
    for s in doc.shapes:
        x0,y0,x1,y1=s.bbox; w=abs(x1-x0); h=abs(y1-y0); area=w*h
        if min_area <= area <= max_area:
            out.append(CandidateGeometry(bounding_box=s.bbox, center=((x0+x1)/2,(y0+y1)/2), width=w, height=h, area=area, layer_name=s.layer, source_type=s.kind, confidence=0.5))
    return out
