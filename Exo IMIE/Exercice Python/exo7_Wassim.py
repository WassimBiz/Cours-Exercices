# Exercice 7.2

# nombre = int(input("Saisir un nombre pour afficher sa table de multiplication : "))

# print(f"Table de {nombre} :")
# for i in range(1, 11):  
#     resultat = nombre * i
#     print(f"{nombre} x {i} = {resultat}")
    
# Exercice 7.3

# nombre = int(input("Saisir un nombre de départ : "))

# somme = 0
# sequence = ""

# for i in range (1, nombre + 1):
#     somme += 1
    
#     if i == 1:
#         sequence += str(i) 
# else: 
#     sequence += " + " + str(i) 
    
# print(f"{sequence} = {somme}")

# Je n'ai pas réussi l'exercice on m'a donc aidé et voici le résultat : 

def loop_number():

    number_input = input("Entrez un nombre : ")

    if number_input:
        try:
    
            number = int(number_input)
            result = 0

            
            for i in range(number + 1):
                result += i  
                print(f"{i}: somme actuelle = {result}") 

            print(f"La somme des entiers jusqu'à {number} est {result}.")
        except ValueError:

            print("Le format de votre saisie est incorrect. Veuillez entrer un nombre valide.")
            loop_number()  
    else:
        print("Aucune saisie n'a été trouvée.") 


loop_number()
