from valver_pnp.domain.models import Origin


def source_to_mm(
    source_x: float,
    source_y: float,
    origin: Origin,
    scale_x: float,
    scale_y: float,
    invert_y: bool = True,
) -> tuple[float, float]:
    x_mm = origin.x_mm + (source_x - origin.source_x) * scale_x
    y_delta = origin.source_y - source_y if invert_y else source_y - origin.source_y
    y_mm = origin.y_mm + y_delta * scale_y
    return x_mm, y_mm


def mm_to_source(
    x_mm: float,
    y_mm: float,
    origin: Origin,
    scale_x: float,
    scale_y: float,
    invert_y: bool = True,
) -> tuple[float, float]:
    source_x = origin.source_x + (x_mm - origin.x_mm) / scale_x
    delta_y = (y_mm - origin.y_mm) / scale_y
    source_y = origin.source_y - delta_y if invert_y else origin.source_y + delta_y
    return source_x, source_y
