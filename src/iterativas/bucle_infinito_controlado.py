"""
El programa utiliza un ciclo while True para repetir indefinidamente una acción hasta que el usuario decida salir
En cada iteración se solicita una respuesta y se valida: si es “n”
el ciclo termina con break; si es “s”
continúa el proceso; y si no es válida
se muestra un mensaje de error
"""
while True:
    respuesta = input("¿Quieres continuar? (s/n): ").lower()

    if respuesta == "n":
        print("Programa finalizado.")
        break

    if respuesta == "s":
        print("Continuando...")
    else:
        print("Respuesta no válida. Introduce 's' o 'n'.")