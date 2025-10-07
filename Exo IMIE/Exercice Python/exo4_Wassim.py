# Exercice 4.2.1

val = 231
double = val * 2

print(val)
print(double)

# Exercice 4.2.2

nombre = int(input("Saisir un nombre : "))

# Calcul du carré du nombre
carre = nombre ** 2

# Affichage du résultat
print(f"Le carré de {nombre} est {carre}")

# Exercice 4.2.3 

prix_ht = float(input("Saisir le prix HT de l'article : "))
quantite = int(input("Saisir le nombre d'articles : "))
taux_tva = float(input("Saisir le taux de TVA (en pourcentage) : "))

# Calcul du prix TTC
prix_ttc = prix_ht * quantite * (1 + taux_tva / 100)

# Affichage du résultat avec un libellé clair
print(f"Prix total : {prix_ttc:.2f} €")

