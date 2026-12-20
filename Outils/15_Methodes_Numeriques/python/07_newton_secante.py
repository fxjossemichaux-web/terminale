def f(x):
    return x**2 - 2

def fp(x):                       # dérivée de f
    return 2 * x

def newton(f, fp, x0, n):
    x = x0
    for k in range(n):
        x = x - f(x) / fp(x)     # abscisse où la tangente coupe l'axe
        print(k + 1, x)
    return x

def secante(f, x0, x1, n):
    for k in range(n):
        x0, x1 = x1, x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        print(k + 1, x1)
    return x1

newton(f, fp, 1, 5)
secante(f, 1, 2, 6)
