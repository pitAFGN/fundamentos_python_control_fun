"""
El programa define una función que genera una contraseña aleatoria usando letras, números y símbolos.
Permite especificar la longitud, con un valor por defecto de 8 caracteres.
Utiliza módulos como random y string para seleccionar caracteres aleatorios y construir la contraseña,
devolviendo una cadena segura y personalizada.
"""
def generar_contraseña(longitud=8):
    """
    Genera una contraseña aleatoria.

    Args:
        longitud: Número de caracteres de la contraseña (predeterminado: 8)

    Returns:
        Una cadena con la contraseña generada
    """
    import random
    import string
    caracteres = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(caracteres) for _ in range(longitud))