import os
import sys
import unittest

os.environ['QT_QPA_PLATFORM'] = 'offscreen'

from PySide6.QtWidgets import QApplication, QMainWindow

from pytorch_game_of_life.gui.ui.main_window import Ui_MainWindow


class TestUiMainWindow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication(sys.argv)

    @classmethod
    def tearDownClass(cls):
        pass

    def test_setupUi_creates_all_widgets(self):
        window = QMainWindow()
        ui = Ui_MainWindow()
        ui.setupUi(window)

        self.assertIsNotNone(ui.centralwidget)
        self.assertIsNotNone(ui.gridLayout_2)
        self.assertIsNotNone(ui.gridLayout)
        self.assertIsNotNone(ui.widget)
        self.assertIsNotNone(ui.verticalLayout_2)
        self.assertIsNotNone(ui.button_random)
        self.assertIsNotNone(ui.button_clear)
        self.assertIsNotNone(ui.formLayout)
        self.assertIsNotNone(ui.size_pxl)
        self.assertIsNotNone(ui.horizontal_pxl)
        self.assertIsNotNone(ui.vertical_pxl)
        self.assertIsNotNone(ui.frequency_hz)
        self.assertIsNotNone(ui.button_start)
        self.assertIsNotNone(ui.button_stop)
        self.assertIsNotNone(ui.menubar)
        self.assertIsNotNone(ui.statusbar)

    def test_setupUi_sets_window_title(self):
        window = QMainWindow()
        ui = Ui_MainWindow()
        ui.setupUi(window)
        self.assertEqual(window.windowTitle(), "MainWindow")

    def test_setupUi_sets_button_texts(self):
        window = QMainWindow()
        ui = Ui_MainWindow()
        ui.setupUi(window)
        self.assertEqual(ui.button_random.text(), "Random")
        self.assertEqual(ui.button_clear.text(), "Clear")
        self.assertEqual(ui.button_start.text(), "Start")
        self.assertEqual(ui.button_stop.text(), "Stop")

    def test_setupUi_sets_label_texts(self):
        window = QMainWindow()
        ui = Ui_MainWindow()
        ui.setupUi(window)
        self.assertEqual(ui.label_size_pxl.text(), "pixel size")
        self.assertEqual(ui.label_horizontal_pxl.text(), "horizontal pixel")
        self.assertEqual(ui.label_vertical_pxl.text(), "vertical pixel")
        self.assertEqual(ui.label_3.text(), "frequency (Hz)")


if __name__ == "__main__":
    unittest.main()
