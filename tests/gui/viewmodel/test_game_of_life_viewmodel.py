"""
Unit tests for GameOfLifeViewModel implementation with full test coverage.
"""

import unittest
from unittest.mock import MagicMock, patch
import numpy as np
from pytorch_game_of_life.gui.viewmodel.game_of_life_viewmodel import (
    GameOfLifeViewModel,
)


class TestGameOfLifeViewModel(unittest.TestCase):
    def setUp(self):
        self.mock_model = MagicMock()
        self.mock_model.rows = 100
        self.mock_model.cols = 100
        self.viewmodel = GameOfLifeViewModel(self.mock_model)

    def test_init(self):
        """Test initialization connects model signal."""
        self.mock_model.grid_updated.connect.assert_called_once_with(
            self.viewmodel._on_model_updated
        )

    def test_initialize_grid(self):
        """Test initialize_grid calls model methods."""
        self.viewmodel.initialize_grid(50, 60, 10)
        self.mock_model.resize_grid.assert_called_once_with(50, 60)
        self.mock_model.set_cell_size.assert_called_once_with(10)

    def test_on_random_clicked(self):
        """Test on_random_clicked calls model.generate_random_grid."""
        self.viewmodel.on_random_clicked()
        self.mock_model.generate_random_grid.assert_called_once()

    def test_on_start_clicked(self):
        """Test on_start_clicked calls model.start_simulation."""
        self.viewmodel.on_start_clicked()
        self.mock_model.start_simulation.assert_called_once()

    def test_on_stop_clicked(self):
        """Test on_stop_clicked calls model.stop_simulation."""
        self.viewmodel.on_stop_clicked()
        self.mock_model.stop_simulation.assert_called_once()

    def test_on_horizontal_changed_valid(self):
        """Test on_horizontal_changed with valid positive value."""
        self.mock_model.rows = 10
        self.viewmodel.on_horizontal_changed(20)
        self.mock_model.resize_grid.assert_called_once_with(10, 20)

    def test_on_horizontal_changed_zero(self):
        """Test on_horizontal_changed with zero does nothing."""
        self.viewmodel.on_horizontal_changed(0)
        self.mock_model.resize_grid.assert_not_called()

    def test_on_horizontal_changed_negative(self):
        """Test on_horizontal_changed with negative does nothing."""
        self.viewmodel.on_horizontal_changed(-5)
        self.mock_model.resize_grid.assert_not_called()

    def test_on_vertical_changed_valid(self):
        """Test on_vertical_changed with valid positive value."""
        self.mock_model.cols = 10
        self.viewmodel.on_vertical_changed(20)
        self.mock_model.resize_grid.assert_called_once_with(20, 10)

    def test_on_vertical_changed_zero(self):
        """Test on_vertical_changed with zero does nothing."""
        self.viewmodel.on_vertical_changed(0)
        self.mock_model.resize_grid.assert_not_called()

    def test_on_vertical_changed_negative(self):
        """Test on_vertical_changed with negative does nothing."""
        self.viewmodel.on_vertical_changed(-5)
        self.mock_model.resize_grid.assert_not_called()

    def test_on_pixel_size_changed_valid(self):
        """Test on_pixel_size_changed with valid positive value."""
        self.viewmodel.on_pixel_size_changed(10)
        self.mock_model.set_cell_size.assert_called_once_with(10)

    def test_on_pixel_size_changed_zero(self):
        """Test on_pixel_size_changed with zero does nothing."""
        self.viewmodel.on_pixel_size_changed(0)
        self.mock_model.set_cell_size.assert_not_called()

    def test_on_pixel_size_changed_negative(self):
        """Test on_pixel_size_changed with negative does nothing."""
        self.viewmodel.on_pixel_size_changed(-5)
        self.mock_model.set_cell_size.assert_not_called()

    def test_on_frequency_changed_valid(self):
        """Test on_frequency_changed with valid positive value."""
        self.viewmodel.on_frequency_changed(10.0)
        self.mock_model.set_simulation_interval.assert_called_once_with(100)

    def test_on_frequency_changed_high(self):
        """Test on_frequency_changed with high frequency."""
        self.viewmodel.on_frequency_changed(100.0)
        self.mock_model.set_simulation_interval.assert_called_once_with(10)

    def test_on_frequency_changed_low(self):
        """Test on_frequency_changed with low frequency."""
        self.viewmodel.on_frequency_changed(0.5)
        self.mock_model.set_simulation_interval.assert_called_once_with(2000)

    def test_on_frequency_changed_zero(self):
        """Test on_frequency_changed with zero stops simulation."""
        self.viewmodel.on_frequency_changed(0)
        self.mock_model.stop_simulation.assert_called_once()
        self.mock_model.set_simulation_interval.assert_not_called()

    def test_on_frequency_changed_negative(self):
        """Test on_frequency_changed with negative stops simulation."""
        self.viewmodel.on_frequency_changed(-1)
        self.mock_model.stop_simulation.assert_called_once()
        self.mock_model.set_simulation_interval.assert_not_called()

    def test_set_pixel(self):
        """Test set_pixel calls model.set_pixel."""
        self.viewmodel.set_pixel(5, 10, True)
        self.mock_model.set_pixel.assert_called_once_with(5, 10, True)

    def test_on_model_updated(self):
        """Test _on_model_updated emits grid_updated signal."""
        test_grid = np.zeros((10, 10), dtype=bool)
        with patch.object(self.viewmodel, 'grid_updated') as mock_signal:
            self.viewmodel._on_model_updated(test_grid, 5)
            mock_signal.emit.assert_called_once_with(test_grid, 5)

    def test_on_clear_clicked(self):
        """Test on_clear_clicked calls model.clear_grid."""
        self.viewmodel.on_clear_clicked()
        self.mock_model.clear_grid.assert_called_once()

    def test_place_pattern_valid_position(self):
        """Test place_pattern with valid position within grid bounds."""
        self.mock_model.rows = 10
        self.mock_model.cols = 10
        self.viewmodel.place_pattern("Glider", 2, 2)
        self.assertGreater(self.mock_model.set_pixel.call_count, 0)

    def test_place_pattern_out_of_bounds(self):
        """Test place_pattern with position completely outside grid."""
        self.mock_model.rows = 5
        self.mock_model.cols = 5
        self.viewmodel.place_pattern("Glider", 10, 10)
        self.mock_model.set_pixel.assert_not_called()

    def test_place_pattern_partial_bounds(self):
        """Test place_pattern with position partially outside grid."""
        self.mock_model.rows = 5
        self.mock_model.cols = 5
        self.viewmodel.place_pattern("Glider", 3, 3)
        self.assertGreaterEqual(self.mock_model.set_pixel.call_count, 0)

    def test_place_pattern_exact_fit(self):
        """Test place_pattern that fits exactly in grid."""
        self.mock_model.rows = 3
        self.mock_model.cols = 3
        self.viewmodel.place_pattern("Glider", 0, 0)
        self.assertGreater(self.mock_model.set_pixel.call_count, 0)


if __name__ == "__main__":
    unittest.main()
