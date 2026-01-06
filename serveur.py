from crypto import chiffrer

class Serveur:
    def __init__(self):
        self.compteurs = {}
    
    def ajouter_compteur(self, id_compteur, cle):
        self.compteurs[str(id_compteur)] = cle

    def generer_token(self, id_compteur, kwh):
        id_compteur = str(id_compteur)
        if id_compteur not in self.compteurs :
            print("❌Compteur inconnu")
            return None
        cle = self.compteurs[id_compteur]
        message = id_compteur + str(kwh)
        token = chiffrer(message, cle)
        return token