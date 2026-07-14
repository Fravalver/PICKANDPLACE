from collections import Counter
from valver_pnp.domain.enums import ComponentType, NozzleStatus
from valver_pnp.domain.models import Project

def validate_project(project: Project) -> tuple[list[str], list[str]]:
    errors=[]; warnings=[]
    enabled=[c for c in project.components if c.enabled]
    if not enabled: errors.append("Sin componentes habilitados")
    counts=Counter(c.designator for c in project.components)
    for c in project.components:
        if not c.designator.strip(): errors.append("Designador vacío")
        if counts[c.designator] > 1: errors.append(f"Designador duplicado: {c.designator}")
        if not c.nozzle: warnings.append(f"{c.designator}: componente sin boquilla")
        if c.nozzle_status != NozzleStatus.VALIDATED: warnings.append(f"{c.designator}: boquilla pendiente de validación")
        if c.component_type in {ComponentType.LED_TOP_VIEW, ComponentType.LED_SIDE_VIEW} and not c.cathode_direction:
            warnings.append(f"{c.designator}: LED sin polaridad confirmada")
    if project.origin.source_x == 0 and project.origin.source_y == 0: warnings.append("Origen no definido o en valor inicial")
    return errors, warnings
