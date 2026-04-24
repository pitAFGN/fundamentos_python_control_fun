"""
El programa define una función que utiliza *numeros para recibir una cantidad variable de argumentos.
Luego, recorre esos valores con un ciclo for y los suma en una variable acumuladora
"""
def sumar(*numeros):
    total = 0
    for numero in numeros:
        total += numero
    return total

# Podemos pasar cualquier cantidad de argumentos
print(sumar(1, 2))  # Imprime: 3
print(sumar(1, 2, 3, 4, 5))  # Imprime: 15
print(sumar())  # Imprime: 0