"""
El programa recorre números del 1 al 9 usando un ciclo for
Cuando el número es par, utiliza pass para no ejecutar ninguna acción
mientras que para los impares realiza una operación (imprimirlos)
"""
# Bucle que no hace nada para los números pares
for numero in range(1, 10):
    if numero % 2 == 0:
        pass  # No hacemos nada con los números pares
    else:
        print(f"Procesando número impar: {numero}")

#Marcador de posición

def procesar_datos():
    # Función aún no implementada
    pass

# El programa puede seguir ejecutándose sin errores
procesar_datos()

#En bucles

modo_debug = False

for i in range(100):
    # En modo normal, no mostramos nada durante el procesamiento
    if not modo_debug:
        pass
    else:
        print(f"Procesando iteración {i}")

    # Código de procesamiento real aquí