"""
Mean by Row and Column
Calculate mean values along rows and columns of a matrix.

Source: DeepML
"""

import numpy as np


def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    # ---- validation ----
    if not matrix or not matrix[0]:
        return []

    rows = len(matrix)
    cols = len(matrix[0])

    # check rectangular matrix
    for row in matrix:
        if len(row) != cols:
            return []

    means: list[float] = []

    # ---- row-wise mean ----
    if mode == "row":
        for i in range(rows):
            s = 0.0
            for j in range(cols):
                s += matrix[i][j]
            means.append(s / cols)

    # ---- column-wise mean ----
    elif mode == "column":
        for j in range(cols):
            s = 0.0
            for i in range(rows):
                s += matrix[i][j]
            means.append(s / rows)

    else:
        return []

    return means

if __name__ == "__main__":
    # Example usage
    A = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    print(f"Matrix:\n{A}")
    print(f"\nMean by row: {calculate_matrix_mean(A.tolist(), 'row')}")
    print(f"Mean by column: {calculate_matrix_mean(A.tolist(), 'column')}")
