"""
El programa utiliza un ciclo for para recorrer los números del 1 al 10
En cada iteración, verifica si el número es par y, en ese caso
usa continue para saltar a la siguiente vuelta sin ejecutar el print
"""
for numero in range(1, 11):
    if numero % 2 == 0:  # Si el número es par
        continue  # Saltamos a la siguiente iteración

    print(f"Número impar: {numero}")