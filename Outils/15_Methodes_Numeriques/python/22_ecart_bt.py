from math import comb, sqrt

def proba_ecart(n, p):
    """P(|S_n - pn| > racine(n)) pour S_n ~ B(n ; p)"""
    return sum(comb(n, k) * p**k * (1 - p)**(n - k)
               for k in range(n + 1) if abs(k - p*n) > sqrt(n))

for n in [10, 50, 100, 500]:
    p = 0.5
    borne_BT = n * p * (1 - p) / n           # V(S_n) / (racine n)^2 = p(1-p)
    print(n, round(proba_ecart(n, p), 4), "borne de Bienaymé-Tchebychev :", borne_BT)
