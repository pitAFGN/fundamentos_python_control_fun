"""
l programa define una función que convierte una temperatura de Fahrenheit a Celsius usando una fórmula matemática.Incluye un docstring en formato estructurado que describe el parámetro de entrada,
el tipo de dato y el valor de retorno
"""
def convertir_a_celsius(fahrenheit):
    """
    Convierte una temperatura de Fahrenheit a Celsius.

    :param fahrenheit: Temperatura en grados Fahrenheit
    :type fahrenheit: float
    :return: Temperatura en grados Celsius
    :rtype: float
    """
    return (fahrenheit - 32) * 5/9