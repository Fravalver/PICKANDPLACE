from PySide6.QtWidgets import QDialog, QListWidget, QVBoxLayout
from valver_pnp.domain.models import ComponentLibraryEntry
class ComponentLibraryDialog(QDialog):
    def __init__(self, entries: list[ComponentLibraryEntry], parent=None):
        super().__init__(parent); self.setWindowTitle("Biblioteca Valver"); layout=QVBoxLayout(self); self.list=QListWidget(); layout.addWidget(self.list)
        for e in entries: self.list.addItem(f"{e.name} — {e.footprint} — boquilla {e.default_nozzle} ({e.nozzle_status})")
