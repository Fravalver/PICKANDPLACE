from __future__ import annotations

import csv
from collections.abc import Iterable
from pathlib import Path

from valver_pnp.domain.models import PlacementComponent

EXPERIMENTAL_WARNING = (
    "Este formato es experimental. Verifique el archivo utilizando la función Step de la "
    "NeoDen antes de ejecutar un montaje automático."
)


def export_neoden_experimental(
    path: Path,
    components: Iterable[PlacementComponent],
    template: dict,
) -> None:
    columns = template["columns"]
    delimiter = template.get("delimiter", ",")
    encoding = template.get("encoding", "utf-8")
    decimal_separator = template.get("decimal_separator", ".")
    with path.open("w", encoding=encoding, newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=[column["header"] for column in columns], delimiter=delimiter)
        writer.writeheader()
        for component in components:
            writer.writerow(
                {
                    column["header"]: _format_value(getattr(component, column["field"], ""), decimal_separator)
                    for column in columns
                }
            )


def _format_value(value: object, decimal_separator: str) -> str:
    text = "" if value is None else str(value)
    return text.replace(".", decimal_separator) if decimal_separator != "." else text
