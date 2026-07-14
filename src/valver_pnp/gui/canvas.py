from __future__ import annotations

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QPen, QPixmap
from PySide6.QtWidgets import (
    QGraphicsEllipseItem,
    QGraphicsPixmapItem,
    QGraphicsScene,
    QGraphicsView,
)

from valver_pnp.domain.models import PlacementComponent


class CanvasView(QGraphicsView):
    clicked = Signal(float, float)

    def __init__(self) -> None:
        super().__init__()
        self.setScene(QGraphicsScene(self))
        self.setDragMode(QGraphicsView.DragMode.ScrollHandDrag)
        self.origin_item: QGraphicsEllipseItem | None = None

    def wheelEvent(self, event) -> None:  # noqa: N802 - Qt override.
        factor = 1.15 if event.angleDelta().y() > 0 else 1 / 1.15
        self.scale(factor, factor)

    def mousePressEvent(self, event) -> None:  # noqa: N802 - Qt override.
        if event.button() == Qt.MouseButton.LeftButton:
            point = self.mapToScene(event.position().toPoint())
            self.clicked.emit(point.x(), point.y())
        super().mousePressEvent(event)

    def show_pixmap(self, pixmap: QPixmap) -> None:
        self.scene().clear()
        self.scene().addItem(QGraphicsPixmapItem(pixmap))
        self.fitInView(self.scene().itemsBoundingRect(), Qt.AspectRatioMode.KeepAspectRatio)

    def set_origin_marker(self, x: float, y: float) -> None:
        pen = QPen(Qt.GlobalColor.red)
        brush = QBrush(Qt.GlobalColor.red)
        self.origin_item = self.scene().addEllipse(x - 4, y - 4, 8, 8, pen, brush)

    def add_component_marker(self, component: PlacementComponent) -> None:
        pen = QPen(Qt.GlobalColor.blue)
        brush = QBrush(Qt.GlobalColor.cyan)
        size = max(component.package_length_mm or 2.0, component.package_width_mm or 2.0)
        item = QGraphicsEllipseItem(
            component.x_mm - size / 2,
            component.y_mm - size / 2,
            size,
            size,
        )
        item.setPen(pen)
        item.setBrush(brush)
        self.scene().addItem(item)
