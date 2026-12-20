# Exemple du chapitre « Loi des grands nombres » : fréquence de |X - mu| >= k sigma pour X ~ B(100 ; 0.8),
# comparée à la borne de Bienaymé-Tchebychev 1/k^2
from random import random

def simule_binomiale(n, p):
    return sum(1 for _ in range(n) if random() < p)

def freq_ecart(n_simu, n=100, p=0.8, k=2):
    mu = n * p
    sigma = (n * p * (1 - p)) ** 0.5
    compteur = sum(1 for _ in range(n_simu) if abs(simule_binomiale(n, p) - mu) >= k * sigma)
    return compteur / n_simu

for k in [1, 2, 3]:
    print("k =", k, ": fréquence simulée =", freq_ecart(10000, k=k), "  borne B.-T. =", 1 / k**2)
