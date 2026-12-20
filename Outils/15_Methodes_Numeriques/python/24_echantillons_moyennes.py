from random import random
from math import sqrt

def moyenne_echantillon(n, p):
    return sum(1 if random() < p else 0 for k in range(n)) / n

def etude(N, n, p):
    """N échantillons de taille n d'une loi de Bernoulli de paramètre p :
    écart type des moyennes et proportions d'écarts à p inférieurs à k sigma / racine(n)"""
    M = [moyenne_echantillon(n, p) for i in range(N)]
    m = sum(M) / N
    s = sqrt(sum((x - m)**2 for x in M) / N)
    sigma = sqrt(p * (1 - p))
    print("écart type des moyennes :", round(s, 4), "  sigma / racine(n) :", round(sigma / sqrt(n), 4))
    for k in [1, 2, 3]:
        prop = sum(1 for x in M if abs(x - p) <= k * sigma / sqrt(n)) / N
        print("k =", k, ":", prop)

etude(1000, 100, 0.3)
