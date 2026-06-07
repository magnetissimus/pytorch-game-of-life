import torch
import torch.nn.functional as F
import os
import time
from torch import Tensor
from pytorch_game_of_life import ruleset

GRID_SIZE = 10


def game_of_life_step(grid: Tensor) -> Tensor:
    grid = grid.float()
    if grid.dim() == 2:
        grid = grid.unsqueeze(0).unsqueeze(0)

    neighbors = ruleset.rule_neighbors(grid)
    survive = ruleset.rule_survive(grid, neighbors)
    birth = ruleset.rule_birth(grid, neighbors)
    return (survive | birth).float()


grid = torch.randint(0, 2, (GRID_SIZE, GRID_SIZE))

while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Current state:")
    print(grid.int())
    grid = game_of_life_step(grid)
    time.sleep(0.5)
