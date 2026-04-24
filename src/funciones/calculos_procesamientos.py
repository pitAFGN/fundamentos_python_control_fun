"""
El programa define una función que calcula el precio final de un producto incluyendo el IVA.
Utiliza un parámetro con valor por defecto para la tasa de impuesto,
lo que permite llamar la función sin especificarlo.
Luego se aplica la fórmula de cálculo y se muestra el resultado
"""
def calcular_precio_con_iva(precio_base, tasa_iva=0.21):
    return precio_base * (1 + tasa_iva)

precio_final = calcular_precio_con_iva(100)
print(f"Precio con IVA: {precio_final} €")  # Imprime: Precio con IVA: 121.0 €