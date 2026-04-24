"""
os operadores lógicos permiten escribir condiciones más compactas y claras, evitando anidar múltiples declaraciones if
Esto mejora la legibilidad y facilita el mantenimiento del código.
"""
usuario = "admin"
contrasena = "1234"

if usuario == "admin":
    if contrasena == "1234":
        print("Acceso concedido.")

#ejemplo utilizando "and"

"""
El segundo enfoque es más conciso y fácil de entender, combinando las condiciones con un operador lógico
"""
if usuario == "admin" and contrasena == "1234":
    print("Acceso concedido.")