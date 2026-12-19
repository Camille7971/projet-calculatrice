from fonctions import addition, soustraction, multiplication, division
print("=== Calculatrice ===")
a = float(input("Premier nombre : "))
b = float(input("Deuxième nombre : "))
op = input("Opération (+, -, *, /) : ")

if op == "+":
    print("Résultat :", addition(a, b))
elif op == "-":
    print("Résultat :", soustraction(a, b))
elif op == "*":
    print("Résultat :", multiplication(a, b))
elif op == "/":
    print("Résultat :", division(a, b))
else:
    print("Opération inconnue")
