from __future__ import annotations

import hashlib
import json
from pathlib import Path

from valver_pnp.domain.models import Origin, Panelization, PlacementComponent, Project

PROJECT_EXTENSION = ".valverpnp"


def save_project(project: Project, path: Path) -> None:
    if path.suffix != PROJECT_EXTENSION:
        path = path.with_suffix(PROJECT_EXTENSION)
    path.write_text(project.model_dump_json(indent=2), encoding="utf-8")


def open_project(path: Path) -> Project:
    data = json.loads(path.read_text(encoding="utf-8"))
    data["components"] = [PlacementComponent.model_validate(item) for item in data.get("components", [])]
    if isinstance(data.get("origin"), dict):
        data["origin"] = Origin.model_validate(data["origin"])
    if isinstance(data.get("panelization"), dict):
        data["panelization"] = Panelization.model_validate(data["panelization"])
    return Project.model_validate(data)


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
