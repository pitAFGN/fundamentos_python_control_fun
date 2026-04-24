"""
El programa utiliza un ciclo while para validar la entrada del usuario
repitiendo la solicitud hasta que se ingrese un valor numérico (isdigit)
Este caso justifica el uso de while, ya que no se sabe cuántas veces será necesario repetir la acción
a diferencia de un for que se usa cuando el número de repeticiones es definido.
"""
entrada = ""
while not entrada.isdigit():
    entrada = input("Introduce un número: ")

print(f"Has introducido el número: {entrada}")