from random import random

def bernoulli(p):
    return 1 if random() < p else 0

def echantillon(n, p):
    """Échantillon de taille n de la loi de Bernoulli de paramètre p"""
    return [bernoulli(p) for k in range(n)]

def galton(n, N):
    """N billes sur une planche à n rangées : la case d'arrivée est le nombre
    de rebonds à droite, qui suit la loi binomiale B(n ; 1/2)"""
    cases = [0] * (n + 1)
    for bille in range(N):
        cases[sum(echantillon(n, 0.5))] += 1
    return cases

print(echantillon(10, 0.3))
for k, c in enumerate(galton(10, 1000)):
    print(k, "*" * (c // 5))
