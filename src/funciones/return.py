"""
El programa define una función que calcula el cuadrado de un número multiplicándolo por sí mismo.
La función retorna el resultado y finaliza su ejecución con return.
Luego se llama a la función con un valor específico y se imprime el resultado
"""
def calcular_cuadrado(numero):
    resultado = numero * numero
    return resultado  # Devuelve el valor y termina la función

area = calcular_cuadrado(4)
print(area)  # Imprime: 16