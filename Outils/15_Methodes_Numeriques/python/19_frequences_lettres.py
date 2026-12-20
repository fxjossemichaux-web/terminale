def frequences(texte):
    """Fréquence (en %) de chaque lettre de a à z dans le texte"""
    texte = texte.lower()
    lettres = [c for c in texte if "a" <= c <= "z"]
    return {c: round(100 * lettres.count(c) / len(lettres), 1)
            for c in "abcdefghijklmnopqrstuvwxyz"}

texte = """Les mathematiques sont la reine des sciences et l'arithmetique
est la reine des mathematiques"""
f = frequences(texte)
print(sorted(f.items(), key=lambda t: -t[1])[:5])   # les 5 lettres les plus fréquentes
