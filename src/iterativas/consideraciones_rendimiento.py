"""
El programa intenta mostrar los números del 1 al 5 usando un ciclo while
pero presenta un error: no se incrementa la variable contador.
Esto provoca que la condición nunca cambie y el ciclo se vuelva infinito
"""
contador = 1
while contador <= 5:
    print(contador)
    # Olvidamos incrementar contador

#version corregida
contador = 1
while contador <= 5:
    print(contador)
    contador += 1  # Importante: actualizar la variable de control
