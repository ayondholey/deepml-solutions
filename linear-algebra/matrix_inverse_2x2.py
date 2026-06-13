"""
2x2 Matrix Inverse
Calculate the inverse of a 2x2 matrix.

Source: DeepML
"""

import numpy as np


def inverse_2x2(matrix: list[list[float]]) -> list[list[float]] | None:
    """
    Calculate the inverse of a 2x2 matrix.
    
    Args:
        matrix: A 2x2 matrix represented as [[a, b], [c, d]]
    
    Returns:
        The inverse matrix as a 2x2 list, or None if the matrix is singular
        (i.e., determinant equals zero)
    """
    # Your code here
    col = len(matrix[0])
    
    if col != len(matrix):
        return -1

    det_mat = matrix[0][0]*matrix[1][1]-matrix[1][0]*matrix[0][1]
    if det_mat == 0:
        return None

    adj_mat = [[(matrix[1][1]),-(matrix[0][1])],
                [-(matrix[1][0]),(matrix[0][0])]]

    


    mat_inv: list[list[float]] = []

    for i in range(len(matrix)):
        p = []
        for j in range(len(matrix[0])):
            p.append(adj_mat[i][j]/det_mat)

        mat_inv.append(p)


    return mat_inv

# Example usage:
matrix = [[4, 7], [2, 6]]
inverse = inverse_2x2(matrix)
print("Matrix:", matrix)
print("Inverse:", inverse)