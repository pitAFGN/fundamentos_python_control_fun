"""
El operador not invierte el valor lógico de una condición. Si la condición es verdadera,
 not la convierte en falsa, y viceversa.
 En este ejemplo, el mensaje se imprime si no está lloviendo.
 El operador not convierte llueve en True si su valor es False.
"""
llueve = False

if not llueve:
    print("Podemos salir al parque.")