"""
El programa define una función que calcula el área de un triángulo utilizando la fórmula base por altura dividido entre 2.
Incluye un docstring detallado que describe los parámetros, el valor de retorno y ejemplos de uso,
lo que facilita la comprensión y reutilización de la función.
"""
def area_triangulo(base, altura):
    """
    Calcula el área de un triángulo.

    Args:
        base: Longitud de la base del triángulo
        altura: Altura del triángulo

    Returns:
        El área del triángulo

    Ejemplos:
        >>> area_triangulo(4, 3)
        6.0
        >>> area_triangulo(5, 8)
        20.0
    """
    return (base * altura) / 2