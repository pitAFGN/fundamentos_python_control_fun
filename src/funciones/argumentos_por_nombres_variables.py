"""
El programa define una función que utiliza **datos para recibir una cantidad variable de argumentos con nombre.
Luego, recorre el diccionario generado con items() para mostrar cada clave y valor
"""
def mostrar_informacion(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

# Podemos pasar cualquier cantidad de argumentos por nombre
mostrar_informacion(nombre="Python", creador="Guido van Rossum", año=1991)
# Imprime:
# nombre: Python
# creador: Guido van Rossum
# año: 1991