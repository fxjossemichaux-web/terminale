def parties_2(E):
    return [[E[i], E[j]] for i in range(len(E)) for j in range(i + 1, len(E))]

def parties_3(E):
    n = len(E)
    return [[E[i], E[j], E[k]] for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n)]

E = ["a", "b", "c", "d", "e"]
print(parties_2(E), len(parties_2(E)))    # C(5,2) = 10
print(len(parties_3(E)))                  # C(5,3) = 10
