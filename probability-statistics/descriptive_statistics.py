""" 
Descriptive Statistics
Calculate basic statistical measures for datasets.

Source: DeepML
"""

import numpy as np

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    mean = np.mean(data)
    median = np.median(data)
    # Mode (NumPy doesn't provide direct mode)
    values, counts = np.unique(data, return_counts=True)
    mode = values[np.argmax(counts)]
    variance = np.var(data)
    standard_deviation = np.std(data)
    q1 = np.percentile(data, 25)
    q2 = np.percentile(data, 50)
    q3 = np.percentile(data, 75)
    
    IQR = q3 - q1
    
    return {
        "mean": mean,
        "median": median,
        "mode": mode,
        "variance": variance,
        "standard_deviation": standard_deviation,
        "percentiles": {
            "25th": q1,
            "50th": q2,
            "75th": q3
        },
        "IQR": IQR
    }


if __name__ == "__main__":
    sample_data = [12, 15, 12, 18, 20, 12, 17]
    statistics = descriptive_statistics(sample_data)
    print("Sample data:", sample_data)
    print("Descriptive statistics:")
    for key, value in statistics.items():
        print(key, ":", value)
