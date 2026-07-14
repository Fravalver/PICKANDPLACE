from __future__ import annotations

import json
from pathlib import Path

from valver_pnp.domain.models import ComponentLibraryEntry
from valver_pnp.utils.paths import resource_path


def load_component_library(path: Path | None = None) -> list[ComponentLibraryEntry]:
    library_path = path or resource_path("components_valver.json")
    data = json.loads(library_path.read_text(encoding="utf-8"))
    return [ComponentLibraryEntry.model_validate(item) for item in data]


def find_entry(entries: list[ComponentLibraryEntry], query: str) -> ComponentLibraryEntry | None:
    normalized = query.strip().lower()
    for entry in entries:
        values = {entry.id, entry.name, entry.manufacturer_part_number, *entry.aliases}
        if normalized in {value.lower() for value in values if value}:
            return entry
    return None
