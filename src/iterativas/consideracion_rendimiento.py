"""
El ejemplo compara dos formas de buscar un elemento en una lista
En la versión ineficiente, el ciclo recorre toda la lista incluso después de encontrar el objetivo.
En cambio la versión eficiente utiliza break para detener el ciclo inmediatamente al encontrarlo,
"""
# Versión ineficiente
encontrado = False
for elemento in lista_grande:
    if elemento == objetivo:
        encontrado = True
# Seguimos recorriendo toda la lista aunque ya encontramos el objetivo

# Versión eficiente
encontrado = False
for elemento in lista_grande:
    if elemento == objetivo:
        encontrado = True
        break  # Terminamos inmediatamente
