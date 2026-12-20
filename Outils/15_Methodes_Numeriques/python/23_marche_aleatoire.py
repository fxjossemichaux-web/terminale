from random import random
import matplotlib.pyplot as plt

def marche(n, p=0.5):
    """Positions successives d'une marche aléatoire de n pas (+1 avec proba p, -1 sinon)"""
    X = [0]
    for k in range(n):
        X.append(X[-1] + (1 if random() < p else -1))
    return X

for essai in range(5):
    plt.plot(marche(200))
plt.show()
