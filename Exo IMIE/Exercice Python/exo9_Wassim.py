# Exercice 9.2 

# import math

# def calculer_chances(n, p):
#     # Calcul de X (chances dans l'ordre)
#     X = math.factorial(n) / math.factorial(n - p)
    
#     # Calcul de Y (chances dans le désordre)
#     Y = math.factorial(n) / (math.factorial(p) * math.factorial(n - p))
    
#     # Affichage des résultats
#     print(f"Dans l'ordre : une chance sur {int(X)} de gagner")
#     print(f"Dans le désordre : une chance sur {int(Y)} de gagner")

# # Demander à l'utilisateur le nombre de chevaux partants et joués
# n = int(input("Entrez le nombre de chevaux partants : "))
# p = int(input("Entrez le nombre de chevaux joués : "))

# # Appel de la fonction pour calculer les chances
# calculer_chances(n, p)

# Exercice 9.3

def compter_voyelles(chaine):
    voyelles = "aeiouyAEIOUY"  # Liste des voyelles
    compteur = 0
    
    # Parcourir chaque caractère de la chaîne
    for caractere in chaine:
        if caractere in voyelles:  # Vérifier si le caractère est une voyelle
            compteur += 1
    
    return compteur  # Retourner le nombre de voyelles

# Test de la fonction avec la chaîne donnée
chaine_test = "Je test la fonction"
nombre_voyelles = compter_voyelles(chaine_test)

# Affichage du résultat
print(f"Le nombre de voyelles dans la chaîne est : {nombre_voyelles}")

