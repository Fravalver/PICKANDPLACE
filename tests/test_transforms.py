from valver_pnp.domain.models import Origin
from valver_pnp.geometry.transforms import mm_to_source, source_to_mm


def test_source_to_mm_invert_y_roundtrip():
    origin=Origin(source_x=10, source_y=20)
    assert source_to_mm(20, 10, origin, 0.5, 0.5, True) == (5, 5)
    assert mm_to_source(5, 5, origin, 0.5, 0.5, True) == (20, 10)
