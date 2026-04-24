"""
El programa define una función que determina si una persona es mayor de edad comparando su edad con 18.
Devuelve un valor booleano (True o False) según se cumpla la condición.
Incluye un docstring corto que describe su propósito,
facilitando la comprensión del código.
"""
def es_mayor_de_edad(edad):
    """Determina si una persona es mayor de edad (18 años o más)."""
    return edad >= 18

#un docstring más completo

def es_mayor_de_edad(edad):
    """
    Determina si una persona es mayor de edad.

    Args:
        edad: Edad de la persona en años

    Returns:
        True si la edad es 18 o mayor, False en caso contrario
    """
    return edad >= 18