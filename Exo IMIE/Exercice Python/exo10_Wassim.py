# Exercice 10.2

def ecrire_annuaire():
    with open("annuaire.txt", "a") as fichier:
        while True:

            nom = input("Entrez un nom (ou laissez vide pour arrêter) : ")
            
            if nom == "":
                break  

            numero = input(f"Entrez le numéro de téléphone pour {nom} : ")

            fichier.write(f"{nom}:{numero}\n")

    print("Les informations ont été ajoutées dans l'annuaire.")

ecrire_annuaire()


def rechercher_annuaire():
    try:

        with open("annuaire.txt", "r") as fichier:
            annuaire = fichier.readlines() 
            
        while True:
            nom = input("Entrez un nom à rechercher (ou laissez vide pour arrêter) : ")

            if nom == "":
                break  


            trouve = False
            for ligne in annuaire:

                nom_enregistre, numero = ligne.strip().split(":")
                if nom_enregistre.lower() == nom.lower():
                    print(f"Le numéro de téléphone de {nom_enregistre} est : {numero}")
                    trouve = True
                    break

            if not trouve:
                print(f"Aucun numéro trouvé pour {nom}.")

    except FileNotFoundError:
        print("Le fichier annuaire.txt n'existe pas encore. Veuillez d'abord ajouter des entrées.")

rechercher_annuaire()