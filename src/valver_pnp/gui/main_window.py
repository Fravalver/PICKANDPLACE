from __future__ import annotations

from pathlib import Path

from PySide6.QtGui import QAction, QPixmap
from PySide6.QtWidgets import (
    QFileDialog,
    QLabel,
    QListWidget,
    QMainWindow,
    QMessageBox,
    QSplitter,
    QStatusBar,
    QToolBar,
    QVBoxLayout,
    QWidget,
)

from valver_pnp.domain.component_library import load_component_library
from valver_pnp.domain.enums import SourceFormat
from valver_pnp.domain.models import Project
from valver_pnp.exporters.generic_csv import export_generic_csv
from valver_pnp.geometry.units import pdf_points_to_mm
from valver_pnp.gui.canvas import CanvasView
from valver_pnp.gui.component_library_dialog import ComponentLibraryDialog
from valver_pnp.gui.component_table import ComponentTable
from valver_pnp.gui.property_panel import PropertyPanel
from valver_pnp.services.project_service import open_project, save_project

try:
    import fitz
except ModuleNotFoundError:  # pragma: no cover - GUI dependency path.
    fitz = None  # type: ignore[assignment]


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("VALVER PnP STUDIO")
        self.resize(1300, 850)
        self.project = Project()
        self.library = load_component_library()
        self.selected_entry = self.library[0]
        self.await_origin = False
        self.await_component = False
        self.canvas = CanvasView()
        self.canvas.clicked.connect(self._canvas_clicked)
        self.table = ComponentTable()
        self.props = PropertyPanel()
        self.left = QListWidget()
        for entry in self.library:
            self.left.addItem(entry.name)
        self.left.currentRowChanged.connect(self._select_library_row)
        self._build_layout()
        self._build_menus()
        self._build_toolbar()
        self._show_safety_message()

    def _build_layout(self) -> None:
        split = QSplitter()
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.addWidget(QLabel("Capas / Candidatos / Biblioteca Valver"))
        left_layout.addWidget(self.left)
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.addWidget(self.props)
        split.addWidget(left_widget)
        split.addWidget(self.canvas)
        split.addWidget(right_widget)
        split.setStretchFactor(1, 1)
        central = QWidget()
        central_layout = QVBoxLayout(central)
        central_layout.addWidget(split)
        central_layout.addWidget(self.table)
        self.setCentralWidget(central)
        self.setStatusBar(QStatusBar())

    def _build_menus(self) -> None:
        file_menu = self.menuBar().addMenu("Archivo")
        self.menuBar().addMenu("Editar")
        self.menuBar().addMenu("Ver")
        self.menuBar().addMenu("Detección")
        component_menu = self.menuBar().addMenu("Componentes")
        export_menu = self.menuBar().addMenu("Exportar")
        self.menuBar().addMenu("Ayuda")
        file_menu.addAction("Abrir diseño", self.open_design)
        file_menu.addAction("Guardar proyecto", self.save_project_dialog)
        file_menu.addAction("Abrir proyecto", self.open_project_dialog)
        component_menu.addAction("Abrir biblioteca", self.show_library)
        export_menu.addAction("CSV genérico", self.export_csv_dialog)

    def _build_toolbar(self) -> None:
        toolbar = QToolBar("Principal")
        self.addToolBar(toolbar)
        actions = [
            ("Abrir", self.open_design),
            ("Guardar proyecto", self.save_project_dialog),
            ("Zoom +", lambda: self.canvas.scale(1.2, 1.2)),
            ("Zoom -", lambda: self.canvas.scale(1 / 1.2, 1 / 1.2)),
            ("Ajustar", lambda: self.canvas.fitInView(self.canvas.scene().itemsBoundingRect())),
            ("Crear componente", self.create_component_mode),
            ("Definir origen", self.origin_mode),
            ("Biblioteca", self.show_library),
            ("Exportar", self.export_csv_dialog),
        ]
        for text, slot in actions:
            action = QAction(text, self)
            action.triggered.connect(slot)
            toolbar.addAction(action)

    def _show_safety_message(self) -> None:
        self.statusBar().showMessage(
            "Seguridad: probar primero con Step; comprobar origen, polaridad, rotaciones, "
            "alturas, feeders y boquillas."
        )

    def _select_library_row(self, row: int) -> None:
        if row < 0:
            return
        self.selected_entry = self.library[row]
        self.props.nozzle.setText(self.selected_entry.default_nozzle)
        self.props.value.setText("" if self.selected_entry.value == "editable" else self.selected_entry.value)
        self.props.pitch.setValue(self.selected_entry.tape_pitch_mm or 0)

    def open_design(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, "Abrir AI/PDF/SVG", "", "Diseños (*.pdf *.ai *.svg)")
        if not path:
            return
        design_path = Path(path)
        self.project.source_file = str(design_path)
        self.project.source_format = _source_format(design_path)
        if design_path.suffix.lower() in {".pdf", ".ai"}:
            self._open_pdf_like_design(design_path)
        else:
            QMessageBox.information(
                self,
                "SVG",
                "Importación SVG vectorial registrada; la previsualización detallada se ampliará.",
            )
        self.statusBar().showMessage(f"Diseño abierto: {design_path.name}")

    def _open_pdf_like_design(self, path: Path) -> None:
        if fitz is None:
            QMessageBox.warning(self, "PyMuPDF", "PyMuPDF no está instalado.")
            return
        doc = fitz.open(path)
        page = doc[0]
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        qpix = QPixmap()
        qpix.loadFromData(pix.tobytes("png"))
        self.canvas.show_pixmap(qpix)
        self.project.board_width = pdf_points_to_mm(page.rect.width)
        self.project.board_height = pdf_points_to_mm(page.rect.height)

    def origin_mode(self) -> None:
        self.await_origin = True
        self.await_component = False
        self.statusBar().showMessage("Haga clic para definir X=0, Y=0")

    def create_component_mode(self) -> None:
        self.await_component = True
        self.await_origin = False
        self.statusBar().showMessage("Haga clic para colocar el componente seleccionado")

    def _canvas_clicked(self, x: float, y: float) -> None:
        if self.await_origin:
            self.project.origin.source_x = x
            self.project.origin.source_y = y
            self.canvas.set_origin_marker(x, y)
            self.await_origin = False
            return
        if self.await_component:
            self._add_component_at(x, y)
            self.await_component = False

    def _add_component_at(self, x: float, y: float) -> None:
        component = self.selected_entry.to_component(self.props.designator.text(), x, y)
        component.rotation_deg = self.props.rot.value()
        component.value = self.props.value.text()
        component.feeder = self.props.feeder.text()
        component.nozzle = self.props.nozzle.text() or component.nozzle
        component.tape_pitch_mm = self.props.pitch.value() or component.tape_pitch_mm
        component.enabled = self.props.enabled.isChecked()
        if self.selected_entry.polarity_required:
            component.cathode_direction = "Confirmar en producción"
        self.project.components.append(component)
        self.canvas.add_component_marker(component)
        self.table.set_components(self.project.components)

    def show_library(self) -> None:
        ComponentLibraryDialog(self.library, self).exec()

    def save_project_dialog(self) -> None:
        path, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar proyecto",
            "proyecto.valverpnp",
            "Valver PnP (*.valverpnp)",
        )
        if path:
            save_project(self.project, Path(path))

    def open_project_dialog(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, "Abrir proyecto", "", "Valver PnP (*.valverpnp)")
        if path:
            self.project = open_project(Path(path))
            self.table.set_components(self.project.components)

    def export_csv_dialog(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "Exportar CSV genérico", "placements.csv", "CSV (*.csv)")
        if path:
            export_generic_csv(Path(path), self.project.components)
            QMessageBox.information(self, "CSV", "CSV genérico exportado.")


def _source_format(path: Path) -> SourceFormat:
    suffix = path.suffix.lower()
    if suffix == ".ai":
        return SourceFormat.AI
    if suffix == ".pdf":
        return SourceFormat.PDF
    if suffix == ".svg":
        return SourceFormat.SVG
    return SourceFormat.IMAGE
