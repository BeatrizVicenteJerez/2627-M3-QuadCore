from memory_stats import *

def test_lee_partidas():
    datos = lee_partidas('./data/partidas.csv')

    print(f'La cantidad de partidas leídas han sido: {len(datos)}')

    print('Las dos primeras partidas leídas son:')
    print(datos[:2])

    print('Las dos últimas partidas leídas son:')
    print(datos[-2:])

# Escribe aquí una función de prueba por ejercicio (test_lee_partidas, ...) y llámalas desde
# el bloque de abajo con los parámetros de los «Resultados esperados» del README.

def test_jugador_con_mas_victorias(partidas):
    ##Test ejercicio 3 
    print('TEST 3 jugador_con_mas_victorias')
    jugador, victorias = jugador_con_mas_victorias(partidas)
    print(f'El jugador con más victorias es {jugador} con {victorias} partidas terminadas.')


def test_partidas_por_mes(partidas, jugador=None):
    ###Test ejercicio 5 
    print('TEST 5 partidas_por_mes')
    print(f'Las partidas por mes del jugador {jugador} son:')
    resultado = partidas_por_mes(partidas, jugador)
    for mes, numero in resultado.items():
        print(f'{mes}: {numero}')



if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
     test_lee_partidas()


##test 3
    print()
    test_jugador_con_mas_victorias(partidas)
    test_jugador_con_mas_victorias([])

##test 5 
    print()
    test_partidas_por_mes(partidas)
    test_partidas_por_mes(partidas, "Bruno Salas")
    test_partidas_por_mes(partidas, "Nadie")
