"""
El programa define una función que formatea un nombre y apellido.
Convierte el apellido a mayúsculas y la primera letra del nombre a mayúscula,
devolviendo ambos en un formato ordenado.
Luego se llama a la función con datos de ejemplo y se imprime el resultado
"""
def formato_nombre(nombre, apellido):
    return f"{apellido.upper()}, {nombre.capitalize()}"

print(formato_nombre("ana", "garcía"))  # Imprime: GARCÍA, Ana