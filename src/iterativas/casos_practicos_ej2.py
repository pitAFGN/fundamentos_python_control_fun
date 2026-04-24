"""
Este programa define una función que verifica si un número es primo
evaluando si tiene divisores distintos de 1 y de sí mismo. Luego
utiliza un ciclo for para recorrer los números del 2 al 19 y, mediante la función, identifica cuáles son primos.
Los números que cumplen esta condición se almacenan en una lista y finalmente se muestran en pantalla.
"""
def es_primo(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

primos = []
for num in range(2, 20):
    if es_primo(num):
        primos.append(num)

print(f"Números primos entre 2 y 19: {primos}")  # [2, 3, 5, 7, 11, 13, 17, 19]