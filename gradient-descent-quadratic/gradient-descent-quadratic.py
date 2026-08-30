def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    # Write code here
    final_x = x0
    for s in range(steps):
        grad = 2*a*final_x+b
        final_x = final_x - lr * grad
    return float(final_x)
    