from memory_stats import (
    jugador_con_mas_victorias,
    lee_partidas,
    mejor_tiempo_por_tablero,
    partidas_por_mes,
    ranking,
)

# Escribe aquí una función de prueba por ejercicio (test_lee_partidas, ...) y llámalas desde
# el bloque de abajo con los parámetros de los «Resultados esperados» del README.

## Test ejercicio 1
def test_lee_partidas():
    """Comprueba la lectura de las partidas del CSV."""
    datos = lee_partidas('./data/partidas.csv')

    print(f'La cantidad de partidas leídas han sido: {len(datos)}')

    print('Las dos primeras partidas leídas son:')
    print(datos[:2])

    print('Las dos últimas partidas leídas son:')
    print(datos[-2:])

## Test ejercicio 2
def test_ranking(partidas, dificultad=None, n=3):
    """Muestra el ranking de las mejores partidas."""
    print("TEST ranking")
    print(f"Las {n} mejores partidas de dificultad {dificultad} son:")

    resultado = ranking(partidas, dificultad, n)

    for jugador, movimientos, segundos in resultado:
        print(f"{jugador} con {movimientos} movimientos en {segundos} segundos.")


## Test ejercicio 3 
def test_jugador_con_mas_victorias(partidas):
    """Comprueba el jugador con más victorias."""
    print('TEST 3 jugador_con_mas_victorias')
    jugador, victorias = jugador_con_mas_victorias(partidas)
    print(f'El jugador con más victorias es {jugador} con {victorias} partidas terminadas.')

## Test ejercicio 4
def test_mejor_tiempo_por_tablero(partidas):
    """Muestra el mejor tiempo de cada tablero."""
    print("TEST 4 mejor_tiempo_por_tablero")

    resultado = mejor_tiempo_por_tablero(partidas)

    for tablero, datos in resultado.items():
        jugador, segundos = datos
        print(f"Tablero {tablero}: {jugador} en {segundos} segundos.")


## Test ejercicio 5 
def test_partidas_por_mes(partidas, jugador=None):
    """Comprueba el número de partidas por mes."""
    print('TEST 5 partidas_por_mes')
    print(f'Las partidas por mes del jugador {jugador} son:')
    resultado = partidas_por_mes(partidas, jugador)

    for mes, numero in resultado.items():
        print(f'{mes}: {numero}')



if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
    ## Test 1 
    test_lee_partidas()
    
    ## Test 2
    print()
    test_ranking(partidas)
    test_ranking(partidas, "DIFICIL")
    test_ranking(partidas, "FACIL", 5)
    
    ## Test 3
    print()
    test_jugador_con_mas_victorias(partidas)
    test_jugador_con_mas_victorias([])

    ## Test 4
    print()
    test_mejor_tiempo_por_tablero(partidas)
    test_mejor_tiempo_por_tablero([])

    ## Test 5 
    print()
    test_partidas_por_mes(partidas)
    test_partidas_por_mes(partidas, "Bruno Salas")
    test_partidas_por_mes(partidas, "Nadie")
