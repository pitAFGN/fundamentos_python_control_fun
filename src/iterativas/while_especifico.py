"""
El programa implementa un juego donde el usuario intenta adivinar un número aleatorio.
Utiliza un ciclo while porque no se sabe en qué intento se acertará,
aunque se limita a un máximo de 3 intentos.
En cada repetición se compara el número ingresado con el objetivo y se da una pista (“mayor” o “menor”)
El ciclo termina cuando se acierta o se alcanzan los intentos permitidos,
mostrando el resultado final.
"""
import random

objetivo = random.randint(1, 10)
intentos = 0
adivinado = False

while not adivinado and intentos < 3:
    intentos += 1
    numero = int(input(f"Intento {intentos}/3: Adivina un número del 1 al 10: "))

    if numero == objetivo:
        print(f"¡Correcto! Has adivinado en {intentos} intentos.")
        adivinado = True
    else:
        pista = "mayor" if numero < objetivo else "menor"
        print(f"Incorrecto. El número es {pista} que {numero}.")

if not adivinado:
    print(f"Se acabaron los intentos. El número era {objetivo}.")