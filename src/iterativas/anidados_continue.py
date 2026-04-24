"""
El programa utiliza ciclos for anidados para recorrer grupos y elementos
El ciclo externo controla los grupos, mientras que el interno recorre los elementos de cada uno
Cuando el valor es 3, se usa continue para saltarlo, afectando solo al bucle interno.
"""
for i in range(1, 4):
    print(f"Grupo {i}:")

    for j in range(1, 6):
        if j == 3:
            print("  Saltando el elemento 3")
            continue  # Solo afecta al bucle interno

        print(f"  Elemento {j}")

    print("Fin del grupo\n")