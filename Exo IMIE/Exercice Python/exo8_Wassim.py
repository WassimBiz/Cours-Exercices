# Exercice 8.2

# notes = []

# for i in range(9):
#     note = float(input(f"Saisir la note {i + 1} : "))
#     notes.append(note) 


# somme = sum(notes)  

# print(f"La somme des notes est : {somme}")

# Exercice 8.3

# longueur = int(input("Saisir la longueur des tableaux : "))

# tableau1 = []
# tableau2 = []

# for i in range(longueur):
#     valeur = float(input(f"Saisir la valeur {i + 1} du premier tableau : "))
#     tableau1.append(valeur)

# for i in range(longueur):
#     valeur = float(input(f"Saisir la valeur {i + 1} du deuxième tableau : "))
#     tableau2.append(valeur)


# tableau_somme = [] 

# for i in range(longueur):
#     somme = tableau1[i] + tableau2[i]  
#     tableau_somme.append(somme)

# print("Le tableau des sommes est :", tableau_somme)

# Exercice 8.4

noms = []
notes = []

while True:
    nom = input("Saisir le nom de l'élève (ou 'q' pour quitter) : ")
    if nom.lower() == 'q':
        break  
    
    note = float(input(f"Saisir la note de {nom} : "))
    noms.append(nom)  
    notes.append(note) 

moyenne = sum(notes) / len(notes) if notes else 0 


print(f"La moyenne de la classe est : {moyenne}")

print("Élèves avec une note supérieure à la moyenne :")
for i in range(len(noms)):
    if notes[i] > moyenne:
        print(f"{noms[i]} : {notes[i]}")