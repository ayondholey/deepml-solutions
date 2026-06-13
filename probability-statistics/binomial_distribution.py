"""
Binomial Distribution
Model the probability of k successes in n independent trials.

Source: DeepML
"""

import numpy as np
import math

def binomial_probability(n: int, k: int, p: float) -> float:
    """
    Calculate the probability of exactly k successes in n Bernoulli trials.
    
    Args:
        n: Total number of trials
        k: Number of successes
        p: Probability of success on each trial
    
    Returns:
        Probability of k successes
    """
    # Your code here
    f_n = math.factorial(n)
    f_k = math.factorial(k)
    diff = n - k
    f_diff = math.factorial(diff)
    n_k = f_n / (f_k * f_diff)
    
    val = n_k * (p ** k) * ((1-p) ** diff)
    

    return val


# Example usage
if __name__ == "__main__":
    n = 10  # Total trials
    k = 3   # Number of successes
    p = 0.5  # Probability of success on each trial
    probability = binomial_probability(n, k, p)
    print(f"Probability of {k} successes in {n} trials with p={p}: {probability:.6f}")     
