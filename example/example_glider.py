import torch
import torch.nn.functional as F
import os
import time
from torch import Tensor
from pytorch_game_of_life import ruleset


def game_of_life_step(grid: Tensor) -> Tensor:
    """Compute the next generation of a grid in Conway's Game of Life.

    Applies the standard rules:
    - Any live cell with 2 or 3 live neighbors survives
    - Any dead cell with exactly 3 live neighbors becomes a live cell
    - All other cells die or remain dead

    Args:
        grid: Input tensor representing the current state of the grid.
              Accepts 2D tensor of shape (H, W) or 4D tensor of shape (1, 1, H, W).

    Returns:
        Tensor of the same spatial shape as input, representing the next generation.
        Returned as float32 tensor.
    """
    grid = grid.float()
    if grid.dim() == 2:
        grid = grid.unsqueeze(0).unsqueeze(0)

    neighbors = ruleset.rule_neighbors(grid)
    survive = ruleset.rule_survive(grid, neighbors)
    birth = ruleset.rule_birth(grid, neighbors)
    return (survive | birth).float()


# 10x10 grid with a glider pattern
grid = torch.tensor(
    [
        [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
        [1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    ]
)  # Glider pattern

while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Current state:")
    print(grid.int())
    grid = game_of_life_step(grid)
    time.sleep(0.5)
