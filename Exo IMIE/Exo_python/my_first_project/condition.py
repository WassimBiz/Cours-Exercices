# code
# wallet = 1900
# computer_price = 1236

# # Le prix de l'ordinateur est inférieur à 1500 €
# if computer_price < 1500:
#     print("Le prix de l'ordinateur est bien inférieur à 1500€")
# else: 
#     print("Non le prix est supérieur à 1500€")
#     # Si je peux l'acheter, je peux acheter un nouveau PC
#     if wallet >= computer_price:
#         print("Je peux l'acheter")
        
#     # Le prix de l'ordinateur est supérieur à 1500 €
#     else:
#         print("Je ne peux pas l'acheter")

# text = ("Lachat est possible", "L'achat est impossible") [computer_price <= 1000]
# print(text)

# Exemple : système de vérification de mot de passe
# password = input(" Entrer votre mot de passe")
# password_length = len(password)
# if len(password) <= 8:
#     print("Le mot de passe est trop court !")
# elif 8 < password_length < 12:
#     print("Le mot de passe est moyen ")
# else: 
#     print("Le mot de passe est fort ! ")

# PLace de cinéma
# Récolter l'age de la personne 
# si la personne est mineur -> 7€
# si la personne est majeur -> 12€
#souhaitez-vous du pop corn ?
# si oui -> +5€
# afficher ce prix total à payer
# Place de cinema
 
# recolter l'age de la personne "Quel est votre age ?"
age = int(input("Quel est votre age ?"))
 
# si la personne est mineur -> 7€
if age < 18:
  prix_total = 7
# si la personne est majeur -> 12€
else:
  prix_total = 12
 
# ou alors en ternaire
# prix_total = (7, 12)[age < 18]
 
# souhaitez-vous du pop corn ?
pop_corn_request = input("Souhaitez-vous du pop corn ? (Oui, Non)")
 
# si oui
if pop_corn_request == "Oui":
  prix_total += 5
 
print("Vous devez payer", prix_total, "€")