from random import randint

def permutations(L):
    """Liste de toutes les permutations de la liste L"""
    if len(L) <= 1:
        return [L]
    resultat = []
    for i in range(len(L)):
        reste = L[:i] + L[i+1:]
        for p in permutations(reste):
            resultat.append([L[i]] + p)
    return resultat

def permutation_aleatoire(L):
    """Mélange de Fisher-Yates : chaque permutation a la même probabilité"""
    L = L[:]
    for i in range(len(L) - 1, 0, -1):
        j = randint(0, i)
        L[i], L[j] = L[j], L[i]
    return L

print(permutations(["a", "b", "c"]))
print(len(permutations([1, 2, 3, 4, 5])))   # 5! = 120
print(permutation_aleatoire(list(range(10))))
