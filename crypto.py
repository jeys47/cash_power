def chiffrer(message, cle):
    resultat = ""
    cle = str(cle)
    for i, c in enumerate(message):
        m = int(c)
        k = int(cle[i % len(cle)])
        resultat += str((m + k) %10)
    return resultat

def dechiffrer(token, cle):
    resultat = ""
    cle = str(cle)
    for i, c in enumerate(token):
        t = int(c)
        k = int(cle[i % len(cle)])
        resultat += str((t - k + 10) %10)
    return resultat