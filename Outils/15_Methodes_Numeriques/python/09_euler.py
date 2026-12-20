import matplotlib.pyplot as plt
from math import exp

def euler(F, x0, y0, xmax, h):
    """Approximation de la solution de y' = F(x, y), y(x0) = y0, avec un pas h"""
    X, Y = [x0], [y0]
    while X[-1] < xmax:
        x, y = X[-1], Y[-1]
        X.append(x + h)
        Y.append(y + h * F(x, y))     # approximation affine : y(x+h) ~ y(x) + h y'(x)
    return X, Y

# 1ère : construction de l'exponentielle  (y' = y, y(0) = 1)
for h in [0.5, 0.2, 0.05]:
    X, Y = euler(lambda x, y: y, 0, 1, 2, h)
    plt.plot(X, Y, label="h = " + str(h))
X = [k / 100 for k in range(201)]
plt.plot(X, [exp(x) for x in X], "k--", label="exp")
plt.legend()
plt.show()

# Terminale : y' = a y + b, par exemple y' = -0.5 y + 2, y(0) = 0
X, Y = euler(lambda x, y: -0.5 * y + 2, 0, 0, 10, 0.1)
print(Y[-1])     # proche de la valeur d'équilibre -b/a = 4
