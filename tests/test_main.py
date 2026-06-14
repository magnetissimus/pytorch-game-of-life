"""
Unit tests for the main application entry point.
"""

import unittest
from unittest.mock import MagicMock, patch


class TestMainApplication(unittest.TestCase):
    @patch('pytorch_game_of_life.gui.__main__.QApplication')
    @patch('pytorch_game_of_life.gui.__main__.GameOfLifeModel')
    @patch('pytorch_game_of_life.gui.__main__.GameOfLifeViewModel')
    @patch('pytorch_game_of_life.gui.__main__.MainWindow')
    def test_run_application(
        self, mock_main_window, mock_viewmodel, mock_model, mock_qapp
    ):
        """Test the main application entry point."""
        mock_app = MagicMock()
        mock_qapp.return_value = mock_app
        mock_app.exec.return_value = 0

        mock_model_instance = MagicMock()
        mock_model.return_value = mock_model_instance

        mock_viewmodel_instance = MagicMock()
        mock_viewmodel.return_value = mock_viewmodel_instance

        mock_window_instance = MagicMock()
        mock_main_window.return_value = mock_window_instance

        from pytorch_game_of_life.gui import __main__

        result = __main__.run_application()

        mock_qapp.assert_called_once_with([])
        mock_model.assert_called_once_with()
        mock_viewmodel.assert_called_once_with(mock_model_instance)
        mock_main_window.assert_called_once_with(mock_viewmodel_instance)
        mock_window_instance.show.assert_called_once()
        mock_app.exec.assert_called_once()
        mock_model_instance.cleanup.assert_called_once()
        self.assertEqual(result, 0)

    @patch('pytorch_game_of_life.gui.__main__.QApplication')
    @patch('pytorch_game_of_life.gui.__main__.GameOfLifeModel')
    @patch('pytorch_game_of_life.gui.__main__.GameOfLifeViewModel')
    @patch('pytorch_game_of_life.gui.__main__.MainWindow')
    def test_run_application_non_zero_exit(
        self, mock_main_window, mock_viewmodel, mock_model, mock_qapp
    ):
        """Test application with non-zero exit code."""
        mock_app = MagicMock()
        mock_qapp.return_value = mock_app
        mock_app.exec.return_value = 1

        mock_model_instance = MagicMock()
        mock_model.return_value = mock_model_instance

        mock_viewmodel_instance = MagicMock()
        mock_viewmodel.return_value = mock_viewmodel_instance

        mock_window_instance = MagicMock()
        mock_main_window.return_value = mock_window_instance

        from pytorch_game_of_life.gui import __main__

        result = __main__.run_application()

        self.assertEqual(result, 1)
        mock_model_instance.cleanup.assert_called_once()


if __name__ == "__main__":
    unittest.main()
