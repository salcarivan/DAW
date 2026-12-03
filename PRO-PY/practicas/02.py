"""
Escribir en Python una función pur llamada es_consecuitiva(secuencia) que reciba 
una lista de números enteros y que devuelva True si los numeros see encuentran en 
secuencia ascendete sin huecos entre ellos, o False en caos contrario
es_consecutiva(4,5,6,7)-> True
esconsecutiva (4,6,7)-> False
secuencia = lista
"""

def es_consecutiva (valores:list[int])-> bool:

    # comprobar que todos los valores son enteros
    i=0
    while i< len (valores):
        if not isinstance (valores[i], int):
            return False
        i +=1

    # Ordenar sin modicar la lista original
    ordenada= sorted(valores)

    # Comprobar que está ordenada
    i= 0
    while i < len(ordenada) -1:
        if ordenada [i+1] != ordenada[i]+1:
            return False
        i +=1
    return


def esconsecusicutivaop (secuencia):
    return  secuencia == list(range(secuencia[0], secuencia[-1]+1))
