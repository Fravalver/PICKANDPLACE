from __future__ import annotations
from pathlib import Path
import fitz
from PySide6.QtGui import QAction, QPixmap
from PySide6.QtWidgets import QFileDialog, QLabel, QListWidget, QMainWindow, QMessageBox, QSplitter, QStatusBar, QToolBar, QVBoxLayout, QWidget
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

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__(); self.setWindowTitle("VALVER PnP STUDIO"); self.resize(1300,850); self.project=Project(); self.library=load_component_library(); self.selected_entry=self.library[0]; self.await_origin=False; self.await_component=False
        self.canvas=CanvasView(); self.canvas.clicked.connect(self._canvas_clicked); self.table=ComponentTable(); self.props=PropertyPanel(); self.left=QListWidget(); [self.left.addItem(e.name) for e in self.library]; self.left.currentRowChanged.connect(self._select_lib)
        split=QSplitter(); leftw=QWidget(); lv=QVBoxLayout(leftw); lv.addWidget(QLabel("Capas / Candidatos / Biblioteca Valver")); lv.addWidget(self.left); right=QWidget(); rv=QVBoxLayout(right); rv.addWidget(self.props); split.addWidget(leftw); split.addWidget(self.canvas); split.addWidget(right); split.setStretchFactor(1,1)
        central=QWidget(); cv=QVBoxLayout(central); cv.addWidget(split); cv.addWidget(self.table); self.setCentralWidget(central); self.setStatusBar(QStatusBar()); self._menus(); self._toolbar(); self._safety()
    def _menus(self):
        for m in ["Archivo","Editar","Ver","Detección","Componentes","Exportar","Ayuda"]: self.menuBar().addMenu(m)
        self.menuBar().actions()[0].menu().addAction("Abrir diseño", self.open_design); self.menuBar().actions()[0].menu().addAction("Guardar proyecto", self.save_project); self.menuBar().actions()[0].menu().addAction("Abrir proyecto", self.open_project)
        self.menuBar().actions()[4].menu().addAction("Abrir biblioteca", self.show_library); self.menuBar().actions()[5].menu().addAction("CSV genérico", self.export_csv)
    def _toolbar(self):
        tb=QToolBar("Principal"); self.addToolBar(tb)
        for text, slot in [("Abrir",self.open_design),("Guardar proyecto",self.save_project),("Zoom +",lambda:self.canvas.scale(1.2,1.2)),("Zoom -",lambda:self.canvas.scale(1/1.2,1/1.2)),("Ajustar",lambda:self.canvas.fitInView(self.canvas.scene().itemsBoundingRect())),("Crear componente",self.create_component_mode),("Definir origen",self.origin_mode),("Biblioteca",self.show_library),("Exportar",self.export_csv)]:
            a=QAction(text,self); a.triggered.connect(slot); tb.addAction(a)
    def _safety(self): self.statusBar().showMessage("Seguridad: probar primero con Step, comprobar origen, polaridad, rotaciones, alturas, feeders y boquillas.")
    def _select_lib(self,row:int):
        if row>=0: self.selected_entry=self.library[row]; self.props.nozzle.setText(self.selected_entry.default_nozzle); self.props.value.setText(self.selected_entry.value); self.props.pitch.setValue(self.selected_entry.tape_pitch_mm or 0)
    def open_design(self):
        path,_=QFileDialog.getOpenFileName(self,"Abrir AI/PDF/SVG", "", "Diseños (*.pdf *.ai *.svg)")
        if not path: return
        p=Path(path); self.project.source_file=str(p); self.project.source_format=SourceFormat(p.suffix[1:].upper() if p.suffix.lower()!='.ai' else 'AI')
        if p.suffix.lower() in {'.pdf','.ai'}:
            doc=fitz.open(p); page=doc[0]; pix=page.get_pixmap(matrix=fitz.Matrix(2,2)); qpix=QPixmap(); qpix.loadFromData(pix.tobytes("png")); self.canvas.show_pixmap(qpix); self.project.board_width=pdf_points_to_mm(page.rect.width); self.project.board_height=pdf_points_to_mm(page.rect.height)
        else: QMessageBox.information(self,"SVG", "Importación SVG vectorial registrada; la previsualización detallada se ampliará en la siguiente fase.")
        self.statusBar().showMessage(f"Diseño abierto: {p.name}. Tamaño aprox: {self.project.board_width} x {self.project.board_height} mm")
    def origin_mode(self): self.await_origin=True; self.await_component=False; self.statusBar().showMessage("Haga clic para definir X=0, Y=0")
    def create_component_mode(self): self.await_component=True; self.await_origin=False; self.statusBar().showMessage("Haga clic para colocar el componente seleccionado")
    def _canvas_clicked(self,x:float,y:float):
        if self.await_origin: self.project.origin.source_x=x; self.project.origin.source_y=y; self.canvas.set_origin_marker(x,y); self.await_origin=False; return
        if self.await_component:
            comp=self.selected_entry.to_component(self.props.designator.text(), self.props.x.value() or x, self.props.y.value() or y); comp.rotation_deg=self.props.rot.value(); comp.value=self.props.value.text(); comp.feeder=self.props.feeder.text(); comp.nozzle=self.props.nozzle.text() or comp.nozzle; comp.tape_pitch_mm=self.props.pitch.value() or comp.tape_pitch_mm; comp.cathode_direction="Confirmar en producción" if self.selected_entry.polarity_required else ""; self.project.components.append(comp); self.canvas.add_component_marker(comp); self.table.set_components(self.project.components); self.await_component=False
    def show_library(self): ComponentLibraryDialog(self.library,self).exec()
    def save_project(self):
        path,_=QFileDialog.getSaveFileName(self,"Guardar proyecto", "proyecto.valverpnp", "Valver PnP (*.valverpnp)");
        if path: save_project(self.project, Path(path))
    def open_project(self):
        path,_=QFileDialog.getOpenFileName(self,"Abrir proyecto", "", "Valver PnP (*.valverpnp)");
        if path: self.project=open_project(Path(path)); self.table.set_components(self.project.components)
    def export_csv(self):
        path,_=QFileDialog.getSaveFileName(self,"Exportar CSV genérico", "placements.csv", "CSV (*.csv)");
        if path: export_generic_csv(Path(path), self.project.components); QMessageBox.information(self,"CSV", "CSV genérico exportado.")
