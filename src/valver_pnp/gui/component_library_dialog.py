from __future__ import annotations

from PySide6.QtWidgets import QDialog, QListWidget, QVBoxLayout

from valver_pnp.domain.models import ComponentLibraryEntry


class ComponentLibraryDialog(QDialog):
    def __init__(self, entries: list[ComponentLibraryEntry], parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("Biblioteca Valver")
        layout = QVBoxLayout(self)
        self.list = QListWidget()
        layout.addWidget(self.list)
        for entry in entries:
            self.list.addItem(
                f"{entry.name} — {entry.footprint} — boquilla {entry.default_nozzle} ({entry.nozzle_status})"
            )
