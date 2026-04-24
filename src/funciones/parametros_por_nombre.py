"""
El programa muestra el uso de funciones con diferentes formas de pasar argumentos.
En dividir, se pueden usar argumentos posicionales o por nombre, obteniendo el mismo resultado. 
Luego, la función crear_usuario recibe varios parámetros (incluyendo uno opcional)
y devuelve un diccionario con la información organizada
"""
def dividir(dividendo, divisor):
    return dividendo / divisor

# Usando argumentos posicionales
resultado1 = dividir(10, 2)  # resultado1 = 5.0

# Usando argumentos por nombre
resultado2 = dividir(divisor=2, dividendo=10)  # resultado2 = 5.0

def crear_usuario(nombre, apellido, edad, email, activo=True):
    return {
        "nombre_completo": f"{nombre} {apellido}",
        "edad": edad,
        "email": email,
        "activo": activo
    }

# Más fácil de leer con argumentos por nombre
usuario = crear_usuario(
    nombre="Juan",
    apellido="Pérez",
    edad=28,
    email="juan@ejemplo.com",
    activo=False
)