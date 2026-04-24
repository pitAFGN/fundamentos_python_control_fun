"""
El operador "and" devuelve True si ambas condiciones son verdaderas
En este caso, la condición es verdadera solo si edad es mayor o igual a 18 y ingresos es mayor o igual a 20000.
Si alguna de las condiciones es falsa, el bloque de código no se ejecuta.
"""
edad = 25
ingresos = 30000

if edad >= 18 and ingresos >= 20000:
    print("Eres elegible para el crédito.")