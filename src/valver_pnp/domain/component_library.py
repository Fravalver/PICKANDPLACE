import json
from pathlib import Path
from valver_pnp.domain.models import ComponentLibraryEntry
from valver_pnp.utils.paths import resource_path

def load_component_library(path: Path | None = None) -> list[ComponentLibraryEntry]:
    data = json.loads((path or resource_path("components_valver.json")).read_text(encoding="utf-8"))
    return [ComponentLibraryEntry.model_validate(item) for item in data]

def find_entry(entries: list[ComponentLibraryEntry], query: str) -> ComponentLibraryEntry | None:
    q=query.lower()
    return next((e for e in entries if q in {e.id.lower(), e.name.lower(), e.manufacturer_part_number.lower(), *[a.lower() for a in e.aliases]}), None)
