"""
El programa define una función que filtra los números positivos de una lista usando comprensión de listas.
Primero valida que el dato de entrada sea una lista;
si no lo es, devuelve una lista vacía para evitar errores.
Luego recorre los elementos y solo conserva los valores mayores a cero
"""
# Enfoque mejorado: siempre devuelve una lista (vacía en caso de error)
def filtrar_positivos(numeros):
    if not isinstance(numeros, list):
        return []  # Lista vacía en caso de error

    return [num for num in numeros if num > 0]