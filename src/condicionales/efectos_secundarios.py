"""
En este caso, si acceso_permitido es verdadero
la variable acceso_registrado no se evaluará debido al cortocircuito del operador or
"""
acceso_registrado = True

acceso_permitido = False

if acceso_permitido or acceso_registrado:
    print("Acceso concedido.")

#O separar la llamada a la variable:

if acceso_permitido or (acceso_registrado and True):
    print("Acceso concedido.")