"""
Matrix Transpose
Swap rows and columns of a matrix.

Source: DeepML
"""

import numpy as np


def transpose_matrix(a: list[list[int | float]]) -> list[list[int | float]] | int:
    """
    Transpose a 2D matrix by swapping rows and columns.
    """

    # ---- validation ----
    if not a:
        return -1

    cols = len(a[0])
    for row in a:
        if len(row) != cols:
            return -1   # ragged matrix

    rows = len(a)

    # ---- transpose ----
    result: list[list[int | float]] = []

    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(a[i][j])
        result.append(new_row)

    return result


if __name__ == "__main__":
    # Example usage
    A = np.array([[1, 2, 3], [4, 5, 6]])
    A_T = transpose_matrix(A)
    print(f"Original Matrix:\n{A}")
    print(f"Transposed Matrix:\n{A_T}")
