"""
El programa recorre una lista de temperaturas utilizando un ciclo for.
En cada iteración, verifica si la temperatura es menor o igual a cero y,
en ese caso, usa continue para saltarla
"""
temperaturas = [22, -5, 28, 31, -15, 19, 26, -8]

print("Temperaturas positivas:")
for temp in temperaturas:
    if temp <= 0:
        continue

    print(f"{temp}°C")