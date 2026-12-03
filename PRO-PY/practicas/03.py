"""
Diseñar una función pura llamada intrepretar_codigos con la siguiente signatura:
    interpretar_codigos(codigos: list[str])-> list[int]
que reciba una lista de cadenas de la forma acción:valor, donde acción representa una acción a realicar y valor un número entero
sobre el que realizar dicha acción.
Las acciones posibles son:
    Suma: sumar 1
    RESTA: resta 1
    Doble : murtiplica por dos
La función debe devolver una lista con los resultados de las operaciones realizadas.
interpretar_codigos(["SUMA:10", "RESTA:4", "DOBLE:7"])-> [11,3,14]
"""

def interpretar_codigos (codigos: list[str])-> list[int]:
    res=[]
    i=0
    while i < len(codigos):
        accion,valor=codigos[i].split(":")
        valor = int(valor)
        match accion:
            case 'SUMA':
                valor +=1
            case 'RESTA':
                valor -=1
            case 'DOBLE':
                valor *= 2
            case _:
                raise SyntaxError('Operación invalida')
        res.append(valor)
        i +=1
    return res


