"""
l programa define una función que calcula el precio final aplicando un descuento.
Recibe el precio original y el porcentaje de descuento, y devuelve el valor ya reducido.
Además, incluye un docstring que documenta qué hace la función
"""
def calcular_descuento(precio, porcentaje):
    """
    Calcula el precio con descuento.

    Args:
        precio: El precio original
        porcentaje: El porcentaje de descuento (0-100)

    Returns:
        float: El precio después de aplicar el descuento
    """
    return precio - (precio * porcentaje / 100)