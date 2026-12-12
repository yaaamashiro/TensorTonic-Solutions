from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x = np.asarray(x)

    mode = x[0]
    c = Counter(x)
    for i in x:
        if c[i] > c[mode]:
            mode = i

    return {"mean": np.mean(x), "median": np.median(x), "mode": mode}
    