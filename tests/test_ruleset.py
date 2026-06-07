"""
Unit tests for Conway's Game of Life ruleset implementation.
"""

import unittest
import torch
from pytorch_game_of_life import ruleset


class TestRuleset(unittest.TestCase):
    """Test cases for Conway's Game of Life ruleset functions."""

    def test_rule_neighbors(self) -> None:
        """Test neighbor count calculation for various grid configurations.

        Verifies that rule_neighbors correctly counts live neighbors for each cell,
        including edge and corner cells with proper padding.
        """
        # Test case 1: All dead cells
        grid = torch.zeros(1, 1, 3, 3)
        neighbors = ruleset.rule_neighbors(grid)
        expected = torch.zeros(3, 3, dtype=torch.float32)
        self.assertTrue(torch.equal(neighbors, expected))

        # Test case 2: Center cell alive
        grid = torch.zeros(1, 1, 3, 3)
        grid[0, 0, 1, 1] = 1
        neighbors = ruleset.rule_neighbors(grid)
        expected = torch.tensor([[1, 1, 1], [1, 0, 1], [1, 1, 1]], dtype=torch.float32)
        self.assertTrue(torch.equal(neighbors, expected))

        # Test case 3: All cells alive
        grid = torch.ones(1, 1, 3, 3)
        neighbors = ruleset.rule_neighbors(grid)
        expected = torch.tensor([[3, 5, 3], [5, 8, 5], [3, 5, 3]], dtype=torch.float32)
        self.assertTrue(torch.equal(neighbors, expected))

    def test_rule_survive(self) -> None:
        """Test survival rule: live cells with 2 or 3 neighbors survive.

        Verifies that rule_survive correctly identifies which live cells
        should survive to the next generation.
        """
        # Test multiple cells
        grid = torch.tensor([[1, 1, 0], [1, 1, 0], [0, 0, 0]])
        neighbors = torch.tensor([[2, 2, 1], [2, 2, 1], [1, 1, 0]], dtype=torch.float32)
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor(
            [[True, True, False], [True, True, False], [False, False, False]]
        )
        self.assertTrue(torch.equal(survive, expected))

        # Test cell with 2 neighbors survives
        grid = torch.tensor([[1]])
        neighbors = torch.tensor([[2.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[True]])
        self.assertTrue(torch.equal(survive, expected))

        # Test cell with 3 neighbors survives
        grid = torch.tensor([[1]])
        neighbors = torch.tensor([[3.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[True]])
        self.assertTrue(torch.equal(survive, expected))

        # Test cell with 1 neighbor dies
        grid = torch.tensor([[1]])
        neighbors = torch.tensor([[1.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(survive, expected))

        # Test cell with 4 neighbors dies
        grid = torch.tensor([[1]])
        neighbors = torch.tensor([[4.0]])
        survive = ruleset.rule_survive(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(survive, expected))

    def test_rule_birth(self) -> None:
        """Test birth rule: dead cells with exactly 3 neighbors are born.

        Verifies that rule_birth correctly identifies which dead cells
        should be born in the next generation.
        """
        # Test multiple cells
        grid = torch.zeros(3, 3)
        neighbors = torch.tensor([[0, 0, 0], [0, 3, 0], [0, 0, 0]], dtype=torch.float32)
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor(
            [[False, False, False], [False, True, False], [False, False, False]]
        )
        self.assertTrue(torch.equal(birth, expected))

        # Test dead cell with 3 neighbors is born
        grid = torch.tensor([[0]])
        neighbors = torch.tensor([[3.0]])
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor([[True]])
        self.assertTrue(torch.equal(birth, expected))

        # Test dead cell with 2 neighbors is not born
        grid = torch.tensor([[0]])
        neighbors = torch.tensor([[2.0]])
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(birth, expected))

        # Test dead cell with 4 neighbors is not born
        grid = torch.tensor([[0]])
        neighbors = torch.tensor([[4.0]])
        birth = ruleset.rule_birth(grid, neighbors)
        expected = torch.tensor([[False]])
        self.assertTrue(torch.equal(birth, expected))


if __name__ == "__main__":
    unittest.main()
