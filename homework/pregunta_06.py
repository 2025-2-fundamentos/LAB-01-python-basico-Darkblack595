"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_06():
    """
    La columna 5 codifica un diccionario donde cada cadena de tres letras
    corresponde a una clave y el valor despues del caracter `:` corresponde al
    valor asociado a la clave. Por cada clave, obtenga el valor asociado mas
    pequeño y el valor asociado mas grande computados sobre todo el archivo.

    Rta/
    [('aaa', 1, 9),
     ('bbb', 1, 9),
     ('ccc', 1, 10),
     ('ddd', 0, 9),
     ('eee', 1, 7),
     ('fff', 0, 9),
     ('ggg', 3, 10),
     ('hhh', 0, 9),
     ('iii', 0, 9),
     ('jjj', 5, 17)]

    """
    with open("files/input/data.csv") as file:
        procesado = [linea.strip().split("\t")[4].split(",") for linea in file]
        elementos = {}

        for diccionario in procesado:
            for par in diccionario:
                cadena, valor = par.split(":")
                valor = int(valor)
                if cadena not in elementos:
                    elementos[cadena] = [valor, valor]
                else:
                    if elementos[cadena][0] > valor:
                        elementos[cadena][0] = valor
                    if elementos[cadena][1] < valor:
                        elementos[cadena][1] = valor
        
        resultado = [(cadena, valores[0], valores[1]) for cadena, valores in list(elementos.items())]

        resultado.sort()

        return resultado