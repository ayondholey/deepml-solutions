"""
Normal Distribution PDF
Calculate the probability density function of the normal distribution.

Source: DeepML
"""

import math
from typing import Union

Number = Union[int, float]


def normal_pdf(x: Number, mean: Number, std_dev: Number) -> float:
    """Calculate the probability density function (PDF) of the normal distribution.

    Args:
        x: The value at which the PDF is evaluated.
        mean: The mean of the distribution.
        std_dev: The standard deviation of the distribution.

    Returns:
        The PDF value for the normal distribution.

    Raises:
        ValueError: If std_dev is not positive.
    """
    if std_dev <= 0:
        raise ValueError("Standard deviation must be positive")

    pi = math.pi
    exponent = -((x - mean) ** 2) / (2 * std_dev ** 2)
    denominator = math.sqrt(2 * pi * (std_dev ** 2))
    return math.exp(exponent) / denominator


# Example usage
if __name__ == "__main__":          
    x = 0
    mean = 0
    std_dev = 1
    pdf_value = normal_pdf(x, mean, std_dev)
    print(f"Normal PDF at x={x} with mean={mean} and std_dev={std_dev}: {pdf_value:.6f}")   


