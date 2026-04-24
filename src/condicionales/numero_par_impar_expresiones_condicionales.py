"""
Aquí, se crea una lista paridad que contiene "par" o "impar" según la condición aplicada a cada elemento de numeros.
Es importante notar que la expresión condicional en Python evalúa únicamente la expresión correspondiente al resultado de la condición
"""
numeros = [1, 2, 3, 4, 5]
paridad = ["par" if n % 2 == 0 else "impar" for n in numeros]
print(paridad)  # Salida: ['impar', 'par', 'impar', 'par', 'impar']

"""
En este caso, si divisor es cero, el mensaje "División por cero no permitida" se asigna a resultado, evitando así un error de división entre cero.

Las     expresiones condicionales mejoran la concisión del código, pero es fundamental usarlas con criterio para no sacrificar la claridad
"""
#n Python evalúa únicamente la expresión correspondiente al resultado de la condición

dividendo = 10
divisor = 0
resultado = dividendo / divisor if divisor != 0 else "División por cero no permitida"
print(resultado)