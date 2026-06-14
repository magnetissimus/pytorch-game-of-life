from __future__ import annotations
from typing import TYPE_CHECKING
import numpy as np
from PySide6.QtCore import QObject, Signal
from pytorch_game_of_life.gui.view.patterns import PATTERNS

if TYPE_CHECKING:
    from pytorch_game_of_life.gui.model.game_of_life_model import GameOfLifeModel


class GameOfLifeViewModel(QObject):
    """ViewModel that mediates between the view and the Game of Life model."""

    grid_updated = Signal(np.ndarray, int)

    def __init__(self, model: GameOfLifeModel) -> None:
        """
        Initialize the ViewModel with a model.

        Args:
            model: The GameOfLifeModel instance to control
        """
        super().__init__()
        self.model = model
        self.model.grid_updated.connect(self._on_model_updated)

    def initialize_grid(self, rows: int, cols: int, cell_size: int) -> None:
        """
        Initialize the grid with specified dimensions and cell size.

        Args:
            rows: Number of rows
            cols: Number of columns
            cell_size: Size of each cell in pixels
        """
        self.model.resize_grid(rows, cols)
        self.model.set_cell_size(cell_size)

    def on_random_clicked(self) -> None:
        """Generate a random grid."""
        self.model.generate_random_grid()

    def on_start_clicked(self) -> None:
        """Start the simulation."""
        self.model.start_simulation()

    def on_stop_clicked(self) -> None:
        """Stop the simulation."""
        self.model.stop_simulation()

    def on_horizontal_changed(self, value: int) -> None:
        """
        Handle horizontal dimension change.

        Args:
            value: New number of columns
        """
        if value > 0:
            self.model.resize_grid(self.model.rows, value)

    def on_vertical_changed(self, value: int) -> None:
        """
        Handle vertical dimension change.

        Args:
            value: New number of rows
        """
        if value > 0:
            self.model.resize_grid(value, self.model.cols)

    def on_pixel_size_changed(self, value: int) -> None:
        """
        Handle pixel size change.

        Args:
            value: New cell size in pixels
        """
        if value > 0:
            self.model.set_cell_size(value)

    def on_frequency_changed(self, value: float) -> None:
        """
        Handle simulation frequency change.

        Args:
            value: New frequency in Hz
        """
        if value > 0:
            interval_ms = max(1, int(1000 / value))
            self.model.set_simulation_interval(interval_ms)
        else:
            self.model.stop_simulation()

    def set_pixel(self, row: int, col: int, value: bool) -> None:
        """
        Set the state of a specific pixel.

        Args:
            row: Row index
            col: Column index
            value: New state of the pixel
        """
        self.model.set_pixel(row, col, value)

    def _on_model_updated(self, grid: np.ndarray, cell_size: int) -> None:
        """
        Forward model updates to the view.

        Args:
            grid: Updated grid from the model
            cell_size: Current cell size
        """
        self.grid_updated.emit(grid, cell_size)

    def on_clear_clicked(self) -> None:
        """Clear the grid."""
        self.model.clear_grid()

    def place_pattern(self, pattern_name, row, col):
        pattern = PATTERNS[pattern_name]
        pattern_rows, pattern_cols = pattern.shape
        for r in range(pattern_rows):
            for c in range(pattern_cols):
                grid_row = row + r
                grid_col = col + c
                if 0 <= grid_row < self.model.rows and 0 <= grid_col < self.model.cols:
                    self.model.set_pixel(grid_row, grid_col, pattern[r, c])
