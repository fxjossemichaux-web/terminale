from math import sqrt, pi

def archimede(k):
    """Demi-périmètres des polygones réguliers à 6 x 2^k côtés inscrits
    et circonscrits au cercle de rayon 1 : ils encadrent pi."""
    c = 1                      # côté de l'hexagone inscrit
    n = 6
    for i in range(k):
        c = sqrt(2 - sqrt(4 - c**2))   # côté du polygone à 2n côtés
        n = 2 * n
    inscrit = n * c / 2
    circonscrit = inscrit / sqrt(1 - c**2 / 4)
    return n, inscrit, circonscrit

for k in range(6):
    print(archimede(k))
