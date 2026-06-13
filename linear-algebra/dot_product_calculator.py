"""
Problem:Dot Product Calculator
Compute the dot product of two vectors.

Source: DeepML
"""

import numpy as np

def calculate_dot_product(vec1, vec2) -> float:
    """
    Calculate the dot product of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    """
    # ---- validation ----
    if vec1.ndim != 1 or vec2.ndim != 1:
        return -1

    if vec1.size != vec2.size:
        return -1

    # ---- dot product ----
    return float(np.dot(vec1, vec2))

# Example usage:            
v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])
result = calculate_dot_product(v1, v2)
print(f"Vector 1: {v1}")
print(f"Vector 2: {v2}")
print(f"Dot Product: {result}")