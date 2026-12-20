from math import log

def brouncker(p):
    """Aire sous 1/x entre 1 et 2 découpée en rectangles de largeur 1/2^k (k <= p) :
    ln 2 = 1/(1x2) + 1/(3x4) + 1/(5x6) + ..."""
    return sum(1 / ((2*k - 1) * (2*k)) for k in range(1, 2**p + 1))

for p in range(1, 12):
    print(2**p, brouncker(p), log(2) - brouncker(p))
