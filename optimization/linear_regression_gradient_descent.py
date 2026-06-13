"""
Linear Regression with Gradient Descent
Implement linear regression using gradient descent optimization.

Source: DeepML
"""

import numpy as np


def linear_regression_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float, iterations: int) -> np.ndarray:
	"""
	Perform linear regression using gradient descent.

	m = number of training examples
	n = number of parameters (features), technically n-1 features, 1st column is for intercept

	X: shape (m, n), `m` training examples with `n` input values for each feature
	y: shape (m, 1) array with the target values (ground truth)
	alpha: learning rate
	iterations: number of gradient descent steps
	"""

	m, n = X.shape
	y = y.reshape(-1, 1) 	# Make sure y is a column vector
	theta = np.zeros((n, 1))

	for _ in range(iterations):
		# Predictions
		preds = X @ theta                 # (m, 1)

		# Errors
		error = preds - y                 # (m, 1)

		# Gradient
		grad = (1 / m) * (X.T @ error)    # (n, 1)

		# Update parameters
		theta -= alpha * grad

	return np.round(theta.flatten(), 4) 	# Rounded to 4 decimals


if __name__ == "__main__":
	# Simple test case: y = 2x + 1
	X = np.array([[1.0, 1.0],
				[1.0, 2.0],
				[1.0, 3.0],
				[1.0, 4.0]])
	y = np.array([3.0, 5.0, 7.0, 9.0])
	alpha = 0.1
	iterations = 1000

	theta = linear_regression_gradient_descent(X, y, alpha, iterations)
	print("Learned parameters:", theta)
	# Expected output is close to [1.0, 2.0]
