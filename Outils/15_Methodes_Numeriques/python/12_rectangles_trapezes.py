from math import exp

def f(x):
    return exp(-x**2)

def rectangles_gauche(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + k*h) for k in range(n))

def milieux(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + (k + 0.5)*h) for k in range(n))

def trapezes(f, a, b, n):
    h = (b - a) / n
    return h * (f(a)/2 + sum(f(a + k*h) for k in range(1, n)) + f(b)/2)

for n in [4, 10, 100]:
    print(n, rectangles_gauche(f, 0, 1, n), milieux(f, 0, 1, n), trapezes(f, 0, 1, n))
