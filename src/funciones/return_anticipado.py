"""
El programa define una función que realiza una división,
pero primero valida que el divisor no sea cero para evitar errores.
Si b es 0, muestra un mensaje de error y termina la función con return None.
Si es válido, realiza la operación y devuelve el resultado
"""
def dividir_seguro(a, b):
    # Verificación de seguridad
    if b == 0:
        print("Error: División por cero")
        return None  # Salida anticipada

    # Este código solo se ejecuta si b no es cero
    resultado = a / b
    return resultado

print(dividir_seguro(10, 2))   # Imprime: 5.0
print(dividir_seguro(10, 0))   # Imprime: Error: División por cero y luego None