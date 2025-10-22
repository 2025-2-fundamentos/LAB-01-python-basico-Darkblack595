"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_03():
    """
    Retorne la suma de la columna 2 por cada letra de la primera columna como
    una lista de tuplas (letra, suma) ordendas alfabeticamente.

    Rta/
    [('A', 53), ('B', 36), ('C', 27), ('D', 31), ('E', 67)]

    """
    conteo_por_letra = []
    with open("files/input/data.csv", "r") as file:
        entradas = [linea.split("\t")[0:2] for linea in list(file)]
        entradas.sort()
        letra_anterior = entradas[0][0]
        contador = 0
        for tupla in entradas:
            if tupla[0] == letra_anterior:
                contador += int(tupla[1])
            else:
                conteo_por_letra.append((letra_anterior, contador))
                contador = int(tupla[1])
            letra_anterior = tupla[0]
        conteo_por_letra.append((letra_anterior, contador))
                
    return conteo_por_letra