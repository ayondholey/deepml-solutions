""" 
Problem: Eigenvalues 
Calculate eigenvalues of a matrix.

Source: DeepML
"""

import numpy as np


def calculate_eigenvalues(matrix: list[list[float | int]]) -> list[float]:
    """
    Calculate eigenvalues of a 2x2 matrix and return them sorted (highest to lowest).
    """

    # ---- validation ----
    if (not matrix 
        or len(matrix) != 2 
        or len(matrix[0]) != 2 
        or len(matrix[1]) != 2
        ):
        return []

    a , b = matrix[0]
    c , d = matrix[1]

    trace = a+d
    det = a*d - b*c

    discreminator = trace ** 2 - 4 * det
    sqrt_disc = discreminator ** 0.5

    l1 = (trace + sqrt_disc) / 2
    l2 = (trace - sqrt_disc) / 2




    eigenvalues = sorted([l1, l2], reverse=True)

    return eigenvalues


if __name__ == "__main__":
    matrix = [[4, 1], [2, 3]]
    eigenvalues = calculate_eigenvalues(matrix)
    print("Matrix:", matrix)
    print("Eigenvalues:", eigenvalues)

