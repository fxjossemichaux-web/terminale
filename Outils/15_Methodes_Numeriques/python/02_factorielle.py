def factorielle(n):
    f = 1
    for k in range(2, n + 1):
        f = f * k
    return f

def factorielle_rec(n):          # version récursive
    if n == 0:
        return 1
    return n * factorielle_rec(n - 1)

print([factorielle(n) for n in range(11)])
