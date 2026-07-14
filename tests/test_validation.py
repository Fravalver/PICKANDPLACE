from valver_pnp.domain.models import PlacementComponent, Project
from valver_pnp.domain.validation import validate_project


def test_validate_project_duplicate_designator():
    project = Project(
        components=[PlacementComponent(designator="R1"), PlacementComponent(designator="R1")]
    )
    errors, warnings = validate_project(project)
    assert "Designador duplicado: R1" in errors
    assert any("boquilla" in warning for warning in warnings)
