# Suite définie par u(0) = 2 et u(n+1) = 0.8*u(n) + 3
def terme(n):
    u = 2
    for k in range(n):
        u = 0.8 * u + 3
    return u

def somme(n):
    """Somme u(0) + u(1) + ... + u(n)"""
    u, s = 2, 2
    for k in range(n):
        u = 0.8 * u + 3
        s = s + u
    return s

def seuil(A):
    """Plus petit rang n tel que u(n) > A"""
    n, u = 0, 2
    while u <= A:
        u = 0.8 * u + 3
        n = n + 1
    return n

print(terme(10), somme(10), seuil(14.9))
