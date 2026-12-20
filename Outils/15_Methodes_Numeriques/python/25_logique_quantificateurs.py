# Quantificateurs et ensembles avec des listes
E = list(range(1, 21))                       # E = {1, ..., 20}
A = [x for x in E if x % 2 == 0]             # A = nombres pairs de E
B = [x for x in E if x % 3 == 0]             # B = multiples de 3 de E
print([x for x in E if x in A and x not in B])   # A inter (complémentaire de B)

def est_premier(n):
    return n >= 2 and all(n % d != 0 for d in range(2, n))

# « pour tout n de 0 à 39, n**2 + n + 41 est premier » : vrai
print(all(est_premier(n**2 + n + 41) for n in range(40)))
# ... mais faux pour n de 0 à 40 : on cherche un contre-exemple
print([n for n in range(41) if not est_premier(n**2 + n + 41)])
# « il existe n tel que 2^n - 1 soit premier et n non premier » ?
print(any(est_premier(2**n - 1) and not est_premier(n) for n in range(2, 30)))
