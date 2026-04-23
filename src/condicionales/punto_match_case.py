"""
aca podemos tener un ejemplo mas claro en donde se puede dar a entender que este tipo de control de condicionales
se usa cuando son datos mas complejos los que se necesitan controlar
"""
fruta = input("Introduzca una fruta: ")

match fruta:
    case "manzana":
        print("La fruta es una manzana.")
    case "naranja":
        print("La fruta es una naranja.")
    case "plátano":
        print("La fruta es un plátano.")
    case _:
        print("Fruta desconocida.")