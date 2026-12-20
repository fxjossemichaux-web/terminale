def f(x):
    return x**3 + x - 1

def dichotomie(f, a, b, precision):
    """f continue sur [a ; b], f(a) et f(b) de signes contraires"""
    while b - a > precision:
        m = (a + b) / 2
        if f(a) * f(m) <= 0:     # la racine est dans [a ; m]
            b = m
        else:                    # la racine est dans [m ; b]
            a = m
    return a, b

def balayage(f, a, pas):
    """f croissante, f(a) < 0 : on avance jusqu'au changement de signe"""
    x = a
    while f(x + pas) < 0:
        x = x + pas
    return x, x + pas

print(dichotomie(f, 0, 1, 1e-6))
print(balayage(f, 0, 0.01))
