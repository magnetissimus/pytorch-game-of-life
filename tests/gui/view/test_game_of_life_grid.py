"""
Unit tests for GameOfLifeGrid with full test coverage.
"""

import os
import sys
import unittest
from unittest.mock import MagicMock, patch
import numpy as np

os.environ['QT_QPA_PLATFORM'] = 'offscreen'

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QPointF, Qt, QMimeData, QPoint, QRect
from PySide6.QtGui import QMouseEvent, QDropEvent, QPainter, QPen, QBrush, QColor

from pytorch_game_of_life.gui.view.game_of_life_grid import GameOfLifeGrid


class TestGameOfLifeGrid(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(sys.argv)

    def test_init_default_values(self):
        grid = GameOfLifeGrid(None)
        self.assertEqual(grid.rows, 100)
        self.assertEqual(grid.cols, 100)
        self.assertEqual(grid.cell_size, 5)
        self.assertEqual(grid.grid.shape, (100, 100))
        self.assertTrue(np.all(grid.grid == False))
        self.assertEqual(grid.width(), 500)
        self.assertEqual(grid.height(), 500)
        self.assertTrue(grid.acceptDrops())
        self.assertIsNone(grid._drag_button)

    def test_init_custom_values(self):
        grid = GameOfLifeGrid(None, rows=50, cols=30, cell_size=10)
        self.assertEqual(grid.rows, 50)
        self.assertEqual(grid.cols, 30)
        self.assertEqual(grid.cell_size, 10)
        self.assertEqual(grid.grid.shape, (50, 30))
        self.assertEqual(grid.width(), 300)
        self.assertEqual(grid.height(), 500)

    def test_set_grid_valid(self):
        grid = GameOfLifeGrid(None)
        new_grid = np.ones((20, 20), dtype=bool)
        grid.set_grid(new_grid, cell_size=8)
        self.assertEqual(grid.rows, 20)
        self.assertEqual(grid.cols, 20)
        self.assertEqual(grid.cell_size, 8)
        self.assertEqual(grid.width(), 160)
        self.assertEqual(grid.height(), 160)
        np.testing.assert_array_equal(grid.grid, new_grid)

    def test_set_grid_invalid_ndim(self):
        grid = GameOfLifeGrid(None)
        original_grid = grid.grid.copy()
        invalid_grid = np.array([1, 2, 3])
        grid.set_grid(invalid_grid, cell_size=8)
        np.testing.assert_array_equal(grid.grid, original_grid)
        self.assertEqual(grid.cell_size, 5)

    @patch('pytorch_game_of_life.gui.view.game_of_life_grid.QPainter')
    def test_paintEvent_empty_grid(self, mock_qpainter):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        mock_painter = MagicMock()
        mock_qpainter.return_value = mock_painter

        mock_rect = MagicMock()
        mock_painter.rect.return_value = mock_rect

        event = MagicMock()
        grid.paintEvent(event)

        mock_qpainter.assert_called_once_with(grid)
        mock_painter.setRenderHint.assert_called_once()
        mock_painter.fillRect.assert_called_once()
        mock_painter.setPen.assert_called_once()
        self.assertEqual(mock_painter.drawLine.call_count, 22)
        mock_painter.setBrush.assert_called_once()
        mock_painter.drawRects.assert_not_called()

    @patch('pytorch_game_of_life.gui.view.game_of_life_grid.QPainter')
    def test_paintEvent_with_alive_cells(self, mock_qpainter):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid.grid[1, 1] = True
        grid.grid[5, 5] = True

        mock_painter = MagicMock()
        mock_qpainter.return_value = mock_painter

        mock_rect = MagicMock()
        mock_painter.rect.return_value = mock_rect

        event = MagicMock()
        grid.paintEvent(event)

        mock_painter.setBrush.assert_called_once()
        mock_painter.drawRects.assert_called_once()
        rects = mock_painter.drawRects.call_args[0][0]
        self.assertEqual(len(rects), 2)

    @patch('pytorch_game_of_life.gui.view.game_of_life_grid.QPainter')
    @patch('pytorch_game_of_life.gui.view.game_of_life_grid.QPen')
    @patch('pytorch_game_of_life.gui.view.game_of_life_grid.QBrush')
    @patch('pytorch_game_of_life.gui.view.game_of_life_grid.QColor')
    def test_paintEvent_pen_and_colors(
        self, mock_qcolor, mock_qbrush, mock_qpen, mock_qpainter
    ):
        grid = GameOfLifeGrid(None, rows=2, cols=2, cell_size=10)
        mock_painter = MagicMock()
        mock_qpainter.return_value = mock_painter

        mock_rect = MagicMock()
        mock_painter.rect.return_value = mock_rect

        event = MagicMock()
        grid.paintEvent(event)

        mock_qpen.assert_called_once()
        mock_painter.setPen.assert_called_once()
        mock_qbrush.assert_called_once()
        mock_qcolor.assert_called()

    def test_mouse_press_left_button(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        event = MagicMock()
        event.button.return_value = Qt.MouseButton.LeftButton
        event.position.return_value = QPointF(15, 15)
        grid.mousePressEvent(event)
        mock_slot.assert_called_once_with(1, 1, True)
        self.assertEqual(grid._drag_button, Qt.MouseButton.LeftButton)

    def test_mouse_press_right_button(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid.grid[1, 1] = True
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        event = MagicMock()
        event.button.return_value = Qt.MouseButton.RightButton
        event.position.return_value = QPointF(15, 15)
        grid.mousePressEvent(event)
        mock_slot.assert_called_once_with(1, 1, False)
        self.assertEqual(grid._drag_button, Qt.MouseButton.RightButton)

    def test_mouse_press_middle_button(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        event = MagicMock()
        event.button.return_value = Qt.MouseButton.MiddleButton
        event.position.return_value = QPointF(15, 15)
        grid.mousePressEvent(event)
        mock_slot.assert_not_called()
        self.assertIsNone(grid._drag_button)

    def test_mouse_press_out_of_bounds(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        event = MagicMock()
        event.button.return_value = Qt.MouseButton.LeftButton
        event.position.return_value = QPointF(150, 150)
        grid.mousePressEvent(event)
        mock_slot.assert_not_called()

    def test_mouse_move_with_drag_left(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid._drag_button = Qt.MouseButton.LeftButton
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        event = MagicMock()
        event.position.return_value = QPointF(25, 25)
        event.buttons.return_value = Qt.MouseButton.LeftButton
        grid.mouseMoveEvent(event)
        mock_slot.assert_called_once_with(2, 2, True)

    def test_mouse_move_with_drag_right(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid.grid[2, 2] = True
        grid._drag_button = Qt.MouseButton.RightButton
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        event = MagicMock()
        event.position.return_value = QPointF(25, 25)
        event.buttons.return_value = Qt.MouseButton.RightButton
        grid.mouseMoveEvent(event)
        mock_slot.assert_called_once_with(2, 2, False)

    def test_mouse_move_without_drag(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid._drag_button = None
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        event = MagicMock()
        event.position.return_value = QPointF(25, 25)
        event.buttons.return_value = Qt.MouseButton.NoButton
        grid.mouseMoveEvent(event)
        mock_slot.assert_not_called()

    def test_mouse_move_with_wrong_drag_button(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid._drag_button = Qt.MouseButton.LeftButton
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        event = MagicMock()
        event.position.return_value = QPointF(25, 25)
        event.buttons.return_value = Qt.MouseButton.RightButton
        grid.mouseMoveEvent(event)
        mock_slot.assert_not_called()

    def test_mouse_release_left_button(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid._drag_button = Qt.MouseButton.LeftButton
        event = MagicMock()
        event.button.return_value = Qt.MouseButton.LeftButton
        grid.mouseReleaseEvent(event)
        self.assertIsNone(grid._drag_button)

    def test_mouse_release_right_button(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid._drag_button = Qt.MouseButton.RightButton
        event = MagicMock()
        event.button.return_value = Qt.MouseButton.RightButton
        grid.mouseReleaseEvent(event)
        self.assertIsNone(grid._drag_button)

    def test_mouse_release_other_button(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid._drag_button = Qt.MouseButton.LeftButton
        event = MagicMock()
        event.button.return_value = Qt.MouseButton.MiddleButton
        grid.mouseReleaseEvent(event)
        self.assertEqual(grid._drag_button, Qt.MouseButton.LeftButton)

    def test_handle_mouse_event_toggles_cell_left(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid.grid[3, 4] = False
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        grid._drag_button = Qt.MouseButton.LeftButton
        event = MagicMock()
        event.position.return_value = QPointF(45, 35)
        grid._handle_mouse_event(event)
        mock_slot.assert_called_once_with(3, 4, True)

    def test_handle_mouse_event_toggles_cell_right(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid.grid[3, 4] = True
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        grid._drag_button = Qt.MouseButton.RightButton
        event = MagicMock()
        event.position.return_value = QPointF(45, 35)
        grid._handle_mouse_event(event)
        mock_slot.assert_called_once_with(3, 4, False)

    def test_handle_mouse_event_no_emit_if_same_value(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        grid.grid[3, 4] = False
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        grid._drag_button = Qt.MouseButton.RightButton
        event = MagicMock()
        event.position.return_value = QPointF(45, 35)
        grid._handle_mouse_event(event)
        mock_slot.assert_not_called()

    def test_handle_mouse_event_out_of_bounds(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        mock_slot = MagicMock()
        grid.pixel_clicked.connect(mock_slot)
        grid._drag_button = Qt.MouseButton.LeftButton
        event = MagicMock()
        event.position.return_value = QPointF(150, 150)
        grid._handle_mouse_event(event)
        mock_slot.assert_not_called()

    def test_dragEnterEvent_with_text(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        event = MagicMock()
        mime_data = MagicMock()
        mime_data.hasText.return_value = True
        event.mimeData.return_value = mime_data
        grid.dragEnterEvent(event)
        event.acceptProposedAction.assert_called_once()

    def test_dragEnterEvent_without_text(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        event = MagicMock()
        mime_data = MagicMock()
        mime_data.hasText.return_value = False
        event.mimeData.return_value = mime_data
        grid.dragEnterEvent(event)
        event.acceptProposedAction.assert_not_called()

    def test_dropEvent_with_text(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        mock_slot = MagicMock()
        grid.pattern_placed.connect(mock_slot)
        event = MagicMock()
        mime_data = MagicMock()
        mime_data.hasText.return_value = True
        mime_data.text.return_value = "Glider"
        event.mimeData.return_value = mime_data
        event.position.return_value = QPointF(15, 15)
        grid.dropEvent(event)
        mock_slot.assert_called_once_with("Glider", 1, 1)
        event.acceptProposedAction.assert_called_once()

    def test_dropEvent_without_text(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        event = MagicMock()
        mime_data = MagicMock()
        mime_data.hasText.return_value = False
        event.mimeData.return_value = mime_data
        grid.dropEvent(event)
        event.ignore.assert_called_once()

    def test_dropEvent_out_of_bounds(self):
        grid = GameOfLifeGrid(None, rows=10, cols=10, cell_size=10)
        mock_slot = MagicMock()
        grid.pattern_placed.connect(mock_slot)
        event = MagicMock()
        mime_data = MagicMock()
        mime_data.hasText.return_value = True
        mime_data.text.return_value = "Glider"
        event.mimeData.return_value = mime_data
        event.position.return_value = QPointF(150, 150)
        grid.dropEvent(event)
        mock_slot.assert_called_once_with("Glider", 15, 15)
        event.acceptProposedAction.assert_called_once()


if __name__ == "__main__":
    unittest.main()
