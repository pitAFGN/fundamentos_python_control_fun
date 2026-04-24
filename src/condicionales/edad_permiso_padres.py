"""
Aquí, el programa primero verifica si la edad es de 18 años o más. Si no es así, anida otro if para comprobar si la edad es al menos 16. 
Dentro de este, se evalúa si se cuenta con el permiso de los padres.
Es posible que al anidar muchos condicionales, el código se vuelva difícil de seguir debido a la indentación. 
Python utiliza la indentación para definir los bloques de código
"""
edad = 16
permiso_padres = True

if edad >= 18:
    print('Puedes obtener la licencia de conducir.')
else:
    if edad >= 16:
        if permiso_padres:
            print('Puedes obtener la licencia con permiso de tus padres.')
        else:
            print('Necesitas el permiso de tus padres para obtener la licencia.')
    else:
        print('Eres demasiado joven para conducir.')

#permiso pero con and y not

"""
ara mejorar la claridad, a veces es preferible utilizar operadores lógicos como and y or en lugar de anidar condicionales.
 El ejemplo anterior puede reescribirse de manera más concisa:
"""
edad = 16
permiso_padres = True

if edad >= 18:
    print('Puedes obtener la licencia de conducir.')
elif edad >= 16 and permiso_padres:
    print('Puedes obtener la licencia con permiso de tus padres.')
elif edad >= 16 and not permiso_padres:
    print('Necesitas el permiso de tus padres para obtener la licencia.')
else:
    print('Eres demasiado joven para conducir.')