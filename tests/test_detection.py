from pathlib import Path

from valver_pnp.detection.candidate_detector import detect_candidates
from valver_pnp.importers.base import ImportedDocument, ImportedShape


def test_detect_candidates_filters_area():
    document = ImportedDocument(
        path=Path("demo.svg"),
        width=100,
        height=100,
        unit="svg",
        shapes=[
            ImportedShape("rect", (0, 0, 2, 2)),
            ImportedShape("rect", (0, 0, 200, 200)),
        ],
    )
    candidates = detect_candidates(document, min_area=1, max_area=10)
    assert len(candidates) == 1
    assert candidates[0].center == (1, 1)
