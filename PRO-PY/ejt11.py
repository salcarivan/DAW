"""
Escribir una función eliminar_negativos(numeros) que reciba una lista de enteros y
elimine todos los números menores que cero modificando la lista original (sin crear ni
devolver una lista nueva).
"""
def eliminar_negativos (numeros):
    i= 0
    while i < len (numeros):
        if numeros [i] < 0:
            numeros.pop(i)
        else:
            i+=1
lista_enteros = [-3,-2,-1,0,1,2,3]
eliminar_negativos (lista_enteros)
#print (lista_enteros)
"""
Escribir la función ordenar_burbuja(lista) que ordene una lista de números de menor
a mayor mediante el algoritmo de la burbuja
"""
"""
FUNCIÓN ordenar_burbuja (lista)
    Obtener la cantidad de elementos de la lista
    REPETIR desde 0 hasta cantidad de elementos -1
        REPETIR desde 0 hasta cantidad de elementos - pasada -1
            SI el elemento actual es mayor que el siguiente ENTONCES
                Intercambiar ambos elementos
            FIN SI
        FIN REPETIR
    FIN REPETIR
"""
# lista_burbuja: Los números que quiero ordenar
# n: cantidad total de numeros
# i: numero de la pasada actual; controla cuantas pasadas hacemos
# j: Posición que estamos comparando; controla que parejas de números comparamos

def ordenar_burbuja (lista_burbuja):
    n= len(lista_burbuja)
    for i in range (0, n-1):
        for j in range (0, n-i-1):
            if lista_burbuja[j] > lista_burbuja[j+1]:
                lista_burbuja[j],lista_burbuja[j+1] = lista_burbuja[j+1], lista_burbuja[j]
    return lista_burbuja
# print(ordenar_burbuja([5, 2, 8, 1]))
# print(ordenar_burbuja([1, 2, 3, 4]))
# print(ordenar_burbuja([4, 3, 2, 1]))
# print(ordenar_burbuja([7]))
# print(ordenar_burbuja([]))
# print(ordenar_burbuja([3, 3, 1, 2]))
# print(ordenar_burbuja([-2, 5, -8, 0]))

"""
Escribir una función eliminar_duplicados(lista) que reciba una lista de elementos
y la modifique eliminando los elementos repetidos, de forma que sólo aparezcan una
vez, en el mismo orden en el que aparecen en la lista.
Ejemplo:
>>> datos = [1, 2, 4, 3, 2, 4, 5, 6, 2]
>>> eliminar_duplicados(datos)
>>> print(datos)
[1, 2, 4, 3, 5, 6]
"""
def eliminar_duplicados (lista):
    sin_repetidos= []

    for elemento in lista:
        if elemento not in sin_repetidos:
            sin_repetidos.append(elemento)

    lista[:]= sin_repetidos
datos = [1, 2, 4, 3, 2, 4, 5, 6, 2]
eliminar_duplicados(datos);
print(datos)                                                                                                                                               

"""
Considérese la siguiente fórmula (debida a Herón de Alejandría), que expresa el valor
de la superficie S de un triángulo cualquiera en función de sus lados, a, b y c:
Escribir una función que obtenga el valor 𝑆 a partir de 𝑎, 𝑏 y 𝑐, evitando el cálculo
repetido del semiperímetro, 𝑠𝑝 = 𝑎+𝑏+𝑐
2 , y almacenando el resultado finalmente en la
variable S.
"""



"""
Escribir una función disparar(tablero, fila, columna) que reciba una matriz 2D
(lista de listas) que representa un tablero de Hundir la Flota, donde:
"~" es agua.
"B" es un barco.
2
"X" es barco tocado y "O" es un disparo fallido (agua en la que se ha disparado
previamente).
La función debe comprobar las coordenadas, de forma que:
Si están fuera de los límites del tablero, imprime "Coordenada incorrecta".
Si hay "B", lo cambia a "X" e imprime "¡Tocado!".
Si hay "~", lo cambia a "O" e imprime "Agua". Si ya se había disparado ahí ("X" o
"O"), imprime "Ya disparaste aquí".
"""
def disparar (tablero: list[list[str]], fila: int, columna:int)-> None:
    # Simula un dispar en el juego undir la flota
    try:
        celda= tablero[fila][columna]
        match celda:
            case 'B':
                tablero[fila][columna] = 'X'
                print('Tocado')
            case '~':
                tablero[fila][columna] = 'O'
                print('Agua')
            case _:
                print('Ya disparaste aquí')
    except IndexError:
        print('Coordenada incorrecta')

def test_disparar (capsys):
    t= [['~','B','~','~'],
        ['~','B','~','B'],
        ['~', '0','~','X'],
        ['0', '~','~','~']]
    disparar(t, 1, 3)
    captura= capsys.readouterr()
    assert captura.out == 'Tocado\n'
    assert t[1][3] == 'X'