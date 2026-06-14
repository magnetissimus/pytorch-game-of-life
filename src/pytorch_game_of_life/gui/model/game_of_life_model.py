from __future__ import annotations
from typing import Optional
from PySide6.QtCore import QObject, Signal, QThread, QMetaObject, Qt, Q_ARG
import numpy as np
import numpy.typing as npt
import torch
from pytorch_game_of_life.gui.model.simulation_worker import SimulationWorker
from pytorch_game_of_life import ruleset


class GridWorker(QObject):
    """Worker class for generating random grids in a separate thread."""

    finished = Signal(np.ndarray)

    def __init__(self, rows: int, cols: int) -> None:
        """
        Initialize the grid worker.

        Args:
            rows: Number of rows in the grid
            cols: Number of columns in the grid
        """
        super().__init__(None)
        self.rows = rows
        self.cols = cols

    def run(self) -> None:
        """Generate a random grid and emit it via the finished signal."""
        grid: npt.NDArray[np.bool_] = np.random.choice(
            [False, True], size=(self.rows, self.cols), p=[0.85, 0.15]
        )
        self.finished.emit(grid)


class GameOfLifeModel(QObject):
    """
    ViewModel for the Game of Life simulation.
    Manages the grid state and simulation logic.
    """

    grid_updated = Signal(np.ndarray, int)

    def __init__(self, rows: int = 100, cols: int = 100, cell_size: int = 5) -> None:
        """
        Initialize the Game of Life model.

        Args:
            rows: Number of rows in the grid
            cols: Number of columns in the grid
            cell_size: Size of each cell in pixels
        """
        super().__init__()
        self.rows = rows
        self.cols = cols
        self.cell_size = cell_size
        self.grid: npt.NDArray[np.bool_] = np.zeros((self.rows, self.cols), dtype=bool)
        self.grid_updated.emit(self.grid, self.cell_size)
        self._simulation_thread: Optional[QThread] = None
        self._simulation_worker: Optional[SimulationWorker] = None
        self._current_interval_ms: int = 1000

    def set_cell_size(self, cell_size: int) -> None:
        """
        Set the size of each cell.

        Args:
            cell_size: New cell size in pixels
        """
        if cell_size > 0 and cell_size != self.cell_size:
            self.cell_size = cell_size
            self.grid_updated.emit(self.grid, self.cell_size)

    def resize_grid(self, rows: int, cols: int) -> None:
        """
        Resize the grid to the specified dimensions.

        Args:
            rows: New number of rows
            cols: New number of columns
        """
        if rows <= 0 or cols <= 0:
            return
        old_rows, old_cols = self.grid.shape
        if rows != old_rows or cols != old_cols:
            new_grid: npt.NDArray[np.bool_] = np.zeros((rows, cols), dtype=bool)
            min_rows = min(old_rows, rows)
            min_cols = min(old_cols, cols)
            new_grid[:min_rows, :min_cols] = self.grid[:min_rows, :min_cols]
            self.grid = new_grid
            self.rows = rows
            self.cols = cols
            self.grid_updated.emit(self.grid, self.cell_size)

    def set_pixel(self, row: int, col: int, value: bool) -> None:
        """
        Set the value of a specific pixel.

        Args:
            row: Row index
            col: Column index
            value: New value for the pixel
        """
        if 0 <= row < self.rows and 0 <= col < self.cols:
            self.grid[row, col] = bool(value)
            self.grid_updated.emit(self.grid, self.cell_size)

    def step(self) -> None:
        """Compute and apply the next generation of the grid."""
        grid_tensor: torch.Tensor = torch.from_numpy(self.grid).float()
        next_grid_tensor: torch.Tensor = ruleset.game_of_life_step(grid_tensor)
        self.grid = next_grid_tensor.numpy().astype(bool)
        self.grid_updated.emit(self.grid, self.cell_size)

    def generate_random_grid(self) -> None:
        """Generate a random grid in a background thread."""
        self.worker_thread = QThread()
        self.worker = GridWorker(self.rows, self.cols)
        self.worker.moveToThread(self.worker_thread)
        self.worker_thread.started.connect(self.worker.run)
        self.worker.finished.connect(self._on_grid_generated)
        self.worker.finished.connect(self.worker_thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.worker_thread.finished.connect(self.worker_thread.deleteLater)
        self.worker_thread.start()

    def start_simulation(self, interval_ms: Optional[int] = None) -> None:
        """
        Start the simulation with the specified interval.

        Args:
            interval_ms: Time between steps in milliseconds
        """
        if interval_ms is None:
            interval_ms = self._current_interval_ms
        if not self._simulation_thread or not self._simulation_thread.isRunning():
            self.stop_simulation()
            self._simulation_thread = QThread()
            self._simulation_worker = SimulationWorker(interval_ms)
            self._simulation_worker.moveToThread(self._simulation_thread)
            self._simulation_thread.started.connect(self._simulation_worker.run)
            self._simulation_worker.step_requested.connect(self.step)
            self._simulation_thread.finished.connect(
                self._simulation_thread.deleteLater
            )
            self._simulation_thread.start()
        else:
            QMetaObject.invokeMethod(
                self._simulation_worker,
                "set_interval",
                Qt.QueuedConnection,
                Q_ARG(int, interval_ms),
            )
            QMetaObject.invokeMethod(
                self._simulation_worker,
                "set_running",
                Qt.QueuedConnection,
                Q_ARG(bool, True),
            )
        self._current_interval_ms = interval_ms

    def stop_simulation(self) -> None:
        """Stop the running simulation."""
        if self._simulation_worker:
            QMetaObject.invokeMethod(
                self._simulation_worker,
                "set_running",
                Qt.BlockingQueuedConnection,
                Q_ARG(bool, False),
            )
        if self._simulation_thread and self._simulation_thread.isRunning():
            self._simulation_thread.quit()
            self._simulation_thread.wait()

        self._simulation_worker = None
        self._simulation_thread = None

    def set_simulation_interval(self, interval_ms: int) -> None:
        """
        Set the interval between simulation steps.

        Args:
            interval_ms: New interval in milliseconds
        """
        self._current_interval_ms = interval_ms
        if self._simulation_worker:
            QMetaObject.invokeMethod(
                self._simulation_worker,
                "set_interval",
                Qt.QueuedConnection,
                Q_ARG(int, interval_ms),
            )
        else:
            self.start_simulation(interval_ms)

    def _on_grid_generated(self, grid: np.ndarray) -> None:
        """
        Handle the generated grid from the worker thread.

        Args:
            grid: The generated grid
        """
        self.grid = grid
        self.grid_updated.emit(self.grid, self.cell_size)

    def cleanup(self) -> None:
        """Clean up resources and stop any running simulation."""
        self.stop_simulation()

    def clear_grid(self) -> None:
        """Clear the grid by setting all cells to dead."""
        self.grid = np.zeros((self.rows, self.cols), dtype=bool)
        self.grid_updated.emit(self.grid, self.cell_size)
