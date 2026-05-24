"""
Unit tests for Game of Life model implementation.
"""

import unittest
from unittest.mock import MagicMock, patch
import numpy as np
from pytorch_game_of_life.gui.model.game_of_life_model import (
    GameOfLifeModel,
    GridWorker,
)


class TestGridWorker(unittest.TestCase):
    def setUp(self):
        self.worker = GridWorker(10, 20)

    def test_init(self):
        """Test GridWorker initialization."""
        self.assertEqual(self.worker.rows, 10)
        self.assertEqual(self.worker.cols, 20)

    def test_run_emits_grid(self):
        """Test that run emits a grid of correct shape and type."""
        with patch.object(self.worker, 'finished') as mock_signal:
            self.worker.run()
            mock_signal.emit.assert_called_once()
            emitted_grid = mock_signal.emit.call_args[0][0]
            self.assertEqual(emitted_grid.shape, (10, 20))
            self.assertEqual(emitted_grid.dtype, bool)

    def test_run_grid_values(self):
        """Test that run emits a grid with approximately 15% alive cells."""
        with patch.object(self.worker, 'finished') as mock_signal:
            self.worker.run()
            emitted_grid = mock_signal.emit.call_args[0][0]
            alive_ratio = np.mean(emitted_grid)
            self.assertLess(abs(alive_ratio - 0.15), 0.1)


