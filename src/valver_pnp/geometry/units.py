PDF_POINTS_PER_INCH = 72.0
MM_PER_INCH = 25.4
PDF_POINT_TO_MM = MM_PER_INCH / PDF_POINTS_PER_INCH

def pdf_points_to_mm(points: float) -> float:
    return float(points) * PDF_POINT_TO_MM

def mm_to_pdf_points(mm: float) -> float:
    return float(mm) / PDF_POINT_TO_MM
