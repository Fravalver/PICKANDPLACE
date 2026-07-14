from __future__ import annotations

import math
from collections import Counter

from valver_pnp.domain.enums import ComponentType, NozzleStatus
from valver_pnp.domain.models import Project


def validate_project(project: Project, allow_negative: bool = True) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    enabled = [component for component in project.components if component.enabled]
    if not enabled:
        errors.append("Sin componentes habilitados")
    designator_counts = Counter(component.designator for component in project.components)
    for component in project.components:
        if not component.designator.strip():
            errors.append("Designador vacío")
        if designator_counts[component.designator] > 1:
            errors.append(f"Designador duplicado: {component.designator}")
        if math.isnan(float(component.x_mm)) or math.isnan(float(component.y_mm)):
            errors.append(f"{component.designator}: valor NaN en coordenadas")
        if not allow_negative and (component.x_mm < 0 or component.y_mm < 0):
            errors.append(f"{component.designator}: coordenada negativa")
        if not component.nozzle:
            warnings.append(f"{component.designator}: componente sin boquilla")
        if component.nozzle_status != NozzleStatus.VALIDATED:
            warnings.append(f"{component.designator}: boquilla pendiente de validación")
        if component.component_type in {ComponentType.LED_TOP_VIEW, ComponentType.LED_SIDE_VIEW}:
            if not component.cathode_direction:
                warnings.append(f"{component.designator}: LED sin polaridad confirmada")
        if component.component_type == ComponentType.LED_SIDE_VIEW and "emisión" not in component.notes.lower():
            warnings.append(f"{component.designator}: LED lateral sin dirección de emisión documentada")
        if not component.feeder:
            warnings.append(f"{component.designator}: componente sin feeder")
    if project.origin.source_x == 0 and project.origin.source_y == 0:
        warnings.append("Origen no definido o en valor inicial")
    return errors, warnings
