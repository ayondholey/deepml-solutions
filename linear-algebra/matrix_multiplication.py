"""
Matrix Multiplication (Matrix times Matrix)
Compute the product of two matrices.

Source: DeepML
"""

import numpy as np


def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if not a or not b or not a[0] or not b[0]:
        return -1

    if len(a[0]) != len(b):
        return -1

    c:list[list[int|float]] = []

    for i in range(len(a)):
        new = []
        for j in range(len(b[0])):
            s = 0
            for k in range(len(b)):
                s += a[i][k] * b[k][j]
            new.append(s)
        c.append(new)

    return c


if __name__ == "__main__":
    # Example usage
    matrix_a = [
        [1, 2, 3],
        [4, 5, 6]
    ]
    matrix_b = [
        [7, 8],
        [9, 10],
        [11, 12]
    ]

    product = matrixmul(matrix_a, matrix_b)
    print("Matrix A:")
    for row in matrix_a:
        print(row)
    print("\nMatrix B:")
    for row in matrix_b:
        print(row)
    print("\nProduct:")
    for row in product:
        print(row)


