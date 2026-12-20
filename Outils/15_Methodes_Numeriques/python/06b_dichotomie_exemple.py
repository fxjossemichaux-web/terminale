# Exemple du chapitre « Composition, continuité et convexité » : résoudre exp(-x) = x sur [0 ; 1] à 1e-5 près
from math import exp

def f(x):
    return exp(-x) - x          # continue, strictement décroissante, f(0) > 0 > f(1)

a, b = 0, 1
eps = 1e-5
while b - a > eps:
    c = (a + b) / 2
    if f(a) * f(c) > 0:         # même signe : la solution est dans [c ; b]
        a = c
    else:                       # sinon elle est dans [a ; c]
        b = c
print("solution comprise entre", a, "et", b)
