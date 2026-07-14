from __future__ import annotations

import csv
from collections.abc import Iterable
from pathlib import Path

from valver_pnp.domain.models import PlacementComponent

DEFAULT_COLUMNS: list[tuple[str, str]] = [
    ("Designator", "designator"),
    ("Mid X", "x_mm"),
    ("Mid Y", "y_mm"),
    ("Rotation", "rotation_deg"),
    ("Footprint", "footprint"),
    ("ComponentType", "component_type"),
    ("Manufacturer", "manufacturer"),
    ("PartNumber", "manufacturer_part_number"),
    ("Value", "value"),
    ("Feeder", "feeder"),
    ("FeederType", "feeder_type"),
    ("TapeWidth", "tape_width_mm"),
    ("TapePitch", "tape_pitch_mm"),
    ("Nozzle", "nozzle"),
    ("NozzleStatus", "nozzle_status"),
    ("PickHeight", "pick_height_mm"),
    ("PlaceHeight", "place_height_mm"),
    ("MountSpeed", "mount_speed_percent"),
    ("RecognitionMode", "recognition_mode"),
    ("Polarity", "polarity"),
    ("CathodeDirection", "cathode_direction"),
    ("Side", "side"),
    ("Enabled", "enabled"),
    ("Comment", "notes"),
]


def rows_for_components(
    components: Iterable[PlacementComponent],
    decimals: int = 3,
    enabled_only: bool = True,
    columns: list[tuple[str, str]] | None = None,
    decimal_separator: str = ".",
) -> list[dict[str, str]]:
    selected_columns = columns or DEFAULT_COLUMNS
    rows: list[dict[str, str]] = []
    for component in components:
        if enabled_only and not component.enabled:
            continue
        row: dict[str, str] = {}
        for header, field in selected_columns:
            row[header] = _format_value(getattr(component, field), decimals, decimal_separator)
        rows.append(row)
    return rows


def export_generic_csv(
    path: Path,
    components: Iterable[PlacementComponent],
    delimiter: str = ",",
    decimals: int = 3,
    enabled_only: bool = True,
    sort_by: str = "designator",
    decimal_separator: str = ".",
    columns: list[tuple[str, str]] | None = None,
) -> None:
    selected_columns = columns or DEFAULT_COLUMNS
    sorted_components = sorted(components, key=lambda component: str(getattr(component, sort_by, "")))
    rows = rows_for_components(sorted_components, decimals, enabled_only, selected_columns, decimal_separator)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[header for header, _ in selected_columns],
            delimiter=delimiter,
        )
        writer.writeheader()
        writer.writerows(rows)


def _format_value(value: object, decimals: int, decimal_separator: str) -> str:
    if value is None:
        return ""
    if isinstance(value, float):
        text = f"{value:.{decimals}f}"
    else:
        text = str(value)
    if decimal_separator != ".":
        text = text.replace(".", decimal_separator)
    return text
