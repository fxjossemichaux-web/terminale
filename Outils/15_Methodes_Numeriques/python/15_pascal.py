def ligne_suivante(L):
    """Ligne n+1 du triangle de Pascal à partir de la ligne n"""
    return [1] + [L[k] + L[k + 1] for k in range(len(L) - 1)] + [1]

def coefficients_binomiaux(n):
    L = [1]
    for k in range(n):
        L = ligne_suivante(L)
    return L

for n in range(8):
    print(coefficients_binomiaux(n))
