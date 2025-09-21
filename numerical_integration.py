
def trapezoidal_rule(f, a, b, N):
    """
    Approximate the definite integral of f from a to b using the trapezoidal rule.

    Parameters:
        f (function): The function to integrate.
        a (float): The lower limit of integration.
        b (float): The upper limit of integration.
        N (int): The number of subintervals (and trapezoids).

    Returns:
        float: The approximate definite integral.
    """
    if N <= 0:
        raise ValueError("Number of subintervals (N) must be a positive integer.")

    h = (b - a) / N
    integral = 0.5 * (f(a) + f(b))

    for i in range(1, N):
        integral += f(a + i * h)

    return integral * h

if __name__ == "__main__":
    # Example usage: Integrate x^2 from 0 to 1
    def my_function(x):
        return x**2

    a = 0
    b = 1
    N = 100

    approx_integral = trapezoidal_rule(my_function, a, b, N)
    print(f"Approximate integral of x^2 from {a} to {b} with N={N}: {approx_integral}")

    # The exact integral of x^2 from 0 to 1 is 1/3 (0.3333...)
    exact_integral = 1/3
    print(f"Exact integral: {exact_integral}")
    print(f"Error: {abs(exact_integral - approx_integral)}")
