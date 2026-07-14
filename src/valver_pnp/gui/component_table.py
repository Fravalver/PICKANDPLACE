from PySide6.QtWidgets import QTableWidget, QTableWidgetItem
from valver_pnp.domain.models import PlacementComponent
HEADERS=["Designator","X","Y","Rot","Valor","Feeder","Pitch","Boquilla","Polaridad"]
class ComponentTable(QTableWidget):
    def __init__(self): super().__init__(0,len(HEADERS)); self.setHorizontalHeaderLabels(HEADERS)
    def set_components(self, comps: list[PlacementComponent]):
        self.setRowCount(len(comps))
        for r,c in enumerate(comps):
            vals=[c.designator, f"{c.x_mm:.3f}", f"{c.y_mm:.3f}", f"{c.rotation_deg:.1f}", c.value, c.feeder, str(c.tape_pitch_mm or ""), c.nozzle, str(c.polarity)]
            for col,val in enumerate(vals): self.setItem(r,col,QTableWidgetItem(val))
