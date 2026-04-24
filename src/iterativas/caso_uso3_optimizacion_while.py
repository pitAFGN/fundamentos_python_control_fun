"""
El programa define una función que determina si un número es primo
Primero descarta valores menores a 2, y luego utiliza un ciclo for para comprobar si tiene divisores hasta su raíz cuadrada
Si encuentra alguno, retorna False de inmediato; de lo contrario, devuelve True.
"""
def es_primo(n):
    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False  # No es primo, salimos inmediatamente

    return True  # Si llegamos aquí, es primo