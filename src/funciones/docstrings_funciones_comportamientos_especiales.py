"""
El programa define una función que realiza una división entre dos números de forma segura.
Primero valida si el divisor es cero para evitar errores y, en ese caso, retorna None.
Si no lo es, realiza la división normalmente.
Además, incluye un docstring detallado con descripción, parámetros, retorno y ejemplos de uso,
lo que mejora la documentación y comprensión de la función.

"""
def dividir_seguro(a, b):
    """
    Realiza una división segura entre dos números.

    Args:
        a: El numerador
        b: El denominador

    Returns:
        El resultado de la división a/b, o None si b es cero

    Ejemplo:
        >>> dividir_seguro(10, 2)
        5.0
        >>> dividir_seguro(10, 0)
        None
    """
    if b == 0:
        return None
    return a / b