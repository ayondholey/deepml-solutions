"""

Matrix-Vector Dot Product
Compute the dot product of a matrix and a vector.

Source: DeepML
"""
import numpy as np

def matrix_dot_vector(
    a: list[list[int | float]],
    b: list[int | float]
) -> list[int | float] | int:

    # ----- basic validation -----
    if not a or not b:
        return -1

    row_len = len(b)

    for row in a:
        if len(row) != row_len:
            return -1

    # ----- computation -----
    result: list[int | float] = []

    for i in range(len(a)):
        s = 0
        for k in range(len(b)):
            s += a[i][k] * b[k]
        result.append(s)

    return result
    
A = np.array([[1, 2, 3], [4, 5, 6]])
v = np.array([1, 0, 1])
result = matrix_dot_vector(A, v)
print(f"Matrix:\n{A}")
print(f"Vector: {v}")
print(f"Result: {result}")
