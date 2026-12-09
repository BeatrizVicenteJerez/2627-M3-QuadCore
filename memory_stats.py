"""Hito M3 — Memory. Estadísticas de las partidas.

Completa las cinco funciones. Este módulo tiene el mismo formato que el examen práctico y
que el Control 2 (que usa datos muy parecidos a éstos, pero no idénticos): un CSV, dos
NamedTuple obligatorias y funciones que leen, filtran, agregan y ordenan esos datos.
NO cambies los nombres de las funciones, sus parámetros ni
los campos de las NamedTuple: el motor usa `lee_partidas` y `ranking` para pintar la
clasificación al terminar una partida.

Puedes añadir todas las funciones auxiliares que quieras. Escribe sus pruebas en
memory_stats_test.py y ejecuta ese módulo para probarlas.
"""

import csv
from datetime import datetime
from typing import NamedTuple

Tablero = NamedTuple("Tablero", [
    ("filas", int),
    ("columnas", int),
])

Partida = NamedTuple("Partida", [
    ("id_partida", str),
    ("jugador", str),
    ("fecha", datetime),
    ("tablero", Tablero),
    ("movimientos", int),
    ("parejas", int),
    ("segundos", int),
    ("dificultad", str),
])


def lee_partidas(ruta: str) -> list:
    """Ejercicio 1."""
    partidas = []
    with open(ruta, 'r', encoding='UTF-8') as f:
        lector = csv.reader(f, delimiter=',')
        next(lector)
        for (id_partida, jugador, fecha, filas, columnas,
             movimientos, parejas, segundos, dificultad) in lector:
            id_partida = str(id_partida).strip()
            jugador = str(jugador).strip()
            fecha = datetime.strptime(fecha, '%Y-%m-%d %H:%M')
            filas = int(filas)
            columnas = int(columnas)
            movimientos = int(movimientos)
            parejas = int(parejas)
            segundos = int(segundos)
            dificultad = str(dificultad).strip()
            tablero = crea_tablero(filas, columnas)
            partida = Partida(
                id_partida, jugador, fecha, tablero,
                movimientos, parejas, segundos, dificultad
            )
            partidas.append(partida)
    return partidas


def crea_tablero(filas, columnas):
    """Crea un tablero con las filas y columnas indicadas."""
    tablero = Tablero(filas, columnas)
    return tablero



def ranking(partidas: list, dificultad: str | None = None, n: int = 3) -> list:
    """Ejercicio 2."""
    if n <= 0:
        return []

    validas = []

    for p in partidas:
        if esta_terminada(p) and (dificultad is None or p.dificultad == dificultad):
            validas.append(p)

    ordenadas = sorted(
        validas,
        key=lambda p: (p.movimientos, p.segundos, p.fecha)
    )

    res = []

    for p in ordenadas[:n]:
        res.append((p.jugador, p.movimientos, p.segundos))

    return res

def esta_terminada(partida: Partida) -> bool:
    """Comprueba si se han encontrado todas las parejas."""
    total = partida.tablero.filas * partida.tablero.columnas // 2
    return partida.parejas == total


def jugador_con_mas_victorias(partidas: list[Partida]) -> tuple[str, int]:
    """Ejercicio 3"""
    victorias = {}
    for partida in partidas:
        if esta_terminada(partida):
            victorias[partida.jugador] = victorias.get(partida.jugador, 0) + 1

    if len(victorias) == 0:
        return (None, 0)

    # Más victorias primero (-v) y, a igualdad, orden alfabético (jugador)
    ordenados = sorted(victorias.items(), key=lambda par: (-par[1], par[0]))
    return ordenados[0]


def mejor_tiempo_por_tablero(partidas: list) -> dict:
    """Ejercicio 4."""
    res = {}

    ordenadas = sorted(partidas, key=lambda p: (p.segundos, p.fecha))

    for p in ordenadas:
        if esta_terminada(p) and p.tablero not in res:
            res[p.tablero] = (p.jugador, p.segundos)

    return res

def partidas_por_mes(partidas: list[Partida], jugador: str | None = None) -> dict[str, int]:
    """Ejercicio 5 ."""
    cuenta = {}
    for partida in partidas:
        if jugador is None or partida.jugador == jugador:
            mes = partida.fecha.strftime("%Y-%m")
            cuenta[mes] = cuenta.get(mes, 0) + 1

    return dict(sorted(cuenta.items()))
 
