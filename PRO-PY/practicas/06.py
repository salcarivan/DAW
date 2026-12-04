"""
Escribir una función ahorcado(intento) que juegue un turno del juego del ahorcado. Para ello, la función
recibe una adena (el intento) con la palabra que el usuario cree que es la que averiguar (la solución).
La solución se encuentra en una constante externa a la fucnicón llamada solución. La funcion debe
leer esta constante 
"""
SOLUCION = 'INFORMATICA'

def ahorcado (intento):
    'Juego del ahoracdo'
    if intento == SOLUCION:
        print ('¡Enhorabuena')
        return

    largo_intento= len(intento)
    largo_solucion = len(SOLUCION)
    limite = min(largo_intento, largo_solucion)

    pista = ''
    i = 0
    while i < limite:
        if intento[i] == SOLUCION[i]:
            pista = pista + SOLUCION[i]
        else:
            pista = pista + '_'
        i += 1

    while i < largo_solucion:
        pista = pista + '_'
        i += 1

    print(pista)
    return pista

ahorcado ('MANZANA')
ahorcado ('MATEMATICAS')
