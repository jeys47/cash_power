from compteur import Compteur
from serveur import Serveur

serveur = Serveur()
serveur.ajouter_compteur("12345678", 9876)

compteur = Compteur("12345678", 9876)

while True :
    print("\n1 . Acheter electricite")
    print("2. Entrer token")
    print("3. Consommer")
    print("4. Etat compteur")
    print("0. Quitter")

    choix = input("Choix : ")

    if choix == '1':
        kwh = input("KWh a acheter : ")
        token = serveur.generer_token("12345678", kwh)
        print("Token : ", token)
    elif choix == '2':
        token = input("Entrer le token : ")
        compteur.entrer_token(token)
    elif choix == '3':
        kwh = int(input("KWh a consommer : "))
        compteur.consommer(kwh)
    elif choix == '4':
        compteur.afficher_etat()
    elif choix == '0':
        break