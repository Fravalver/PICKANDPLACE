import json
from pathlib import Path
from valver_pnp.utils.paths import resource_path

def load_export_templates(path: Path | None = None) -> dict:
    return json.loads((path or resource_path("export_templates.json")).read_text(encoding="utf-8"))
