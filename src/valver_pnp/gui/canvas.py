from __future__ import annotations
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QPen, QPixmap
from PySide6.QtWidgets import QGraphicsEllipseItem, QGraphicsPixmapItem, QGraphicsScene, QGraphicsView
from valver_pnp.domain.models import PlacementComponent

class CanvasView(QGraphicsView):
    clicked = Signal(float, float)
    def __init__(self):
        super().__init__(); self.setScene(QGraphicsScene(self)); self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag); self.setRenderHints(self.renderHints()); self.origin_item=None
    def wheelEvent(self, event):
        factor=1.15 if event.angleDelta().y()>0 else 1/1.15; self.scale(factor,factor)
    def mousePressEvent(self, event):
        if event.button()==Qt.MouseButton.LeftButton:
            p=self.mapToScene(event.position().toPoint()); self.clicked.emit(p.x(), p.y())
        super().mousePressEvent(event)
    def show_pixmap(self, pixmap: QPixmap):
        self.scene().clear(); self.scene().addItem(QGraphicsPixmapItem(pixmap)); self.fitInView(self.scene().itemsBoundingRect(), Qt.AspectRatioMode.KeepAspectRatio)
    def set_origin_marker(self, x: float, y: float):
        pen=QPen(Qt.GlobalColor.red); brush=QBrush(Qt.GlobalColor.red); self.scene().addEllipse(x-3,y-3,6,6,pen,brush)
    def add_component_marker(self, comp: PlacementComponent):
        pen=QPen(Qt.GlobalColor.blue); brush=QBrush(Qt.GlobalColor.cyan); item=QGraphicsEllipseItem(comp.x_mm-1, comp.y_mm-1, 2, 2); item.setPen(pen); item.setBrush(brush); self.scene().addItem(item)
