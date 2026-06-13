"""
Scalar Multiplication
Multiply a scalar with a matrix or vector.

Source: DeepML
"""

import numpy as np


def scalar_multiply(
    matrix: list[list[int | float]],
    scalar: int | float
) -> list[list[int | float]] | int:

    # ---- validation ----
    if not matrix:
        return -1

    cols = len(matrix[0])
    for row in matrix:
        if len(row) != cols:
            return -1

    # ---- scalar multiplication ----
    result: list[list[int | float]] = []

    for row in matrix:
        new_row = []
        for val in row:
            new_row.append(val * scalar)
        result.append(new_row)

    return result


if __name__ == "__main__":
    # Example usage
    scalar = 2
    vector = np.array([1, 2, 3])
    matrix = np.array([[1, 2], [3, 4]])
    
    print(f"Scalar: {scalar}")
    print(f"Vector: {vector}")
    print(f"Scalar * Vector: {scalar_multiply(scalar, vector)}")
    print(f"\nMatrix:\n{matrix}")
    print(f"Scalar * Matrix:\n{scalar_multiply(scalar, matrix)}")
