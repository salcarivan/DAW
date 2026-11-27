""" 
Define una fucnció llamada intercalar con la siguiente signatura:
    itercalar (a: list, b: list)-> list
que reciba doa listas y devuelva una lista nueva con los elenemntos intercalados. 
si una lista es más larga que la otra los elementos sobrantes deben añadirse añl final.
"""

lista_a = []
lista_b = []

def intercalar (lista_a:list, lista_b:list)-> list:
    resultado = []

    # Recorremos hasta la longitud de la lista más corta
    minimo = len(lista_a)
    if len(lista_b)< minimo:
        minimo = len(lista_b)

    #intercalar elementos hasta donde ambas listas tengan elementos
    for i in range (minimo):
        resultado.append(lista_a[i])
        resultado.append(lista_b[i])

    # Añadimos los elementos sobrantes de lista_a (si los hay)
    for i in range (minimo, len(lista_a)):
        resultado.append(lista_a[i])

    # Añadimos los elementos sobrantes de lista_b (si los hay)
    for i in range(minimo, len(lista_b)):
        resultado.append(lista_b[i])

    return resultado

print(intercalar([1,3],['a','b','c']))

"""
Define una fucnición llmada analizar secuencias con la isguiente signatura
analizar secuencias (lista: list[list[int]]) -> list [tuple[int, int,int]]
que reciba una lista de numeros entero y , para cada sublista, devuelva una tupla (lonitud, suma, maximo)
"""
lista_enteros = []
def analizar_secuencias (lista_enteros ista: list[list[int]]) -> list [tuple[int, int,int]):
    pass