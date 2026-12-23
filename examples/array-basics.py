"""Show how to create and inspect a small NumPy array."""

import numpy as np


def main():
    """Create arrays and print their shape and data type."""
    values = np.array([1, 2, 3, 4, 5])
    matrix = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int16)

    print("One-dimensional values:", values)
    print("Vector shape:", values.shape)
    print("Matrix:\n", matrix)
    print("Matrix dimensions:", matrix.ndim)
    print("Matrix shape:", matrix.shape)
    print("Matrix dtype:", matrix.dtype)


if __name__ == "__main__":
    main()
