"""
Ejercicio 4: Inserción en Listas
Inserción al inicio, final, en posición n y en lista ordenada.
"""


def insertar_al_inicio(lista: list, valor) -> list:
    """Retorna nueva lista con valor insertado al inicio."""
    return [valor] + lista


def insertar_al_final(lista: list, valor) -> list:
    """Retorna nueva lista con valor insertado al final."""
    return lista + [valor]


def insertar_en_posicion(lista: list, valor, posicion: int) -> list:
    """Inserta valor en la posición dada.
    - Si posición es negativa, cuenta desde el final.
    - Si posición excede el largo, inserta al final.
    """
    if posicion < 0:
        posicion = max(0, len(lista) + posicion)
    if posicion >= len(lista):
        return lista + [valor]
    return lista[:posicion] + [valor] + lista[posicion:]


def insertar_ordenado(lista: list, valor) -> list:
    """Inserta valor en lista ordenada (ascendente) manteniendo el orden."""
    resultado = lista.copy()
    i = 0
    while i < len(resultado) and resultado[i] < valor:
        i += 1
    resultado.insert(i, valor)
    return resultado


def insertar_varios(lista: list, valores: list, posicion: int) -> list:
    """Inserta múltiples valores en la posición dada."""
    if posicion < 0:
        posicion = max(0, len(lista) + posicion)
    if posicion >= len(lista):
        return lista + valores
    return lista[:posicion] + valores + lista[posicion:]
