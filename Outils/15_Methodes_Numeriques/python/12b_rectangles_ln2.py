# Exemple du chapitre « Calcul intégral » : rectangles à gauche et à droite pour f(x) = 1/(x+1) sur [0 ; 1]
# S_g = somme des 1/(n+k-1), S_d = somme des 1/(n+k), k = 1..n ; valeur exacte ln 2
from math import log

for p in range(1, 7):
    n = 10**p
    Sg = sum(1 / (n + k - 1) for k in range(1, n + 1))
    Sd = sum(1 / (n + k) for k in range(1, n + 1))
    print("n = 10 **", p, "  Sg - ln2 =", Sg - log(2), "  Sd - ln2 =", Sd - log(2))
