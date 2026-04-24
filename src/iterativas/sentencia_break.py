"""
El programa utiliza un ciclo for para recorrer los números del 1 al 10
Durante la iteración, cuando el valor es 5
se ejecuta la instrucción break, que detiene el ciclo inmediatamente
"""
for numero in range(1, 11):
    if numero == 5:
        print("¡Encontrado el 5! Saliendo del bucle...")
        break
    print(f"Número actual: {numero}")

print("Bucle terminado")