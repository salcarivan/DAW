"""
Escribir una función calcular_nota_final(peso_examen, *notas_practicas,
penalizacion=0) que reciba:
- peso_examen: un float entre 0.0 y 1.0 (por ejemplo, 0.6 representa el 60 % de la
nota).
- *notas_practicas: una cantidad variable de notas numéricas (entre 0 y 10). La
última nota recibida en *notas_practicas corresponde siempre a la nota del
examen, y las anteriores a las prácticas.
- penalizacion: parámetro opcional por palabra clave (por defecto vale 0) que se
resta directamente a la nota calculada.
Condiciones de evaluación:
- Si no se pasa al menos una práctica y un examen (es decir, menos de 2 notas en
total), debe lanzar un ValueError con el mensaje de error "Faltan notas para
calcular".
- La nota final nunca puede ser menor que 0.0 ni mayor que 10.0, redondeada a 2
decimales.
"""
def calcular_nota_final (peso_examen, *notas_practicas, penalizacion=0)->float:
    # Comprobar que hay al menos una practica y un examen
    if len(notas_practicas)<2:
        raise ValueError('Faltan notas para calcular')

    # La última nota es el examen, las anteriores son practicas
    examen = notas_practicas[-1]
    practicas= notas_practicas[:-1]

    # Calcular la nota con los pesos
    media_practicas = sum(practicas) / len(practicas)
    nota = media_practicas* (1-peso_examen) + examen * peso_examen

    # Penalización, limites y redondeo
    nota = nota - penalizacion
    nota =max(0.0, min(nota, 10.0))
    nota= round(nota, 2)

    return nota

print(calcular_nota_final(0.5,2.0,4.0,9.0))  