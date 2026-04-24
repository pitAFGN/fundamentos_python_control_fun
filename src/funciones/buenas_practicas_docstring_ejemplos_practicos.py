"""
El programa define una función que formatea un nombre completo colocando primero el apellido y luego el nombre.
Utiliza una cadena formateada para organizar los datos de entrada y devolverlos en el formato “Apellido, Nombre”.
Además, incluye un docstring con descripción, parámetros y ejemplo de uso
"""
def formatear_nombre(nombre, apellido):
    """
    Formatea un nombre completo en formato "Apellido, Nombre".

    Args:
        nombre: Nombre de la persona
        apellido: Apellido de la persona

    Returns:
        Cadena formateada como "Apellido, Nombre"

    Ejemplo:
        >>> formatear_nombre("Juan", "Pérez")
        'Pérez, Juan'
    """
    return f"{apellido}, {nombre}"