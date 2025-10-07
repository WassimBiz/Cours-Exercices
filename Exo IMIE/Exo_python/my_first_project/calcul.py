# creer une fonction max() qui va renvoyer le resultat le plus haut parmis 2 valeurs

def max(a, b):
    if a > b:
        return a
    else:
        return b

first_value = int(input("Entrer la valeur de A "))
second_value = int(input("Entrer la valeur de B "))
print("le resultat le plus haut est", max(first_value, second_value))









# def addition(n):
#     return 5 + n

# print("le résultat du calcul est", addition(5))
# print("le résultat du calcul est", addition(4))
# print("le résultat du calcul est", addition(9))