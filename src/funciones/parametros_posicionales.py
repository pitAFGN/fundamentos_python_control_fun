"""
El programa define una función que calcula el precio final sumando un impuesto al precio base.
Recibe dos parámetros (precio_base e impuesto) y retorna el resultado de la operación.
Luego, la función se utiliza pasando valores específicos,
mostrando cómo los argumentos se asignan a los parámetros para realizar el cálculo
"""
def calcular_precio_final(precio_base, impuesto):
    return precio_base + (precio_base * impuesto)

total = calcular_precio_final(100, 0.21)  # 100 va a precio_base, 0.21 va a impuesto
print(f"Precio final: {total}")  # Imprime: Precio final: 121.0