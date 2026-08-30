from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean = np.mean(x)
    median = np.median(x)
    xCount = Counter(x).most_common()
    maxNum = xCount[0][-1]
    mode = np.sort([val for val, count in xCount if count == maxNum])[0]
    return {
        "mean": float(mean),
        "median": float(median),
        "mode": float(mode)
    }