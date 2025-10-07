# def add(a):
#     a += 1
#     print(a)
    
#     if a < 10:
#         add(a)
    
# add(2)

# tp : une fonction pour calculer le nombre de voyelles dans un mot
# definir une fonction get_vowels_numbers(mot)
# créer un compteur de voyelles
# pour chaque lettre du mot vous verifiez s'il s'agit d'une voyelle
# si c'est le cas, on ajoute un au compteur
# à la fin de la fonction, vous allez renvoyer le compteur


def get_vowels_numbers(word):
    # créer un compteur de voyelles
    nb_vowels = 0

    # pour chaque lettre du mot vous verifiez s'il s'agit d'un voyelle
    for letter in word:
        if letter in ['a', 'e', 'i', 'o', 'u', 'y']:
            # on ajoute un au compteur
            nb_vowels += 1

    # à la fin de la fonction, vous allez renvoyer le compteur
    return nb_vowels


word = input("Entrer un mot : ")
vowels_count = get_vowels_numbers(word)
print(f"Le mot {word} contient {vowels_count} voyelles")
        