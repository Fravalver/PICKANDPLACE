def normalize_rotation(angle: float) -> float:
    """Normalize angle to the Pick & Place convention: -180 <= angle <= 180."""
    value = (float(angle) + 180.0) % 360.0 - 180.0
    if value == -180.0 and angle > 0:
        return 180.0
    return value


def to_360(angle: float) -> float:
    return normalize_rotation(angle) % 360.0
