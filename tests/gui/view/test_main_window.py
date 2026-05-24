import os
import sys
import unittest
from unittest.mock import MagicMock

os.environ['QT_QPA_PLATFORM'] = 'offscreen'

from PySide6.QtWidgets import QApplication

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


if __name__ == "__main__":
    unittest.main()
