import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # Write code here
    np.asarray(x, dtype=float)
    np.asarray(y, dtype=float)

    return np.dot(x, y)