"""
El programa define una función que cuenta cuántas palabras tiene un texto.
Para esto, divide la cadena usando split(
y luego calcula la cantidad de elementos resultantes con len().
Además, incluye un docstring que describe el propósito de la función
"""
def contar_palabras(texto):
    """
    Cuenta el número de palabras en un texto.

    Args:
        texto (str): El texto a analizar

    Returns:
        int: El número de palabras encontradas
    """
    return len(texto.split())