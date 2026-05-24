import torch.nn.functional as F
from torch import Tensor
from pytorch_game_of_life.conv_utils import get_kernel


def rule_neighbors(grid: Tensor) -> Tensor:
    """Compute the number of live neighbors for each cell in the grid.

    Args:
        grid: Input tensor representing the current state of the grid,
              expected shape (1, 1, H, W) where H and W are height and width.

    Returns:
        Tensor of shape (H, W) containing the count of live neighbors
        for each cell after applying convolution with the Game of Life kernel.
    """
    kernel = get_kernel()
    if grid.dim() == 2:
        grid = grid.unsqueeze(0).unsqueeze(0)
    result = F.conv2d(grid, kernel, padding=1)
    return result.squeeze(0).squeeze(0)  # Only remove batch and channel dims


def rule_survive(grid: Tensor, neighbors: Tensor) -> Tensor:
    """Determine which live cells survive to the next generation.

    A live cell survives if it has exactly 2 or 3 live neighbors.

    Args:
        grid: Input tensor representing the current state of the grid.
        neighbors: Tensor of neighbor counts for each cell.

    Returns:
        Boolean tensor of shape (H, W) where True indicates cells
        that will survive to the next generation.
    """
    return (grid.squeeze() == 1) & ((neighbors == 2) | (neighbors == 3))


def rule_birth(grid: Tensor, neighbors: Tensor) -> Tensor:
    """Determine which dead cells will be born in the next generation.

    A dead cell is born if it has exactly 3 live neighbors.

    Args:
        grid: Input tensor representing the current state of the grid.
        neighbors: Tensor of neighbor counts for each cell.

    Returns:
        Boolean tensor of shape (H, W) where True indicates cells
        that will be born in the next generation.
    """
    return (grid.squeeze() == 0) & (neighbors == 3)


def game_of_life_step(grid: Tensor) -> Tensor:
    grid = grid.float()
    if grid.dim() == 2:
        grid = grid.unsqueeze(0).unsqueeze(0)
    neighbors = rule_neighbors(grid)
    survive = rule_survive(grid, neighbors)
    birth = rule_birth(grid, neighbors)
    return (survive | birth).float()
