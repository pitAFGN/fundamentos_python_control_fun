"""
aca ya vemos como se pueden combinar este tipo de ifs complejos en donde se incluyen 
operadores logicos y esto nos deja expresar de forma mas compleja las condiciones
"""
edad = 45

if edad < 18:
    print("Eres menor de edad.")
elif 18 <= edad < 65:
    print("Eres adulto.")
else:
    print("Eres mayor de 65 años.")