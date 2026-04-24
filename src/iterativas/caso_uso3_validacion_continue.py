"""
El programa recorre una lista de datos que contiene valores numéricos y no numéricos.
En cada iteración, verifica con isdigit si el valor es un número;
si no lo es, lo ignora usando continue
"""
datos = ["25", "error", "42", "texto", "17"]

suma = 0
for valor in datos:
    if not valor.isdigit():
        print(f"Valor no numérico ignorado: '{valor}'")
        continue

    suma += int(valor)

print(f"La suma de los valores válidos es: {suma}")