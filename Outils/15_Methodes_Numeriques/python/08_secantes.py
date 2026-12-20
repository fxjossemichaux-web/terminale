def f(x):
    return x**2

def coeffs_secantes(f, a, h, n):
    """Coefficients directeurs des sécantes entre a et a + h, a + h/2, a + h/4..."""
    L = []
    for k in range(n):
        L.append((f(a + h) - f(a)) / h)
        h = h / 2
    return L

print(coeffs_secantes(f, 1, 1, 10))   # tend vers f'(1) = 2
