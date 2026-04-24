"""
El programa muestra dos formas de realizar la suma de los números del 1 al 10: usando while y for
En ambos casos se acumulan los valores en una variable suma
pero con while se controla manualmente el contador
mientras que con for el recorrido se hace automáticamente con range
Esto evidencia que ambos ciclos pueden lograr el mismo resultado
aunque for es más sencillo cuando se conoce el número de repeticiones.
"""
# Usando while
suma = 0
i = 1
while i <= 10:
    suma += i
    i += 1
print(f"Suma (while): {suma}")

# Equivalente con for
suma = 0
for i in range(1, 11):
    suma += i
print(f"Suma (for): {suma}")