from math import comb

def proba_binom(n, p, k):
    return comb(n, k) * p**k * (1 - p)**(n - k)

def seuil(n, p, alpha):
    """Plus petit entier k tel que P(X > k) <= alpha, pour X ~ B(n ; p)"""
    k, cumul = 0, proba_binom(n, p, 0)      # cumul = P(X <= k)
    while 1 - cumul > alpha:
        k = k + 1
        cumul = cumul + proba_binom(n, p, k)
    return k

# Un avion de 200 places ; chaque client se présente avec probabilité 0.92.
# Combien de billets vendre au maximum pour que P(surréservation) <= 5 % ?
def billets_max(places, p, alpha):
    n = places
    while 1 - sum(proba_binom(n + 1, p, k) for k in range(places + 1)) <= alpha:
        n = n + 1
    return n

print(seuil(200, 0.92, 0.05), billets_max(200, 0.92, 0.05))
