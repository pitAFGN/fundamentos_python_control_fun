"""
aca nos deja mas claro como funciona el "elif" esto se entiende como que si alguna de estas condiciones
no se cumple se mostrar el else, en este caso al tener una nota de 87 nos imprimira que es notable pero si llega a cambiar
tendra que cumplir con alguna de las otras 3 condiciones o sino suspendes osea ninguna se cumple
"""

nota = 87

if nota >= 90:
    print("Calificación: Sobresaliente")
elif nota >= 80:
    print("Calificación: Notable")
elif nota >= 70:
    print("Calificación: Aprobado")
else:
    print("Calificación: Suspenso")