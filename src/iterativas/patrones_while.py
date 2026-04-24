"""
El programa define una función que imprime un triángulo usando asteriscos
Utiliza un ciclo while para controlar el número de filas
aumentando en cada iteración y mostrando una cantidad de asteriscos igual al número de la fila
"""
def imprimir_triangulo(altura):
    fila = 1
    while fila <= altura:
        print("*" * fila)
        fila += 1

imprimir_triangulo(5)
