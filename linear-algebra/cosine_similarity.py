"""
Problem: 

Cosine Similarity
Measure the cosine of the angle between two vectors.

Source: DeepML
"""

import numpy as np

def cosine_similarity(v1, v2):
	# Implement your code here
    dott = np.dot(v1 , v2)
    magnitude_v1 = np.linalg.norm(v1)
    magnitude_v2 = np.linalg.norm(v2)
    
    if magnitude_v1 == 0 or magnitude_v2 == 0:
        return -1

    cos_sim = dott / (magnitude_v1 * magnitude_v2)
    rounded_cos_sim = np.around(cos_sim, decimals=3) 


    return rounded_cos_sim
print(cosine_similarity([1, 0], [0, 1]))  # Expected: 0.0