"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_05():
    """
    Retorne una lista de tuplas con el valor maximo y minimo de la columna 2
    por cada letra de la columa 1.

    Rta/
    [('A', 9, 2), ('B', 9, 1), ('C', 9, 0), ('D', 8, 3), ('E', 9, 1)]

    """
    with open("files/input/data.csv", "r") as file:
        letras = [linea.split("\t")[0:2] for linea in file]
        letras.sort()
        max_min_registros = []
        max, min = letras[0][1], letras[0][1]
        letra_anterior = letras[0][0]
        for letra, numero in letras:
            if letra != letra_anterior:
                max_min_registros.append((letra_anterior, int(max), int(min)))
                max, min = numero, numero
                letra_anterior = letra
            if numero > max:
                max = numero
            if numero < min:
                min = numero
        max_min_registros.append((letra_anterior, int(max), int(min)))
        max_min_registros.sort()

        return max_min_registros
    

print(pregunta_05())