def main():
# création d'un variable 'username' ayant pour valeur 'Wassim'
    # username = "Wassim"
    # print(username)
# création d'un variable 'age' ayant pour valeur '21'
    # age = 21
# print(username, age)
# age = 22
# print(age)
    # age = age + 1
    # print(age)
    # print("Salut je m'appelle " + username + "  et j'ai " + str(age) + " ans")
   
# print("Hello world")
# print("Hey bien salut à tous !")

# def main():
#  print("Hello world")
# print("Hey bien salut à tous !")
    
# exercice 
    # Note1 = int(input("Entrer la première note "))
    # Note2 = int(input("Entrer la deuxième note "))
    # Note3 = int(input("Entrer la troisième note "))
    # Result = (Note1 + Note2 + Note3) / 3
    # print("La moyenne de vos données est de " + str(Result))
# TP
    monPorteMonnaie = 100
    nouveauPc = 50
    print(monPorteMonnaie, nouveauPc)
    monPorteMonnaie = monPorteMonnaie - nouveauPc
    print("Après avoir acheté mon nouveau pc il me reste désormais " + str(monPorteMonnaie) + "€")
    
# Correction du TP
# recolter une valeur porte monnaie
wallet = int(input("Entrer le nombre d'€ que vous possedez "))
print("Vous avez actuellement", wallet, "€")
 
# creer un produit qui aura pour valeur 50
produit = 50
print("Le Produit vaut ", produit, "€")
 
# enleve au "wallet" le prix du produit
wallet = wallet - produit
# ou wallet -= produit
 
# afficher la nouvelle valeur
print("Produit acheté !")
print("Il ne vous reste plus que", wallet, "euros")

if __name__ == '__main__':
    main()
