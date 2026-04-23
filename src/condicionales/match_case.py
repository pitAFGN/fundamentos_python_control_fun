"""
En este caso podemos ver como remplazamos el if por algo un poco mas complejo,
ya que esta es una forma mas compleja de controlar el flujo pero a la ves mas simplifica
la evaluacion de mutiples condiciones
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