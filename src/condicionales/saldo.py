"""
aca tenemos mas claro lo que se puede llegar a hacer, vemos como el if mientras se use el else, puede contener
multiples instrucciones, si el saldo es insuficiente nos tirara un mensaje junto nuestro saldo
y si hay lo suficiente, nos dejara entrar y nos dara nuestro nuevo saldo

"""

saldo = 300
retiro = 500
if saldo >= retiro:
    saldo -= retiro
    print("Retiro exitoso.")
    print(f"Nuevo saldo: {saldo}")
else:
    print("Fondos insuficientes.")
    print(f"Saldo actual: {saldo}")