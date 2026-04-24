"""
El programa define una función para calcular el área de un rectángulo multiplicando la base por la altura.
Luego, utiliza la función con valores específicos y muestra el resultado
"""
def calcular_area_rectangulo(base, altura):
    area = base * altura
    return area

# Uso de la función
resultado = calcular_area_rectangulo(5, 3)
print(f"El área del rectángulo es: {resultado}")  # Imprime: El área del rectángulo es: 15