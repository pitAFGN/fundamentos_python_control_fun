"""
En Python, el orden de precedencia de los operadores lógicos es:

1. `not`
2. `and`
3. `or`

Esto significa que las expresiones con not se evalúan primero, luego and y finalmente or.
Sin embargo, es una buena práctica usar paréntesis para hacer explícita la evaluación deseada y evitar confusiones.
"""
a = True
b = False
c = not b

resultado = a or b and c
print(resultado)  # Imprime True