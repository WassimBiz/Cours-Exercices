# Exercice 5.3

# nombre1 = float(input("Saisir le premier nombre : "))
# nombre2 = float(input("Saisir le deuxième nombre : "))

# # Vérification du signe du produit sans le calculer directement

# if (nombre1 > 0 and nombre2 > 0) or (nombre1 < 0 and nombre2 < 0):
#     print("Le produit des deux nombres est positif.")
# else:
#     print("Le produit des deux nombres est négatif.")
    
# # Exercice 5.4

# nom1 = input("Saisir le premier nom : ")
# nom2 = input("Saisir le deuxième nom : ")
# nom3 = input("Saisir le troisième nom : ")

# # Vérification de l'ordre alphabétique

# if nom1 <= nom2 <= nom3:
#     print("Les noms sont dans l'ordre alphabétique.")
# else:
#     print("Les noms ne sont pas dans l'ordre alphabétique.")
    

# Exercice 5.5

# age = int(input("Saisir votre âge : "))
# carte_abonnement = input("Avez-vous une carte d'abonnement ? (oui/non) : ").lower()

# # Calcul du prix sans carte
# if age > 25:
#     prix = 10
# else:
#     prix = 7.5

# # Appliquer la réduction si l'utilisateur a une carte d'abonnement
# if carte_abonnement == "oui":
#     prix *= 0.8  # Réduction de 20%

# # Affichage du prix final
# print(f"Le prix du billet est de {prix:.2f} €")

# # Exercice 5.6 

# annee = int(input("Entrez une année : "))
23
# # Vérifier si l'année est bissextile
# if (annee % 4 == 0 and annee % 100 != 0) or (annee % 400 == 0):
#     print(f"L'année {annee} est bissextile.")
# else:
#     print(f"L'année {annee} n'est pas bissextile.")
    
# Exercice 5.7

# heure = int(input("Entrez l'heure (entre 0 et 23) : "))
# minutes = int(input("Entrez les minutes (entre 0 et 59) : "))

# # Ajouter une minute
# minutes += 1

# # Si les minutes atteignent 60, passer à l'heure suivante
# if minutes == 60:
#     minutes = 0
#     heure += 1

# # Si l'heure atteint 24, revenir à 0 (minuit)
# if heure == 24:
#     heure = 0

# # Affichage du résultat
# if heure == 1:
#     print(f"Dans une minute, il sera {heure} heure {minutes:02d}.")
# else:
#     print(f"Dans une minute, il sera {heure} heures {minutes:02d}.")
    
# Exercice 5.8

# nb_photocopies = int(input("Entrez le nombre de photocopies effectuées : "))

# # Calculer la facture en fonction du nombre de photocopies
# if nb_photocopies <= 10:
#     facture = nb_photocopies * 0.10
# elif nb_photocopies <= 30:
#     facture = 10 * 0.10 + (nb_photocopies - 10) * 0.09
# else:
#     facture = 10 * 0.10 + 20 * 0.09 + (nb_photocopies - 30) * 0.08

# # Afficher le total de la facture
# print(f"Le montant total de la facture est de {facture:.2f} €.")

# Exercice 5.9

# age = int(input("Entrez votre âge : "))
# sexe = input("Entrez votre sexe (homme/femme) : ").lower()
# revenu = float(input("Entrez votre revenu imposable : "))

# Initialiser l'impôt à 0
# impot = 0

# Calcul de l'impôt pour les hommes
# if sexe == "homme" and age > 20:
#     if 20 <= age <= 40:
#         impot = revenu * 0.10
#     elif age > 40:
#         impot = revenu * 0.15

# # Calcul de l'impôt pour les femmes
# elif sexe == "femme" and 18 <= age <= 35:
#     impot = revenu * 0.10

# # Afficher le résultat
# if impot > 0:
#     print(f"Vous êtes imposable et vous devez payer {impot:.2f} € d'impôt.")
# else:
#     print("Vous n'êtes pas imposable.")

# Exercice 5.10 

age = int(input("Entrez votre âge : "))
annees_permis = int(input("Depuis combien d'années avez-vous le permis ? "))
accidents = int(input("Combien d'accidents avez-vous provoqué ? "))
anciennete = int(input("Depuis combien d'années êtes-vous client de la compagnie ? "))

# Initialiser le tarif à refusé
tarif = "refusé"

# Cas des conducteurs de moins de 25 ans avec moins de 2 ans de permis
if age < 25 and annees_permis < 2:
    if accidents == 0:
        tarif = "rouge"
    else:
        tarif = "refusé"

# Cas des conducteurs de moins de 25 ans avec plus de 2 ans de permis,
# ou des conducteurs de plus de 25 ans avec moins de 2 ans de permis
elif (age < 25 and annees_permis >= 2) or (age >= 25 and annees_permis < 2):
    if accidents == 0:
        tarif = "orange"
    elif accidents == 1:
        tarif = "rouge"
    else:
        tarif = "refusé"

# Cas des conducteurs de plus de 25 ans avec plus de 2 ans de permis
elif age >= 25 and annees_permis >= 2:
    if accidents == 0:
        tarif = "vert"
    elif accidents == 1:
        tarif = "orange"
    elif accidents == 2:
        tarif = "rouge"
    else:
        tarif = "refusé"

# Amélioration du tarif si le client est dans la compagnie depuis plus d'un an
if tarif != "refusé" and anciennete > 1:
    if tarif == "rouge":
        tarif = "orange"
    elif tarif == "orange":
        tarif = "vert"
    elif tarif == "vert":
        tarif = "bleu"

# Afficher le tarif ou indiquer que l'assurance est refusée
if tarif == "refusé":
    print("L'assurance est refusée.")
else:
    print(f"Votre tarif est : {tarif}.")