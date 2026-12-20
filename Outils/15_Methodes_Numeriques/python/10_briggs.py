from math import sqrt, log

def briggs(x, n=20):
    """ln(x) ~ 2^n (racine 2^n-ième de x - 1) : on extrait n racines carrées"""
    for k in range(n):
        x = sqrt(x)
    return 2**n * (x - 1)

for n in [5, 10, 20, 30]:
    print(n, briggs(10, n), log(10))
