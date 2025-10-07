from random import shuffle
 
# Générateur de phrases
# demander en console une chaine de la forme "mot1/mot2/mot3/mot4"
chained_words = input("Entrer une chaine de la forme mot1/mot2/mot3/mot4")
 
# transformer cette chaine en liste
words = chained_words.split("/")
 
# la melanger
shuffle(words)
 
# recuperer le nombre d'elements
words_len = len(words)
 
# si le nombre d'élements de cette liste est inferieur à 10
if words_len < 10:
  # afficher les deux premiers mots
  print(words[0], words[1])
  
# si le nombre d'éements est superieur ou égal à 10
else:
  # afficher les 3 derniers
  print(words[words_len - 1], words[words_len - 2], words[words_len - 3])


# Générateur de phrases
# Demander en console une chaine de la forme "mot1/mot2/mot3/mot4/mot5"
# Transformer cette chaine en une liste
# La mélanger
# Si le nombre d'éléments de cette liste est inférieur à 10
# -> afficher les deux premiers mots
# Si le nombre d'éléments est supérieur ou égal à 10
# -> afficher les 3 derniers mots


# text = input("Entrer une chaine de la forme (email-pseudo-motdepasse)").split("-")
# print(text)

# print("Salut {}, voici ton email {}, et voici ton mot de passe {}".format(text[1], text[0], text[2]))


# from statistics import mean
# from random import shuffle

# # creer une listes qui va stocker des pseudos pour simuler un jeu en ligne
# # Vaasko, Dareyss, Pathew, ...
# online_players= ["Vaasko", "Dareyss", "Pathew", "XxNavéleBucherondechêne🔥😍😎🦾xX"]

# print(online_players)

# # on ajoute d'autres
# # on imagine qu'un joueur "Kameto" se connecte
# online_players.append("Kameto")
# online_players.extend(["Nupole", "Sine"])
# print(online_players)

# # le joueur "Kameto" se déconnecte
# online_players.remove("Kameto")
# print(online_players)

# # si vous souhaitez supprimer tout les elements de votre liste

# online_players.clear()
# print(online_players)

# exemple : Jouer à la maitresse

# notes = [
#     8, 12, 10, 
#     9, 4, 20,
#     14, 3
# ]
# print(notes)
# shuffle(notes)
# print(notes)

# # module : statistics
# result = mean(notes)
# print("La moyenne de l'élève est de {}".format(result))