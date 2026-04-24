"""
El programa utiliza ciclos for anidados para buscar una condición específica
Cuando encuentra un producto mayor a 10, muestra el resultado
marca una variable de control y usa break para salir primero del bucle interno y luego del externo
"""
encontrado = False

for i in range(5):
    for j in range(5):
        if i * j > 10:
            print(f"Valor encontrado: {i} * {j} = {i*j}")
            encontrado = True
            break  # Sale del bucle interno

    if encontrado:
        break  # Sale del bucle externo