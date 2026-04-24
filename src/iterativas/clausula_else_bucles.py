"""
El programa recorre una lista buscando un número que cumpla cierta condición de número primo.
Si encuentra uno, lo muestra y detiene el ciclo con break.
Si el ciclo termina sin encontrar ningún valor que cumpla la condición,
se ejecuta el bloque else, indicando que no se encontró ningún número primo
"""
# Buscar un número primo en una lista
numeros = [4, 6, 8, 9, 10, 12]

for num in numeros:
    if num % 2 != 0 and num % 3 != 0:
        print(f"¡Encontrado un primo: {num}!")
        break
else:
    print("No se encontró ningún número primo en la lista")