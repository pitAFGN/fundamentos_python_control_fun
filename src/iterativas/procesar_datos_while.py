"""
El programa define una función para calcular el factorial de un número utilizando un ciclo while
En cada iteración, el valor se va multiplicando y el número disminuye hasta llegar a cero
Este uso de while es adecuado porque el proceso depende de una condición (n > 0)
y se repite hasta que deja de cumplirse.
"""
def calcular_factorial(n):
    resultado = 1
    while n > 0:
        resultado *= n
        n -= 1
    return resultado

numero = 5
print(f"El factorial de {numero} es {calcular_factorial(numero)}")  # 120