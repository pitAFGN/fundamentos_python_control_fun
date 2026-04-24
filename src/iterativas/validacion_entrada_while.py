"""
el programa define una función para validar que el usuario ingrese un número dentro de un rango específico
Utiliza un ciclo while True para repetir la solicitud hasta que el valor sea correcto
manejando errores con try/except si la entrada no es numérica
"""
def obtener_numero_en_rango(mensaje, minimo, maximo):
    while True:
        try:
            valor = int(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            print(f"Error: El número debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: Debes introducir un número entero.")

edad = obtener_numero_en_rango("Introduce tu edad (0-120): ", 0, 120)
print(f"Edad registrada: {edad} años")