from __future__ import annotations

from PySide6.QtWidgets import QTableWidget, QTableWidgetItem

from valver_pnp.domain.models import PlacementComponent

HEADERS = ["Designator", "X", "Y", "Rot", "Valor", "Feeder", "Pitch", "Boquilla", "Polaridad"]


class ComponentTable(QTableWidget):
    def __init__(self) -> None:
        super().__init__(0, len(HEADERS))
        self.setHorizontalHeaderLabels(HEADERS)

    def set_components(self, components: list[PlacementComponent]) -> None:
        self.setRowCount(len(components))
        for row, component in enumerate(components):
            values = [
                component.designator,
                f"{component.x_mm:.3f}",
                f"{component.y_mm:.3f}",
                f"{component.rotation_deg:.1f}",
                component.value,
                component.feeder,
                "" if component.tape_pitch_mm is None else str(component.tape_pitch_mm),
                component.nozzle,
                str(component.polarity),
            ]
            for column, value in enumerate(values):
                self.setItem(row, column, QTableWidgetItem(value))
