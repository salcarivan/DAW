"""
Escribir una función llamada es palindormo con la siguiente signatura:
    es_palindromo(lista:list)-> bool
que sea ùera y recursiva, que reciba una lista de elmentos y que devuelva True si la lista se
lee igual de izquierda a derecha que de derecha izquierda, o False en caso contrario.
"""
def es_palindromo(lista: list) -> bool:
    """Recibe una lista y devuelve True si se lee igual de izquierda
    a derecha que de derecha a izquierda, y False en caso contrario."""
    if len(lista) <= 1:          # caso base: vacía o un solo elemento
        return True
    if lista[0] != lista[-1]:    # extremos distintos: no es palíndromo
        return False
    return es_palindromo(lista[1:-1])  # recursión sobre la parte interior


"""Escribir una función """
def clasificar_notas (estudiantes):
    susp, aprob, sob =[], [], []
    while i <len(estudiantes):
        nombre, nota =estudiantes[i]
        if nota < 5.0:
            susp.append(nombre)
        elif nota <9.0:
            sob.append(nombre)
        else: 
            aprob.append(nombre)
        i+=1
    return[('Susp', susp), ('Aprob', aprob),('Sob', sob)]

def son_anagramas (palabra1, palabra2):
    palabra1= list(''.join(palabra1.lower().split()))
    palabra2= list(''.join(palabra2.lower().split()))
    return palabra1 == palabra2
