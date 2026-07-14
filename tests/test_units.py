from valver_pnp.geometry.units import mm_to_pdf_points, pdf_points_to_mm


def test_pdf_point_conversion():
    assert round(pdf_points_to_mm(72), 3) == 25.4
    assert round(mm_to_pdf_points(25.4), 3) == 72
