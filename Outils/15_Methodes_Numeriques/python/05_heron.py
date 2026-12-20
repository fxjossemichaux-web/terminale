# Méthode de Héron : approximation de racine(a)
def heron(a, x0=1, n=6):
    x = x0
    for k in range(n):
        x = (x + a / x) / 2      # moyenne de x et de a/x
        print(k + 1, x)
    return x

heron(2)
