"""
Es posible combinar múltiples operadores lógicos para crear expresiones más complejas.
En este caso, se verifica si la persona es mayor de 18 años o si tiene al menos 16 años y cuenta con permiso parental
"""
edad = 17
permiso_parental = True

if (edad >= 18) or (edad >= 16 and permiso_parental):
    print("Puedes obtener la licencia de conducir.")
else:
    print("No cumples los requisitos para la licencia.")