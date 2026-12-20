# Exemples du chapitre « Loi des grands nombres » : convergence de la fréquence de Pile vers p,
# et proportion de fréquences hors de l'intervalle [p - r ; p + r] avec r = racine(p(1-p)/(alpha n))
from random import random
from math import sqrt
import matplotlib.pyplot as plt

def trace_convergence(N=2000, p=0.5):
    frequences, succes = [], 0
    for k in range(1, N + 1):
        if random() < p:
            succes += 1
        frequences.append(succes / k)
    plt.plot(range(1, N + 1), frequences, lw=0.8)
    plt.axhline(p, color="red", linestyle="--")
    plt.xlabel("nombre de lancers n")
    plt.ylabel("fréquence de Pile")
    plt.show()

def verif_fluctuation(n=200, p=0.5, alpha=0.05, n_simu=10000):
    r = sqrt(p * (1 - p) / (alpha * n))          # rayon donné par Bienaymé-Tchebychev
    dehors = sum(1 for _ in range(n_simu)
                 if abs(sum(1 for _ in range(n) if random() < p) / n - p) > r)
    print("r =", round(r, 4), "  proportion hors intervalle :", dehors / n_simu, "<= alpha =", alpha)

trace_convergence()
verif_fluctuation()
