import unittest
import torch
from pytorch_game_of_life.conv_utils import get_kernel


class TestGetKernel(unittest.TestCase):
    """Test cases for the get_kernel function."""

    def test_kernel_shape(self) -> None:
        """Test that the kernel has the correct shape (1, 1, 3, 3)."""
        kernel = get_kernel()
        self.assertEqual(kernel.shape, (1, 1, 3, 3))

    def test_kernel_dtype(self) -> None:
        """Test that the kernel has dtype torch.float32."""
        kernel = get_kernel()
        self.assertEqual(kernel.dtype, torch.float32)

    def test_kernel_values(self) -> None:
        """Test that the kernel has correct values: all 1s except center which is 0."""
        kernel = get_kernel()
        expected = torch.tensor(
            [[[[1, 1, 1], [1, 0, 1], [1, 1, 1]]]], dtype=torch.float32
        )
        self.assertTrue(torch.equal(kernel, expected))

    def test_kernel_cached(self) -> None:
        """Test that the kernel is cached and returns the same object."""
        kernel1 = get_kernel()
        kernel2 = get_kernel()
        self.assertIs(kernel1, kernel2)


if __name__ == "__main__":
    unittest.main()
