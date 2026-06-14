from PySide6.QtCore import Qt, QMimeData, QRect
from PySide6.QtGui import QPainter, QColor, QPen, QBrush, QDrag
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QSizePolicy
import numpy as np
from .patterns import PATTERNS


class PatternPreviewWidget(QWidget):
    def __init__(self, pattern_name, cell_size=10, parent=None):
        super().__init__(parent)
        self.pattern_name = pattern_name
        self.pattern = PATTERNS[pattern_name]
        self.cell_size = cell_size
        self.rows = self.pattern.shape[0]
        self.cols = self.pattern.shape[1]
        self.setFixedSize(
            self.cols * self.cell_size + 2, self.rows * self.cell_size + 2
        )
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, False)
        painter.fillRect(self.rect(), QColor(240, 240, 240))

        pen = QPen(QColor(200, 200, 200))
        pen.setWidth(1)
        painter.setPen(pen)

        for i in range(self.cols + 1):
            x = int(i * self.cell_size)
            painter.drawLine(x, 0, x, self.height())
        for i in range(self.rows + 1):
            y = int(i * self.cell_size)
            painter.drawLine(0, y, self.width(), y)

        alive_brush = QBrush(QColor(0, 0, 0))
        painter.setBrush(alive_brush)
        alive_cells = np.argwhere(self.pattern)
        if alive_cells.size > 0:
            rects = [
                QRect(
                    int(col * self.cell_size),
                    int(row * self.cell_size),
                    self.cell_size,
                    self.cell_size,
                )
                for row, col in alive_cells
            ]
            painter.drawRects(rects)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            drag = QDrag(self)
            mime_data = QMimeData()
            mime_data.setText(self.pattern_name)
            drag.setMimeData(mime_data)
            drag.exec(Qt.DropAction.CopyAction)
