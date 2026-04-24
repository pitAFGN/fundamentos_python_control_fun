"""
El programa simula el manejo de un saldo utilizando un ciclo while que se ejecuta mientras haya dinero disponible. En cada iteración
el usuario ingresa un gasto y se valida si desea salir (break) o si el monto supera el saldo (continue)
Si el gasto es válido, se descuenta del saldo
El ciclo termina cuando el usuario decide salir o el saldo llega a cero
mostrando el resultado final.
"""
saldo = 1000
while saldo > 0:
    print(f"Saldo actual: {saldo}€")
    gasto = float(input("Introduce la cantidad a gastar (0 para salir): "))

    if gasto == 0:
        break  # Salimos del bucle inmediatamente

    if gasto > saldo:
        print("No tienes suficiente saldo.")
        continue  # Volvemos al inicio del bucle

    saldo -= gasto

print(f"Saldo final: {saldo}€")