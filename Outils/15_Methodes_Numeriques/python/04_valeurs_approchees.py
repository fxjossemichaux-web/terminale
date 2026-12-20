from math import sqrt, pi, e, log

# e : suite (1 + 1/n)^n  (1ère)  et somme des 1/k!  (beaucoup plus rapide)
def approx_e(n):
    return (1 + 1/n)**n

def approx_e_somme(n):
    s, terme = 1, 1
    for k in range(1, n + 1):
        terme = terme / k
        s = s + terme
    return s

# nombre d'or : quotients de termes consécutifs de Fibonacci
def approx_phi(n):
    a, b = 1, 1
    for k in range(n):
        a, b = b, a + b
    return b / a

# ln(2) : 1 - 1/2 + 1/3 - 1/4 + ...   (convergence lente)
def approx_ln2(n):
    return sum((-1)**(k + 1) / k for k in range(1, n + 1))

# pi : formule de Leibniz  1 - 1/3 + 1/5 - ...  = pi/4
def approx_pi(n):
    return 4 * sum((-1)**k / (2*k + 1) for k in range(n))

for f, vraie in [(approx_e, e), (approx_e_somme, e), (approx_phi, (1 + sqrt(5))/2),
                 (approx_ln2, log(2)), (approx_pi, pi)]:
    print(f.__name__, f(100), abs(f(100) - vraie))
