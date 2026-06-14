import os
import sys
import unittest
from unittest.mock import MagicMock, patch

from pytorch_game_of_life.gui.view.patterns import PATTERNS

os.environ['QT_QPA_PLATFORM'] = 'offscreen'

from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtWidgets import QApplication, QScrollArea

from pytorch_game_of_life.gui.view.main_window import MainWindow


class TestMainWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(sys.argv)

    @classmethod
    def tearDownClass(cls):
        pass

    def test_initialization(self):
        mock_viewmodel = MagicMock()
        window = MainWindow(mock_viewmodel)
        self.assertIsNotNone(window)
        self.assertEqual(window.viewmodel, mock_viewmodel)

    def test_signal_connections(self):
        mock_viewmodel = MagicMock()
        window = MainWindow(mock_viewmodel)
        window.ui.size_pxl.setValue(3)
        mock_viewmodel.on_pixel_size_changed.assert_called_once_with(3)

    def test_pattern_palette_setup(self):
        mock_viewmodel = MagicMock()
        window = MainWindow(mock_viewmodel)
        self.assertIsNotNone(window.pattern_scroll)
        self.assertIsNotNone(window.pattern_container)
        self.assertIsNotNone(window.pattern_layout)
        self.assertEqual(window.pattern_layout.count(), len(PATTERNS))

    @patch('pytorch_game_of_life.gui.view.main_window.Ui_MainWindow')
    def test_widget_drag_dop_layout_cleared(self, mock_ui_class):
        mock_ui = MagicMock()
        real_widget = QWidget()
        real_widget.setLayout(QVBoxLayout())
        mock_ui.widget_drag_dop = real_widget
        mock_ui.centralwidget = MagicMock()
        mock_ui.centralwidget.layout.return_value = MagicMock()
        mock_ui.gridLayout = MagicMock()
        mock_size_hint = MagicMock()
        mock_size_hint.height.return_value = 100
        mock_ui.verticalLayout_2 = MagicMock()
        mock_ui.verticalLayout_2.sizeHint.return_value = mock_size_hint
        mock_ui.size_pxl = MagicMock()
        mock_ui.horizontal_pxl = MagicMock()
        mock_ui.vertical_pxl = MagicMock()
        mock_ui.frequency_hz = MagicMock()
        mock_ui.frequency_hz.value = MagicMock(return_value=10.0)
        mock_ui.button_random = MagicMock()
        mock_ui.button_clear = MagicMock()
        mock_ui.button_start = MagicMock()
        mock_ui.button_stop = MagicMock()
        mock_ui.widget = MagicMock()
        mock_ui_class.return_value = mock_ui

        mock_viewmodel = MagicMock()
        window = MainWindow(mock_viewmodel)
        self.assertIsNotNone(window.pattern_scroll)


if __name__ == "__main__":
    unittest.main()
