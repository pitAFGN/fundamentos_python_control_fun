"""
Este programa utiliza un ciclo for para recorrer los números del 1 hasta n (en este caso, 10). Durante cada iteración, va acumulando esos valores en la variable suma. Al finalizar el ciclo
se obtiene la suma total de los primeros números naturales y se muestra en pantalla.
"""
n = 10
suma = 0
for i in range(1, n+1):
    suma += i
print(f"La suma de los primeros {n} números es: {suma}")

