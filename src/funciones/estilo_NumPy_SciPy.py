"""
El programa define una función que filtra los números pares de una lista usando una comprensión de listas.
Recorre cada elemento y solo conserva aquellos que cumplen la condición de ser divisibles entre 2.
Además, incluye un docstring en formato estructurado que describe claramente los parámetros y el valor de retorno,
"""
def filtrar_pares(lista):
    """
    Filtra los números pares de una lista.

    Parameters
    ----------
    lista : list
        Lista de números enteros

    Returns
    -------
    list
        Nueva lista que contiene solo los números pares
    """
    return [num for num in lista if num % 2 == 0]
