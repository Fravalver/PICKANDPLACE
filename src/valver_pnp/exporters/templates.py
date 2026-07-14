from __future__ import annotations

import json
from pathlib import Path

from valver_pnp.utils.paths import resource_path


def load_export_templates(path: Path | None = None) -> dict:
    template_path = path or resource_path("export_templates.json")
    return json.loads(template_path.read_text(encoding="utf-8"))
