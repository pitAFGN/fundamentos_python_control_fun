"""
aca ya vemos algo mas complejo en donde nuestra estructura nos permite ingresar una contraseña
si la contraseña es correcta nos permitira ingresar o sino nos denegara el acceso
es algo simple pero funcional y entendible
"""

contrasena = input("Introduce la contraseña: ")
if contrasena == "secreta123":
    print("Acceso concedido.")
else:
    print("Contraseña incorrecta. Acceso denegado.")