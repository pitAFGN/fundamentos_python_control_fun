"""
El programa define dos funciones simples: una para verificar si un número es par usando el operador módulo,
y otra para convertir temperaturas de Celsius a Fahrenheit mediante una fórmula.
Ambas funciones retornan directamente el resultado,
"""
# Función que verifica si un número es par
def es_par(numero):
    return numero % 2 == 0

# Función que convierte temperatura de Celsius a Fahrenheit
def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

"""
El programa muestra que una función puede asignarse a una variable y usarse como si fuera otra función
En este caso, convertir referencia a celsius_a_fahrenheit, permitiendo llamar a la misma lógica de conversión
"""
# Asignar una función a una variable
convertir = celsius_a_fahrenheit
temperatura_f = convertir(25)  # Equivalente a celsius_a_fahrenheit(25)
print(f"25°C equivalen a {temperatura_f}°F")  # Imprime: 25°C equivalen a 77.0°F