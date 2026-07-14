import json
from pathlib import Path
from valver_pnp.domain.models import Origin, Panelization, PlacementComponent, Project


def save_project(project: Project, path: Path) -> None:
    path.write_text(project.model_dump_json(indent=2), encoding="utf-8")


def open_project(path: Path) -> Project:
    data = json.loads(path.read_text(encoding="utf-8"))
    data["components"] = [PlacementComponent.model_validate(c) for c in data.get("components", [])]
    if isinstance(data.get("origin"), dict):
        data["origin"] = Origin.model_validate(data["origin"])
    if isinstance(data.get("panelization"), dict):
        data["panelization"] = Panelization.model_validate(data["panelization"])
    return Project.model_validate(data)
