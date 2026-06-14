from __future__ import annotations
from typing import TYPE_CHECKING
import numpy as np
import numpy.typing as npt
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QPainter, QColor, QPen, QBrush, QMouseEvent, QPaintEvent

if TYPE_CHECKING:
    from PySide6.QtWidgets import QWidget


class GameOfLifeGrid(QWidget):
    """
    Widget that displays a Game of Life grid and handles user interaction.

    Emits pixel_clicked signal when a cell is clicked or dragged.
    """

    pixel_clicked = Signal(int, int, bool)
    pattern_placed = Signal(str, int, int)

    def __init__(
        self,
        parent: QWidget | None,
        rows: int = 100,
        cols: int = 100,
        cell_size: int = 5,
    ) -> None:
        """
        Initialize the grid widget.

        Args:
            parent: Parent widget
            rows: Number of rows in the grid
            cols: Number of columns in the grid
            cell_size: Size of each cell in pixels
        """
        super().__init__(parent)
        self.grid: npt.NDArray[np.bool_] = np.zeros((rows, cols), dtype=bool)
        self.rows = rows
        self.cols = cols
        self.cell_size = cell_size
        self.setFixedSize(cols * cell_size, rows * cell_size)
        self.setMouseTracking(True)
        self._drag_button: Qt.MouseButton | None = None
        self.setAcceptDrops(True)

    def set_grid(self, grid: np.ndarray, cell_size: int) -> None:
        """
        Update the grid and cell size.

        Args:
            grid: New grid as a 2D numpy array of booleans
            cell_size: New cell size in pixels
        """
        if grid.ndim != 2:
            return

        self.grid = grid
        self.cell_size = cell_size
        self.rows = grid.shape[0]
        self.cols = grid.shape[1]
        self.setFixedSize(self.cols * self.cell_size, self.rows * self.cell_size)
        self.update()

    def paintEvent(self, event: QPaintEvent) -> None:
        """
        Paint the grid and alive cells.

        Args:
            event: Paint event
        """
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
        alive_cells = np.argwhere(self.grid)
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

    def mousePressEvent(self, event: QMouseEvent) -> None:
        """
        Handle mouse press events for cell editing.

        Args:
            event: Mouse press event
        """
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_button = Qt.MouseButton.LeftButton
            self._handle_mouse_event(event)
        elif event.button() == Qt.MouseButton.RightButton:
            self._drag_button = Qt.MouseButton.RightButton
            self._handle_mouse_event(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        """
        Handle mouse move events for drag editing.

        Args:
            event: Mouse move event
        """
        if self._drag_button is not None and event.buttons() & self._drag_button:
            self._handle_mouse_event(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        """
        Handle mouse release events.

        Args:
            event: Mouse release event
        """
        if event.button() in (
            Qt.MouseButton.LeftButton,
            Qt.MouseButton.RightButton,
        ):
            self._drag_button = None

    def _handle_mouse_event(self, event: QMouseEvent) -> None:
        """
        Handle mouse event to toggle cell state.

        Args:
            event: Mouse event
        """
        col = int(event.position().x() // self.cell_size)
        row = int(event.position().y() // self.cell_size)
        if 0 <= row < self.rows and 0 <= col < self.cols:
            value = self._drag_button == Qt.MouseButton.LeftButton
            if self.grid[row, col] != value:
                self.pixel_clicked.emit(row, col, value)

    def dragEnterEvent(self, event):
        if event.mimeData().hasText():
            event.acceptProposedAction()

    def dropEvent(self, event):
        if event.mimeData().hasText():
            pattern_name = event.mimeData().text()
            pos = event.position()
            col = int(pos.x() // self.cell_size)
            row = int(pos.y() // self.cell_size)
            self.pattern_placed.emit(pattern_name, row, col)
            event.acceptProposedAction()
        else:
            event.ignore()
