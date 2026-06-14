"""
Unit tests for PatternPreviewWidget with full test coverage.
"""

import os
import sys
import unittest
from unittest.mock import MagicMock, patch
import numpy as np

os.environ['QT_QPA_PLATFORM'] = 'offscreen'

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt, QMimeData, QPointF
from PySide6.QtGui import QMouseEvent

from pytorch_game_of_life.gui.view.pattern_preview import PatternPreviewWidget


class TestPatternPreviewWidget(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(sys.argv)

    def test_init_default_values(self):
        widget = PatternPreviewWidget("Block")
        self.assertEqual(widget.pattern_name, "Block")
        self.assertEqual(widget.pattern.shape, (2, 2))
        self.assertEqual(widget.cell_size, 10)
        self.assertEqual(widget.rows, 2)
        self.assertEqual(widget.cols, 2)
        self.assertEqual(widget.width(), 22)
        self.assertEqual(widget.height(), 22)

    def test_init_custom_cell_size(self):
        widget = PatternPreviewWidget("Block", cell_size=15)
        self.assertEqual(widget.cell_size, 15)
        self.assertEqual(widget.width(), 32)
        self.assertEqual(widget.height(), 32)

    def test_init_different_pattern(self):
        widget = PatternPreviewWidget("Glider")
        self.assertEqual(widget.pattern_name, "Glider")
        self.assertEqual(widget.pattern.shape, (3, 3))
        self.assertEqual(widget.rows, 3)
        self.assertEqual(widget.cols, 3)

    @patch('pytorch_game_of_life.gui.view.pattern_preview.QPainter')
    def test_paintEvent(self, mock_qpainter):
        widget = PatternPreviewWidget("Block", cell_size=10)
        mock_painter = MagicMock()
        mock_qpainter.return_value = mock_painter

        event = MagicMock()
        widget.paintEvent(event)

        mock_qpainter.assert_called_once_with(widget)
        mock_painter.setRenderHint.assert_called_once()
        mock_painter.fillRect.assert_called_once()
        mock_painter.setPen.assert_called_once()
        self.assertEqual(mock_painter.drawLine.call_count, 6)
        mock_painter.setBrush.assert_called_once()
        mock_painter.drawRects.assert_called_once()

    @patch('pytorch_game_of_life.gui.view.pattern_preview.QDrag')
    @patch('pytorch_game_of_life.gui.view.pattern_preview.QMimeData')
    def test_mousePressEvent_left_button(self, mock_qmimedata, mock_qdrag):
        widget = PatternPreviewWidget("Block")
        mock_drag = MagicMock()
        mock_qdrag.return_value = mock_drag

        mock_mime_data = MagicMock()
        mock_qmimedata.return_value = mock_mime_data

        event = MagicMock()
        event.button.return_value = Qt.MouseButton.LeftButton

        widget.mousePressEvent(event)

        mock_qdrag.assert_called_once_with(widget)
        mock_qmimedata.assert_called_once()
        mock_mime_data.setText.assert_called_once_with("Block")
        mock_drag.setMimeData.assert_called_once_with(mock_mime_data)
        mock_drag.exec.assert_called_once_with(Qt.DropAction.CopyAction)

    def test_mousePressEvent_right_button(self):
        widget = PatternPreviewWidget("Block")
        mock_qdrag = MagicMock()
        with patch('pytorch_game_of_life.gui.view.pattern_preview.QDrag', mock_qdrag):
            event = MagicMock()
            event.button.return_value = Qt.MouseButton.RightButton
            widget.mousePressEvent(event)
            mock_qdrag.assert_not_called()

    def test_mousePressEvent_middle_button(self):
        widget = PatternPreviewWidget("Block")
        mock_qdrag = MagicMock()
        with patch('pytorch_game_of_life.gui.view.pattern_preview.QDrag', mock_qdrag):
            event = MagicMock()
            event.button.return_value = Qt.MouseButton.MiddleButton
            widget.mousePressEvent(event)
            mock_qdrag.assert_not_called()


if __name__ == "__main__":
    unittest.main()
