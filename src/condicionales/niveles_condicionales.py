"""
También es posible anidar más de dos niveles de condicionales.
aunque esto puede afectar negativamente a la legibilidad
"""
a = 5
b = 10
c = 15

if a > b:
    if a > c:
        print('a es el mayor.')
    else:
        if c > b:
            print('c es el mayor.')
        else:
            print('b es el mayor.')
else:
    if b > c:
        print('b es el mayor.')
    else:
        print('c es el mayor.')

#Este código determina cuál de las tres variables es la mayor. 
# Sin embargo, su complejidad puede dificultar su comprensión. Una alternativa más clara es:
"""
Utilizar una estructura lineal de condicionales simples puede mejorar la eficiencia y la legibilidad.

Al manipular condicionales anidados, es importante tener en cuenta el alcance y el flujo lógico del programa.
Además, considerar el uso de estructuras como `match-case` o funciones puede simplificar el código en situaciones complejas.
"""
mayor = a

if b > mayor:
    mayor = b

if c > mayor:
    mayor = c

print(f'El número mayor es {mayor}.')