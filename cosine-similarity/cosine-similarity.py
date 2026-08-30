import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    l2_a = np.linalg.norm(a)
    l2_b = np.linalg.norm(b)
    if l2_a == 0 or l2_b == 0:
        return float(0)
    return float(np.dot(a,b) / (l2_a * l2_b))