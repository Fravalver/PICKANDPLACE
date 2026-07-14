from __future__ import annotations

from PySide6.QtWidgets import QCheckBox, QComboBox, QDoubleSpinBox, QFormLayout, QLineEdit, QWidget


class PropertyPanel(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.form = QFormLayout(self)
        self.designator = QLineEdit("LED1")
        self.value = QLineEdit()
        self.feeder = QLineEdit()
        self.nozzle = QLineEdit()
        self.polarity = QComboBox()
        self.polarity.addItems(["NOT_APPLICABLE", "ANODE_CATHODE", "PIN_1", "CUSTOM"])
        self.x = QDoubleSpinBox()
        self.x.setRange(-10000, 10000)
        self.y = QDoubleSpinBox()
        self.y.setRange(-10000, 10000)
        self.rot = QDoubleSpinBox()
        self.rot.setRange(-180, 180)
        self.pitch = QDoubleSpinBox()
        self.pitch.setRange(0, 100)
        self.enabled = QCheckBox()
        self.enabled.setChecked(True)
        fields = [
            ("Designador", self.designator),
            ("X mm", self.x),
            ("Y mm", self.y),
            ("Rotación", self.rot),
            ("Valor", self.value),
            ("Feeder", self.feeder),
            ("Pitch cinta", self.pitch),
            ("Boquilla", self.nozzle),
            ("Polaridad", self.polarity),
            ("Habilitado", self.enabled),
        ]
        for label, widget in fields:
            self.form.addRow(label, widget)
