"""
El programa define una función que solo imprime un saludo, pero no devuelve ningún valor con return.
Al asignar su ejecución a una variable, esta almacena None,
ya que en Python las funciones sin retorno explícito devuelven ese valor por defecto
"""
def saludar(nombre):
    print(f"Hola, {nombre}")
    # No hay return explícito

resultado = saludar("Laura")
print(f"La función devolvió: {resultado}")  # Imprime: La función devolvió: None