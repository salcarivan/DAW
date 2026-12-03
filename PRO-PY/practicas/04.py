"""
Escribir una funcuón pura llamada enteros_cubiertos con la siguiente signatura:
    enteros:cubiertos (lista: list[tuple[int, int]]) -> int
que recibe una lista de tuplas que representan intervalos representan intervales numéricos de la forma (límite_inferior, límite_superior) y que devuelva la cantidad total de enteros
distitos cubiertos por esos intervalos, teniendo en cuenta que:
    - Los intervalos se pueden solpapar totalmente o parcialmente, o incluso reptirse
    - Tanto límite_inerior como limite_superior son enteros que cumplen limite_inferior <= limite_superior.
entros_cubiertos ([(80,81), (1,2), (9,11)])-> 7 # Los enteros cubiertos por los tres intervalos son: 1,2, 9, 10, 11, 81
entros_cubiertos ([(3,6), (4,6), (5,6)])-> 4 # Los enteros cubiertos por los tres intervalos son: 3,4,5,6
entros_cubiertos ([(1,2), (1,2), (1,2)])-> 2 # Los enteros cubiertos por los tres intervalos son: 1, 2
"""
def enteros_cubiertos (lista: list[tuple[int, int]]) -> int:

    i=0
    while i < len(lista):
        range ([i], [i-1])

enteros_cubiertos ([(1,6)])