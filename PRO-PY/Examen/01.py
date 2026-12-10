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
"""
Ecribir una función llamada mezclar _ordenadas con la siguiente signatura:
mezclar_ordenadas(lst1:list[int],lst2: list[int])->list[int]
que sea pura y recursiva, que reciba dos listar ordenanadas de numero entero de forma ascendente y que devuelva una única lista ordenada que contenga todos los elementos de abas listas (incluyendo duplicados si los hubiera).
"""
def mezclar_ordenadas(lst1: list[int], lst2: list[int]) -> list[int]:
    # Caso base: si una lista está vacía, la mezcla es la otra
    if lst1 == []:
        return lst2 [:]
    if lst2 == []:
        return lst1 [:]
    # Caso recursivo: comparamos las cabeceras
    if lst1[0] <= lst2[0]:
        return [lst1[0]] + mezclar_ordenadas(lst1[1:], lst2)
    else:
        return [lst2[0]] + mezclar_ordenadas(lst1, lst2[1:])
