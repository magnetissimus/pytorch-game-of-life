"""
Unit tests for SimulationWorker implementation.
"""

import unittest
from unittest.mock import MagicMock, patch
from pytorch_game_of_life.gui.model.simulation_worker import SimulationWorker


class TestSimulationWorker(unittest.TestCase):
    def test_init_default(self):
        """Test initialization with default interval."""
        worker = SimulationWorker()
        self.assertEqual(worker.interval_ms, 1000)
        self.assertIsNone(worker._timer)
        self.assertFalse(worker._running)

    def test_init_custom(self):
        """Test initialization with custom interval."""
        worker = SimulationWorker(500)
        self.assertEqual(worker.interval_ms, 500)
        self.assertIsNone(worker._timer)
        self.assertFalse(worker._running)

    @patch('pytorch_game_of_life.gui.model.simulation_worker.QTimer')
    def test_run(self, mock_qtimer):
        """Test the run method creates and starts timer."""
        mock_timer = MagicMock()
        mock_qtimer.return_value = mock_timer

        worker = SimulationWorker(500)
        worker.run()

        mock_qtimer.assert_called_once()
        mock_timer.timeout.connect.assert_called_once_with(worker._on_timeout)
        mock_timer.start.assert_called_once_with(500)
        self.assertTrue(worker._running)
        self.assertEqual(worker._timer, mock_timer)

    @patch('pytorch_game_of_life.gui.model.simulation_worker.QTimer')
    def test_set_running_start(self, mock_qtimer):
        """Test set_running starts the timer when not running."""
        mock_timer = MagicMock()
        mock_qtimer.return_value = mock_timer

        worker = SimulationWorker(500)
        worker.run()
        mock_timer.start.reset_mock()
        worker._running = False

        worker.set_running(True)

        mock_timer.start.assert_called_once_with(500)
        self.assertTrue(worker._running)

    @patch('pytorch_game_of_life.gui.model.simulation_worker.QTimer')
    def test_set_running_stop(self, mock_qtimer):
        """Test set_running stops the timer when running."""
        mock_timer = MagicMock()
        mock_qtimer.return_value = mock_timer

        worker = SimulationWorker(500)
        worker.run()

        worker.set_running(False)

        mock_timer.stop.assert_called_once()
        self.assertFalse(worker._running)

    @patch('pytorch_game_of_life.gui.model.simulation_worker.QTimer')
    def test_set_running_no_change(self, mock_qtimer):
        """Test set_running does nothing when state doesn't change."""
        mock_timer = MagicMock()
        mock_qtimer.return_value = mock_timer

        worker = SimulationWorker(500)
        worker.run()

        mock_timer.start.reset_mock()
        worker.set_running(True)
        mock_timer.start.assert_not_called()

        worker.set_running(False)
        mock_timer.stop.reset_mock()
        worker.set_running(False)
        mock_timer.stop.assert_not_called()

    @patch('pytorch_game_of_life.gui.model.simulation_worker.QTimer')
    def test_set_interval(self, mock_qtimer):
        """Test set_interval updates the interval when running."""
        mock_timer = MagicMock()
        mock_qtimer.return_value = mock_timer

        worker = SimulationWorker(500)
        worker.run()

        worker.set_interval(300)
        self.assertEqual(worker.interval_ms, 300)
        mock_timer.setInterval.assert_called_once_with(300)

    @patch('pytorch_game_of_life.gui.model.simulation_worker.QTimer')
    def test_set_interval_not_running(self, mock_qtimer):
        """Test set_interval updates interval but not timer when not running."""
        mock_timer = MagicMock()
        mock_qtimer.return_value = mock_timer

        worker = SimulationWorker(500)
        worker.run()
        worker.set_running(False)

        mock_timer.setInterval.reset_mock()
        worker.set_interval(300)
        self.assertEqual(worker.interval_ms, 300)
        mock_timer.setInterval.assert_not_called()

    @patch('pytorch_game_of_life.gui.model.simulation_worker.QTimer')
    def test_on_timeout_emits_signal(self, mock_qtimer):
        """Test that _on_timeout emits step_requested signal."""
        mock_timer = MagicMock()
        mock_qtimer.return_value = mock_timer

        worker = SimulationWorker(500)
        worker.run()

        with patch.object(worker, 'step_requested') as mock_signal:
            worker._on_timeout()
            mock_signal.emit.assert_called_once()


if __name__ == "__main__":
    unittest.main()
