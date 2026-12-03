"""
Diseñar una función pura recursiva llamda evaluar:arbol con la siguiente siginatura:
evaluar_arbol(exp:list)-> int
que reciba un arbol sintactico representado mediante listas anidadadas, donade cada nodo inteno es una cadena qes una cade que representa una operación a realizar 
(+, - o *) y sus hijos son numeros entero o más subarboles.
La función debe evaluar completamente  el arbol y devolver el resultado numerico
evaluar_arbol(["+", ["*", 2, 3], 5]) -> (2*3)+5
evaluar_arbol(["+", ["-", 4,, ["+",2,3]],5])-> (4-(2*3))+5
"""

def evaluar_arbol (exp:list)->int:
    operacion = exp[0]


