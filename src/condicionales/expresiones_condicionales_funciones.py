"""
Las expresiones condicionales son especialmente útiles para asignaciones y retornos de funciones donde se necesita decidir entre dos opciones
"""
a = 1

b = 2

print("El máximo es:", a if a > b else b)

#Un ejemplo de anidación sería:

"""
Es posible anidar expresiones condicionales, 
aunque se debe tener cuidado de no comprometer la legibilidad del código
En este caso, si edad es menor que 18, categoria es "Menor"; si no,
se evalúa la siguiente expresión condicional para determinar si es "Joven Adulto" o "Adulto".
"""
edad = 20
categoria = "Menor" if edad < 18 else ("Joven Adulto" if edad < 30 else "Adulto")
print(categoria)