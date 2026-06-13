"""d
Poisson Distribution
Model the probability of a given number of events occurring in a fixed interval.

Source: DeepML
"""

import numpy as np
import math


def poisson_probability(k, lam):
    """
    Calculate the probability of observing exactly k events in a fixed interval,
    given the mean rate of events lam, using the Poisson distribution formula.
    :param k: Number of events (non-negative integer)
    :param lam: The average rate (mean) of occurrences in a fixed interval
    """
    if k < 0 or not isinstance(k, int):
        raise ValueError("k must be a non-negative integer")
    if lam < 0:
        raise ValueError("lam must be non-negative")

    return math.exp(-lam) * (lam ** k) / math.factorial(k)


def poisson_pmf(k, lam):
    return poisson_probability(k, lam)


def poisson_cdf(k, lam):
    if k < 0 or not isinstance(k, int):
        raise ValueError("k must be a non-negative integer")
    return sum(poisson_pmf(i, lam) for i in range(k + 1))


def poisson_mean_variance(lam):
    if lam < 0:
        raise ValueError("lam must be non-negative")
    return lam, lam


def poisson_random_sample(lam, size=1):
    if lam < 0:
        raise ValueError("lam must be non-negative")
    return np.random.poisson(lam, size)


if __name__ == "__main__":
    # Example usage
    lambda_val = 3  # Average of 3 events per interval

    print("Poisson Distribution Examples (λ = 3)")
    print("=" * 40)
    for k in range(6):
        pmf = poisson_pmf(k, lambda_val)
        cdf = poisson_cdf(k, lambda_val)
        print(f"P(X = {k}): {pmf:.4f}, P(X ≤ {k}): {cdf:.4f}")

    mean, variance = poisson_mean_variance(lambda_val)
    print(f"\nMean: {mean}, Variance: {variance}")

    # Random samples
    samples = poisson_random_sample(lambda_val, 1000)
    print(f"\nSample mean (from 1000 samples): {np.mean(samples):.4f}")
    print(f"Sample variance: {np.var(samples):.4f}")
