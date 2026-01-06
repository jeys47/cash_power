from crypto import dechiffrer

class Compteur:
    def __init__(self, id_compteur, cle):
        self.id = str(id_compteur)
        self.cle = cle
        self.credit = 0
        self.tokens_utilises = set()

    def entrer_token(self, token):
        if token in self.tokens_utilises:
            print("❌ Token deja utilise")
            return 
        message = dechiffrer(token, self.cle)
        id_msg = message[:len(self.id)]
        kwh = int(message[len(self.id):])

        if id_msg != self.id:
            print("Token invalide pour ce compteur")
            return
        self.credit += kwh
        self.tokens_utilises.add(token)
        print(f" Recharge reussie : + {kwh} KWh")

    def consommer(self, kwh):
        if self.credit >= kwh:
            self.credit -= kwh
            print(f"Consommation : {kwh} KWh")
        else:
            print("Credit insuffisant !")
    
    def afficher_etat(self):
        print(f" Compteur {self.id} | Credit : {self.credit} KWh")