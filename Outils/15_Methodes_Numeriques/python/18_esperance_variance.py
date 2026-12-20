from math import sqrt

def esperance(valeurs, probas):
    return sum(x * p for x, p in zip(valeurs, probas))

def variance(valeurs, probas):
    m = esperance(valeurs, probas)
    return sum(p * (x - m)**2 for x, p in zip(valeurs, probas))

# gain à un jeu : -2 (p = 0.5), 1 (p = 0.3), 10 (p = 0.2)
X, P = [-2, 1, 10], [0.5, 0.3, 0.2]
print(esperance(X, P), variance(X, P), sqrt(variance(X, P)))
