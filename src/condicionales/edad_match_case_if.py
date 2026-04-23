"""
ahora vemos como se pueden combinar ambos condicionales para un mejor control de flujo, esto
lo que se puede usar es para un mejor control el if solo se puede usar junto al match-case
para agregar condiciones adicionales al patron del match case dando mas control y logica a pues
todo
"""
edad = 20

match edad:
    case edad if edad < 18:
        print("Eres menor de edad.")
    case edad if edad >= 18 and edad < 65:
        print("Eres adulto.")
    case edad if edad >= 65:
        print("Eres adulto mayor.")