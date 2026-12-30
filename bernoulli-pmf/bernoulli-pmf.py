import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    x = np.asarray(x)
    
    pmf = np.zeros(len(x))

    for i in range(len(x)):
        pmf[i] = pow(p, x[i]) * pow((1 - p), 1 - x[i])

    return {"pmf": pmf, "mean": p, "variance": p * (1 - p)}
    