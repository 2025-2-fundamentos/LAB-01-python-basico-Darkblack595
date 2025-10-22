"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""

import re


def pregunta_04():
    """
    La columna 3 contiene una fecha en formato `YYYY-MM-DD`. Retorne la
    cantidad de registros por cada mes, tal como se muestra a continuación.

    Rta/
    [('01', 3),
     ('02', 4),
     ('03', 2),
     ('04', 4),
     ('05', 3),
     ('06', 3),
     ('07', 5),
     ('08', 6),
     ('09', 3),
     ('10', 2),
     ('11', 2),
     ('12', 3)]

    """
    with open("files/input/data.csv") as file:
        fechas = [linea.split("\t")[2] for linea in list(file)]
        registros = {}
        regex = r"-(\d{2})-"
        deteccion = [re.search(regex, fecha).group(1) for fecha in fechas]
        for elemento in deteccion:
            if elemento not in registros:
                registros[elemento] = 1
            else:
                registros[elemento] += 1

        registros = list(registros.items())
        registros.sort()
    
    return registros