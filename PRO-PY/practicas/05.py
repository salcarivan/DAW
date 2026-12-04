"""
Define una función pura lllamada particiones_crecientes con la siguiente signatura
    particiones_crecientes(xs: list[int])-> list[lis[int]]
que recibea una lista de enteros u a divida en una lista de sublistas, donde sea una secuenia extricamente
creciente maxima
Restriccciones :
 -Un unico recorrido de la lista
 -Sin funciones de orden  superior
 -No meodifiar la lista original
 [1,2,3,1,2,0,5]->[[1,2,3][1,2][0,5]]"""

def particiones_crecientes(xs: list[int]) -> list[list[int]]:
    if xs == []:
        return []
    resultado = []
    actual = [xs[0]]               
    i = 1
    while i < len(xs):
        if xs[i] > xs[i - 1]:      
            actual.append(xs[i])
        else:                      
            resultado.append(actual)
            actual = [xs[i]]
        i += 1

    resultado.append(actual)       
    return resultado
 
print(particiones_crecientes([1,2,3,1,2,0,5]))
print(particiones_crecientes([4,5,3,1,2,1,5,7,8,1,3,2,5,3,4]))
print(particiones_crecientes([]))