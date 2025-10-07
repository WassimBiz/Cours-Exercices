# Exercice 6.2

# nombre = 0

#  Boucle jusqu'à ce que le nombre soit entre 1 et 3
# while nombre < 1 or nombre > 3:
#     nombre = int(input("Saisir un nombre entre 1 et 3 : "))

# print(f"Vous avez saisi {nombre}, qui est correct.")

# Exercice 6.3

# nombre = 0

# while nombre < 10 or nombre > 20:
#     nombre = int(input("Saisir un nombre entre 10 et 20 : "))
#     if nombre > 20:
#         print("Plus petit !")
#     elif nombre < 10:
#         print("Plus grand !")

# print(f"Vous avez saisi {nombre}, qui est correct.")

# Exercice 6.4

#  Fonction pour déterminer si une année est bissextile
# def est_bissextile(annee):
#     return (annee % 4 == 0 and annee % 100 != 0) or (annee % 400 == 0)

#  Boucle de saisie jusqu'à 'q'
# while True:
#     saisie = input("Saisir une année (ou 'q' pour quitter) : ")
#     if saisie.lower() == 'q':
#         break
#     annee = int(saisie)
#     if est_bissextile(annee):
#         print(f"{annee} est une année bissextile.")
#     else:
#         print(f"{annee} n'est pas une année bissextile.")
        
# Exercice 6.5

# nombre = int(input("Saisir un nombre : "))

# somme = sum(range(1, nombre + 1))

# print(f"La somme des entiers jusqu'à {nombre} est {somme}.")

# Exercice 6.6

# somme_totale = 0

# # Lecture des prix jusqu'à ce que l'utilisateur saisisse 0
# while True:
#     prix = int(input("Saisir un prix (ou 0 pour terminer) : "))
#     if prix == 0:
#         break
#     somme_totale += prix

# print(f"Somme totale : {somme_totale} €")

# # Lecture de la somme payée
# somme_payee = int(input("Saisir la somme payée : "))
# monnaie_a_rendre = somme_payee - somme_totale

# # Calcul du rendu en billets et pièces
# if monnaie_a_rendre > 0:
#     print(f"Monnaie à rendre : {monnaie_a_rendre} €")
#     for billet in [10, 5, 1]:
#         nombre_billets = monnaie_a_rendre // billet
#         monnaie_a_rendre %= billet
#         if nombre_billets > 0:
#             print(f"{nombre_billets} x {billet} €")
# else:
#     print("Pas de monnaie à rendre.")

# Exercice 6.7

# plus_grand = 0
# position = 0
# compteur = 1

# while True:
#     nombre = int(input(f"Entrez le nombre numéro {compteur} : "))
#     if nombre == 0:
#         break
#     if nombre > plus_grand:
#         plus_grand = nombre
#         position = compteur
#     compteur += 1

# if plus_grand > 0:
#     print(f"Le plus grand de ces nombres est : {plus_grand} en position {position}")
# else:
#     print("Aucun nombre saisi.")

# Exercice 6.8

somme_totale = 0

while True:
    prix = int(input("Saisir le prix d'un article (ou 0 pour terminer) : "))
    if prix == 0:
        break
    somme_totale += prix

print(f"Somme totale à payer : {somme_totale} €")

somme_payee = int(input("Saisir la somme payée par le client : "))

monnaie_a_rendre = somme_payee - somme_totale

if monnaie_a_rendre < 0:
    print("Le client n'a pas assez payé.")
elif monnaie_a_rendre == 0:
    print("Le client a payé la somme exacte, pas de monnaie à rendre.")
else:
    print(f"Monnaie à rendre : {monnaie_a_rendre} €")
    
    for billet in [10, 5, 1]:
        nombre_billets = monnaie_a_rendre // billet
        monnaie_a_rendre %= billet
        if nombre_billets > 0:
            print(f"{nombre_billets} x {billet} €")