"""
aca nos queda mas claro, como funcionan los condicionales, aca podemos ver que se usa algo nuevo
como es el "elif" este nos dejara poner varios parametros junto a un else que solo se mostrar si todo lo anterior
resulta ser falso o incorrecto, asi como vemos en el ejemplo
"""
numero = 0

if numero > 0:
    print("El número es positivo.")
elif numero < 0:
    print("El número es negativo.")
else:
    print("El número es cero.")