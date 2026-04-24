"""
El programa recorre una lista de números usando un ciclo for
Cuando encuentra un 0 muestra un mensaje y usa continue para evitar realizar la división
previniendo un error
"""
numeros = [1, 2, 0, 4, 0, 6, 7]

for num in numeros:
    if num == 0:
        print("Omitiendo división por cero")
        continue

    resultado = 10 / num
    print(f"10 / {num} = {resultado}")