"""
Unit tests for Conway's Game of Life ruleset implementation.
"""

import unittest
import torch
from pytorch_game_of_life import ruleset


class TestRuleset(unittest.TestCase):
    """Test cases for Conway's Game of Life ruleset functions."""

    def test_get_kernel(self) -> None:
        """Test that get_kernel returns the correct 3x3 kernel."""
        kernel = ruleset.get_kernel()
        expected = torch.tensor(
            [[[[1, 1, 1], [1, 0, 1], [1, 1, 1]]]], dtype=torch.float32
        )
        self.assertTrue(torch.equal(kernel, expected))

    def test_get_kernel_cached(self) -> None:
        """Test that get_kernel returns the same cached instance."""
        kernel1 = ruleset.get_kernel()
        kernel2 = ruleset.get_kernel()
        self.assertIs(kernel1, kernel2)

    def test_rule_neighbors_all_dead(self) -> None:
        """Test neighbor count with all dead cells."""
        grid = torch.zeros(1, 1, 3, 3, dtype=torch.float32)
        neighbors = ruleset.rule_neighbors(grid)
        expected = torch.zeros(3, 3, dtype=torch.float32)
        self.assertTrue(torch.equal(neighbors, expected))

    def test_rule_neighbors_center_alive(self) -> None:
        """Test neighbor count with center cell alive."""
        grid = torch.zeros(1, 1, 3, 3, dtype=torch.float32)
        grid[0, 0, 1, 1] = 1
        neighbors = ruleset.rule_neighbors(grid)
        expected = torch.tensor([[1, 1, 1], [1, 0, 1], [1, 1, 1]], dtype=torch.float32)
        self.assertTrue(torch.equal(neighbors, expected))

    def test_rule_neighbors_all_alive(self) -> None:
        """Test neighbor count with all cells alive."""
        grid = torch.ones(1, 1, 3, 3, dtype=torch.float32)
        neighbors = ruleset.rule_neighbors(grid)
        expected = torch.tensor([[3, 5, 3], [5, 8, 5], [3, 5, 3]], dtype=torch.float32)
        self.assertTrue(torch.equal(neighbors, expected))

    def test_rule_neighbors_2d_input(self) -> None:
        """Test rule_neighbors with 2D input."""
        grid = torch.tensor([[0, 1, 0], [0, 0, 1], [1, 1, 1]], dtype=torch.float32)
        neighbors = ruleset.rule_neighbors(grid)
        expected = torch.tensor([[1, 1, 2], [3, 5, 3], [1, 3, 2]], dtype=torch.float32)
        self.assertTrue(torch.equal(neighbors, expected))

    def test_rule_neighbors_single_cell(self) -> None:
        """Test rule_neighbors with a single cell grid."""
        grid = torch.ones(1, 1, 1, 1, dtype=torch.float32)
        neighbors = ruleset.rule_neighbors(grid)
        expected = torch.zeros(1, 1, dtype=torch.float32)
        self.assertTrue(torch.equal(neighbors, expected))

    def test_rule_survive_2d_input(self) -> None:
        """Test rule_survive with 2D input."""
        grid = torch.tensor([[1, 1, 0], [1, 1, 0], [0, 0, 0]], dtype=torch.float32)
        neighbors = torch.tensor([[2, 2, 1], [2, 2, 1], [1, 1, 0]], dtype=torch.float32)
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor(
            [[True, True, False], [True, True, False], [False, False, False]]
        )
        self.assertTrue(torch.equal(survive, expected))

    def test_rule_survive_4d_input(self) -> None:
        """Test rule_survive with 4D input."""
        grid = torch.ones(1, 1, 3, 3, dtype=torch.float32)
        neighbors = torch.tensor(
            [[[[2, 2, 2], [2, 2, 2], [2, 2, 2]]]], dtype=torch.float32
        )
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.ones(1, 1, 3, 3, dtype=torch.bool)
        self.assertTrue(torch.equal(survive, expected))

    def test_rule_survive_2_neighbors(self) -> None:
        """Test that live cells with 2 neighbors survive."""
        grid = torch.tensor([[1.0]])
        neighbors = torch.tensor([[2.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[True]])
        self.assertTrue(torch.equal(survive, expected))

    def test_rule_survive_3_neighbors(self) -> None:
        """Test that live cells with 3 neighbors survive."""
        grid = torch.tensor([[1.0]])
        neighbors = torch.tensor([[3.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[True]])
        self.assertTrue(torch.equal(survive, expected))

    def test_rule_survive_1_neighbor(self) -> None:
        """Test that live cells with 1 neighbor die."""
        grid = torch.tensor([[1.0]])
        neighbors = torch.tensor([[1.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(survive, expected))

    def test_rule_survive_4_neighbors(self) -> None:
        """Test that live cells with 4 neighbors die."""
        grid = torch.tensor([[1.0]])
        neighbors = torch.tensor([[4.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(survive, expected))

    def test_rule_survive_0_neighbors(self) -> None:
        """Test that live cells with 0 neighbors die."""
        grid = torch.tensor([[1.0]])
        neighbors = torch.tensor([[0.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(survive, expected))

    def test_rule_birth_2d_input(self) -> None:
        """Test rule_birth with 2D input."""
        grid = torch.zeros(3, 3, dtype=torch.float32)
        neighbors = torch.tensor([[0, 0, 0], [0, 3, 0], [0, 0, 0]], dtype=torch.float32)
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor(
            [[False, False, False], [False, True, False], [False, False, False]]
        )
        self.assertTrue(torch.equal(birth, expected))

    def test_rule_birth_4d_input(self) -> None:
        """Test rule_birth with 4D input."""
        grid = torch.zeros(1, 1, 3, 3, dtype=torch.float32)
        neighbors = torch.tensor(
            [[[[0, 0, 0], [0, 3, 0], [0, 0, 0]]]], dtype=torch.float32
        )
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.zeros(1, 1, 3, 3, dtype=torch.bool)
        expected[0, 0, 1, 1] = True
        self.assertTrue(torch.equal(birth, expected))

    def test_rule_birth_3_neighbors(self) -> None:
        """Test that dead cells with exactly 3 neighbors are born."""
        grid = torch.tensor([[0.0]])
        neighbors = torch.tensor([[3.0]])
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor([[True]])
        self.assertTrue(torch.equal(birth, expected))

    def test_rule_birth_2_neighbors(self) -> None:
        """Test that dead cells with 2 neighbors are not born."""
        grid = torch.tensor([[0.0]])
        neighbors = torch.tensor([[2.0]])
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(birth, expected))

    def test_rule_birth_4_neighbors(self) -> None:
        """Test that dead cells with 4 neighbors are not born."""
        grid = torch.tensor([[0.0]])
        neighbors = torch.tensor([[4.0]])
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(birth, expected))

    def test_rule_birth_1_neighbor(self) -> None:
        """Test that dead cells with 1 neighbor are not born."""
        grid = torch.tensor([[0.0]])
        neighbors = torch.tensor([[1.0]])
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(birth, expected))

    def test_game_of_life_step_block(self) -> None:
        """Test that a block (still life) remains unchanged."""
        grid = torch.tensor(
            [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]],
            dtype=torch.float32,
        )
        next_grid = ruleset.game_of_life_step(grid)
        self.assertTrue(torch.equal(grid, next_grid))

    def test_game_of_life_step_blinker_horizontal(self) -> None:
        """Test that a horizontal blinker becomes vertical."""
        grid = torch.tensor(
            [[0, 0, 0, 0], [0, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
            dtype=torch.float32,
        )
        next_grid = ruleset.game_of_life_step(grid)
        expected = torch.tensor(
            [[0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]],
            dtype=torch.float32,
        )
        self.assertTrue(torch.equal(next_grid, expected))

    def test_game_of_life_step_blinker_vertical(self) -> None:
        """Test that a vertical blinker becomes horizontal."""
        grid = torch.tensor(
            [[0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 0, 0]],
            dtype=torch.float32,
        )
        next_grid = ruleset.game_of_life_step(grid)
        expected = torch.tensor(
            [[0, 0, 0, 0], [0, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0]],
            dtype=torch.float32,
        )
        self.assertTrue(torch.equal(next_grid, expected))

    def test_game_of_life_step_glider(self) -> None:
        """Test that a glider moves correctly."""
        grid = torch.tensor([[0, 1, 0], [0, 0, 1], [1, 1, 1]], dtype=torch.float32)
        next_grid = ruleset.game_of_life_step(grid)
        expected = torch.tensor([[0, 0, 0], [1, 0, 1], [0, 1, 1]], dtype=torch.float32)
        self.assertTrue(torch.equal(next_grid, expected))

    def test_game_of_life_step_all_dead(self) -> None:
        """Test that an all-dead grid remains dead."""
        grid = torch.zeros(3, 3, dtype=torch.float32)
        next_grid = ruleset.game_of_life_step(grid)
        expected = torch.zeros(3, 3, dtype=torch.float32)
        self.assertTrue(torch.equal(next_grid, expected))

    def test_game_of_life_step_single_cell(self) -> None:
        """Test that a single live cell dies (underpopulation)."""
        grid = torch.tensor([[0, 0, 0], [0, 1, 0], [0, 0, 0]], dtype=torch.float32)
        next_grid = ruleset.game_of_life_step(grid)
        expected = torch.zeros(3, 3, dtype=torch.float32)
        self.assertTrue(torch.equal(next_grid, expected))

    def test_game_of_life_step_2d_input(self) -> None:
        """Test game_of_life_step with 2D input."""
        grid = torch.tensor([[1, 1, 0], [1, 1, 0], [0, 0, 0]], dtype=torch.float32)
        next_grid = ruleset.game_of_life_step(grid)
        expected = torch.tensor([[1, 1, 0], [1, 1, 0], [0, 0, 0]], dtype=torch.float32)
        self.assertTrue(torch.equal(next_grid, expected))

    def test_game_of_life_step_4d_input(self) -> None:
        """Test game_of_life_step with 4D input."""
        grid = torch.tensor([[[[1, 1, 0], [1, 1, 0], [0, 0, 0]]]], dtype=torch.float32)
        next_grid = ruleset.game_of_life_step(grid)
        expected = torch.tensor([[1, 1, 0], [1, 1, 0], [0, 0, 0]], dtype=torch.float32)
        self.assertTrue(torch.equal(next_grid, expected))


if __name__ == "__main__":
    unittest.main()
