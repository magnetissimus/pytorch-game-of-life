from PySide6.QtWidgets import QApplication
from pytorch_game_of_life.gui.model.game_of_life_model import GameOfLifeModel
from pytorch_game_of_life.gui.viewmodel.game_of_life_viewmodel import (
    GameOfLifeViewModel,
)
from pytorch_game_of_life.gui.view.main_window import MainWindow
import sys


def run_application():
    """Main application entry point (testable)."""
    app = QApplication([])
    model = GameOfLifeModel()
    viewmodel = GameOfLifeViewModel(model)
    window = MainWindow(viewmodel)
    window.show()
    result = app.exec()
    model.cleanup()
    return result


if __name__ == "__main__":  # pragma: no cover
    sys.exit(run_application())  # pragma: no cover
