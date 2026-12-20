from random import random

def aire_parabole(N):
    """Aire sous la courbe de x -> x^2 entre 0 et 1 (valeur exacte : 1/3)"""
    dessous = 0
    for k in range(N):
        x, y = random(), random()
        if y <= x**2:
            dessous = dessous + 1
    return dessous / N

def approx_pi(N):
    """Proportion de points du carré [0;1]^2 dans le quart de disque, multipliée par 4"""
    dedans = 0
    for k in range(N):
        x, y = random(), random()
        if x**2 + y**2 <= 1:
            dedans = dedans + 1
    return 4 * dedans / N

for N in [100, 10_000, 1_000_000]:
    print(N, aire_parabole(N), approx_pi(N))
