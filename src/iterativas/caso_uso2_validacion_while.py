"""
El programa utiliza un ciclo while True para repetir la entrada de datos de forma indefinida.
En cada iteración se solicita un texto y se verifica si el usuario escribe “salir”;
en ese caso, el ciclo se detiene con break
"""
while True:
    entrada = input("Escribe algo (o 'salir' para terminar): ")

    if entrada.lower() == 'salir':
        print("Programa terminado.")
        break

    print(f"Has escrito: {entrada}")