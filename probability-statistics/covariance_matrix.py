"""
Covariance Matrix
Calculate covariance between variables in a dataset.

Source: DeepML
"""

import numpy as np


def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Number of features
    f = len(vectors)
    if f == 0:
        return []

    # Number of observations
    m = len(vectors[0])
    if m < 2:
        raise ValueError("At least two observations required")

    # 1ï¸â£ Compute mean of each feature
    means = [0.0] * f
    for i in range(f):
        total = 0.0
        for k in range(m):
            total += vectors[i][k]
        means[i] = total / m

    # 2ï¸â£ Compute covariance matrix (f x f)
    cov_matrix = [[0.0] * f for _ in range(f)]

    for i in range(f):
        for j in range(f):
            cov_sum = 0.0
            for k in range(m):
                cov_sum += (
                    (vectors[i][k] - means[i]) *
                    (vectors[j][k] - means[j])
                )
            cov_matrix[i][j] = cov_sum / (m - 1)

    return cov_matrix


if __name__ == "__main__":
    # Smallest example usage test case
    data = [
        [1.0, 2.0, 3.0],
        [2.0, 4.0, 6.0],
    ]
    cov = calculate_covariance_matrix(data)
    print("Covariance matrix:", cov)