class TestGameOfLifeModel(unittest.TestCase):
    def setUp(self):
        self.model = GameOfLifeModel(rows=10, cols=10, cell_size=5)

    def test_init_defaults(self):
        """Test model initialization with default values."""
        model = GameOfLifeModel()
        self.assertEqual(model.rows, 100)
        self.assertEqual(model.cols, 100)
        self.assertEqual(model.cell_size, 5)
        self.assertEqual(model._current_interval_ms, 1000)
        self.assertEqual(model.grid.shape, (100, 100))
        self.assertFalse(model.grid.any())

    def test_init_custom_values(self):
        """Test model initialization with custom values."""
        self.assertEqual(self.model.rows, 10)
        self.assertEqual(self.model.cols, 10)
        self.assertEqual(self.model.cell_size, 5)
        self.assertEqual(self.model._current_interval_ms, 1000)
        self.assertEqual(self.model.grid.shape, (10, 10))

    def test_clear_grid(self):
        """Test clearing the grid."""
        self.model.grid[0, 0] = True
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.clear_grid()
            self.assertFalse(self.model.grid.any())
            mock_signal.emit.assert_called_once_with(self.model.grid, 5)

    def test_set_cell_size_valid(self):
        """Test setting cell size with valid value."""
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.set_cell_size(10)
            self.assertEqual(self.model.cell_size, 10)
            mock_signal.emit.assert_called_once_with(self.model.grid, 10)

    def test_set_cell_size_same(self):
        """Test setting cell size to same value does nothing."""
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.set_cell_size(5)
            mock_signal.emit.assert_not_called()

    def test_set_cell_size_invalid(self):
        """Test setting cell size with invalid value."""
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.set_cell_size(0)
            mock_signal.emit.assert_not_called()
            self.model.set_cell_size(-5)
            mock_signal.emit.assert_not_called()

    def test_resize_grid_larger(self):
        """Test resizing grid to larger dimensions."""
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.resize_grid(20, 20)
            self.assertEqual(self.model.rows, 20)
            self.assertEqual(self.model.cols, 20)
            self.assertEqual(self.model.grid.shape, (20, 20))
            mock_signal.emit.assert_called_once()

    def test_resize_grid_smaller(self):
        """Test resizing grid to smaller dimensions."""
        self.model.grid[5, 5] = True
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.resize_grid(5, 5)
            self.assertEqual(self.model.rows, 5)
            self.assertEqual(self.model.cols, 5)
            self.assertEqual(self.model.grid.shape, (5, 5))
            mock_signal.emit.assert_called_once()

    def test_resize_grid_invalid(self):
        """Test resizing grid with invalid dimensions."""
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.resize_grid(0, 10)
            mock_signal.emit.assert_not_called()
            self.model.resize_grid(10, -5)
            mock_signal.emit.assert_not_called()
            self.model.resize_grid(-1, -1)
            mock_signal.emit.assert_not_called()

    def test_set_pixel_valid(self):
        """Test setting pixel with valid coordinates."""
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.set_pixel(0, 0, True)
            self.assertTrue(self.model.grid[0, 0])
            mock_signal.emit.assert_called_once_with(self.model.grid, 5)

    def test_set_pixel_invalid_row(self):
        """Test setting pixel with invalid row."""
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.set_pixel(-1, 0, True)
            mock_signal.emit.assert_not_called()
            self.model.set_pixel(100, 0, True)
            mock_signal.emit.assert_not_called()

    def test_set_pixel_invalid_col(self):
        """Test setting pixel with invalid column."""
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.set_pixel(0, -1, True)
            mock_signal.emit.assert_not_called()
            self.model.set_pixel(0, 100, True)
            mock_signal.emit.assert_not_called()

    def test_step_block_still_life(self):
        """Test that a block pattern remains unchanged."""
        self.model.grid[1:3, 1:3] = True
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.step()
            self.assertTrue(
                np.array_equal(self.model.grid[1:3, 1:3], np.ones((2, 2), dtype=bool))
            )
            mock_signal.emit.assert_called_once()

    def test_step_blinker_oscillator(self):
        """Test that a blinker oscillates correctly."""
        self.model.grid[1, 1:4] = True
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model.step()
            self.assertTrue(self.model.grid[1, 2])
            self.assertTrue(self.model.grid[0, 2])
            self.assertTrue(self.model.grid[2, 2])
            mock_signal.emit.assert_called_once()

    def test_generate_random_grid(self):
        """Test generating a random grid."""
        with patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QThread'
        ) as mock_qthread, patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.GridWorker'
        ) as mock_worker_class, patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QMetaObject'
        ):

            mock_thread = MagicMock()
            mock_qthread.return_value = mock_thread

            mock_worker = MagicMock()
            mock_worker_class.return_value = mock_worker

            with patch.object(self.model, 'grid_updated'):
                self.model.generate_random_grid()

                mock_worker_class.assert_called_once_with(10, 10)
                mock_worker.moveToThread.assert_called_once_with(mock_thread)
                mock_thread.started.connect.assert_called_once_with(mock_worker.run)
                self.assertEqual(mock_worker.finished.connect.call_count, 3)
                mock_thread.finished.connect.assert_called_once_with(
                    mock_thread.deleteLater
                )
                mock_thread.start.assert_called_once()

    def test_start_simulation_new_thread(self):
        """Test starting simulation when no thread exists."""
        with patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QThread'
        ) as mock_qthread, patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.SimulationWorker'
        ) as mock_worker_class, patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QMetaObject'
        ) as _:

            mock_thread = MagicMock()
            mock_qthread.return_value = mock_thread

            mock_worker = MagicMock()
            mock_worker_class.return_value = mock_worker

            self.model.start_simulation(500)

            mock_worker_class.assert_called_once_with(500)
            mock_worker.moveToThread.assert_called_once_with(mock_thread)
            mock_thread.started.connect.assert_called_once_with(mock_worker.run)
            mock_worker.step_requested.connect.assert_called_once_with(self.model.step)
            mock_thread.finished.connect.assert_called_once()
            mock_thread.start.assert_called_once()
            self.assertEqual(self.model._current_interval_ms, 500)

    def test_start_simulation_existing_thread(self):
        """Test starting simulation when thread already exists."""
        with patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QMetaObject'
        ) as mock_qmeta:
            mock_worker = MagicMock()
            self.model._simulation_worker = mock_worker
            mock_thread = MagicMock()
            mock_thread.isRunning.return_value = True
            self.model._simulation_thread = mock_thread

            self.model.start_simulation(200)

            self.assertEqual(mock_qmeta.invokeMethod.call_count, 2)
            calls = mock_qmeta.invokeMethod.call_args_list
            method_names = [call[0][1] for call in calls]
            self.assertIn('set_interval', method_names)
            self.assertIn('set_running', method_names)
            self.assertEqual(self.model._current_interval_ms, 200)

    def test_start_simulation_with_none_interval(self):
        """Test starting simulation with None interval uses default."""
        with patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QThread'
        ) as mock_qthread, patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.SimulationWorker'
        ) as mock_worker_class:

            mock_thread = MagicMock()
            mock_qthread.return_value = mock_thread

            mock_worker = MagicMock()
            mock_worker_class.return_value = mock_worker

            self.model.start_simulation(None)

            mock_worker_class.assert_called_once_with(1000)

    def test_stop_simulation_running(self):
        """Test stopping simulation when running."""
        with patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QMetaObject'
        ) as mock_qmeta:
            mock_worker = MagicMock()
            self.model._simulation_worker = mock_worker
            mock_thread = MagicMock()
            mock_thread.isRunning.return_value = True
            self.model._simulation_thread = mock_thread

            self.model.stop_simulation()

            mock_qmeta.invokeMethod.assert_called_once()
            mock_thread.quit.assert_called_once()
            mock_thread.wait.assert_called_once()
            self.assertIsNone(self.model._simulation_worker)
            self.assertIsNone(self.model._simulation_thread)

    def test_stop_simulation_not_running(self):
        """Test stopping simulation when not running."""
        with patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QMetaObject'
        ) as mock_qmeta:
            mock_worker = MagicMock()
            self.model._simulation_worker = mock_worker
            mock_thread = MagicMock()
            mock_thread.isRunning.return_value = False
            self.model._simulation_thread = mock_thread

            self.model.stop_simulation()

            mock_qmeta.invokeMethod.assert_called_once()
            mock_thread.quit.assert_not_called()
            self.assertIsNone(self.model._simulation_worker)
            self.assertIsNone(self.model._simulation_thread)

    def test_stop_simulation_no_worker(self):
        """Test stopping simulation when no worker exists."""
        self.model._simulation_worker = None
        self.model._simulation_thread = None
        self.model.stop_simulation()
        self.assertIsNone(self.model._simulation_worker)
        self.assertIsNone(self.model._simulation_thread)

    def test_set_simulation_interval_with_worker(self):
        """Test setting interval when worker exists."""
        with patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QMetaObject'
        ) as mock_qmeta:
            mock_worker = MagicMock()
            self.model._simulation_worker = mock_worker

            self.model.set_simulation_interval(300)

            self.assertEqual(self.model._current_interval_ms, 300)
            mock_qmeta.invokeMethod.assert_called_once()

    def test_set_simulation_interval_without_worker(self):
        """Test setting interval when no worker exists starts simulation."""
        with patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.QThread'
        ) as _, patch(
            'pytorch_game_of_life.gui.model.game_of_life_model.SimulationWorker'
        ) as _, patch.object(
            self.model, 'start_simulation'
        ) as mock_start:

            self.model.set_simulation_interval(400)
            mock_start.assert_called_once_with(400)
            self.assertEqual(self.model._current_interval_ms, 400)

    def test_on_grid_generated(self):
        """Test callback for random grid generation."""
        test_grid = np.ones((10, 10), dtype=bool)
        with patch.object(self.model, 'grid_updated') as mock_signal:
            self.model._on_grid_generated(test_grid)
            np.testing.assert_array_equal(self.model.grid, test_grid)
            mock_signal.emit.assert_called_once_with(test_grid, 5)

    def test_cleanup(self):
        """Test cleanup method."""
        with patch.object(self.model, 'stop_simulation') as mock_stop:
            self.model.cleanup()
            mock_stop.assert_called_once()


if __name__ == "__main__":
    unittest.main()
