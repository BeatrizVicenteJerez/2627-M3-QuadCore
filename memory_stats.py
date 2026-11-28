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
from typing import NamedTuple, Optional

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
        for id_partida, jugador, fecha, filas, columnas, movimientos, parejas, segundos, dificultad in lector:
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
            partida = Partida(id_partida, jugador, fecha, tablero, movimientos, parejas, segundos, dificultad)
            partidas.append(partida)
    return partidas


def crea_tablero(filas, columnas):
    tablero = Tablero(filas, columnas)
    return tablero



def ranking(partidas: list, dificultad: Optional[str] = None, n: int = 3) -> list:
    """Ejercicio 2."""
    raise NotImplementedError


def jugador_con_mas_victorias(partidas: list) -> tuple:
    """Ejercicio 3."""
    raise NotImplementedError


def mejor_tiempo_por_tablero(partidas: list) -> dict:
    """Ejercicio 4."""
    raise NotImplementedError


def partidas_por_mes(partidas: list, jugador: Optional[str] = None) -> dict:
    """Ejercicio 5."""
    raise NotImplementedError
