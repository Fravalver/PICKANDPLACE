from pathlib import Path

from valver_pnp.domain.models import PlacementComponent, Project
from valver_pnp.services.project_service import open_project, save_project


def test_project_serialization(tmp_path: Path):
    path = tmp_path / "p.valverpnp"
    project = Project(name="T", components=[PlacementComponent(designator="R1")])
    save_project(project, path)
    loaded = open_project(path)
    assert loaded.name == "T"
    assert loaded.components[0].designator == "R1"
