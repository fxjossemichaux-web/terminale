def syracuse(u0):
    """Liste des termes de la suite de Syracuse jusqu'au premier 1"""
    L = [u0]
    while L[-1] != 1:
        u = L[-1]
        if u % 2 == 0:
            L.append(u // 2)
        else:
            L.append(3 * u + 1)
    return L

def fibonacci(n):
    """Liste des n premiers termes de la suite de Fibonacci"""
    L = [1, 1]
    while len(L) < n:
        L.append(L[-1] + L[-2])
    return L[:n]

print(syracuse(27)[:15], len(syracuse(27)) - 1)   # temps de vol de 27
print(fibonacci(15))
