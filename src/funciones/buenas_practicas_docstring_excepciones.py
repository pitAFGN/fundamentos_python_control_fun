"""
El programa define una función que obtiene un elemento de una lista según su índice.
Recibe la lista y la posición deseada, y devuelve el valor ubicado en ese lugar.
Además, incluye un docstring que describe su funcionamiento y advierte que puede generar un error (IndexError)
si el índice está fuera del rango válido de la lista.
"""
def obtener_elemento(lista, indice):
    """
    Obtiene un elemento de una lista por su índice.

    Args:
        lista: La lista de elementos
        indice: Posición del elemento a obtener (comienza en 0)

    Returns:
        El elemento en la posición especificada

    Raises:
        IndexError: Si el índice está fuera del rango de la lista
    """
    return lista[indice]