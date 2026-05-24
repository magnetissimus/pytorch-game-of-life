from functools import cache
import torch


@cache
def get_kernel():
    """Return the cached Game of Life convolution kernel.

    The kernel represents the Moore neighborhood (8 surrounding cells)
    used in Conway's Game of Life. The center cell is set to 0 to exclude
    the cell itself from the neighbor count.

    Returns:
        Tensor of shape (1, 1, 3, 3) with dtype torch.float32,
        where all values are 1 except the center which is 0.
    """
    return torch.tensor([[1, 1, 1], [1, 0, 1], [1, 1, 1]], dtype=torch.float32).view(
        1, 1, 3, 3
    )
