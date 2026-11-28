from memory_stats import *

def test_lee_partidas(ruta: str):
    datos = lee_partidas('./data/partidas.csv')

    print(f'La cantidad de partidas leídas han sido: {len(datos)}')

    print('Las dos primeras partidas leídas son:')
    print(datos[:2])

    print('Las dos últimas partidas leídas son:')
    print(datos[-2:])

# Escribe aquí una función de prueba por ejercicio (test_lee_partidas, ...) y llámalas desde
# el bloque de abajo con los parámetros de los «Resultados esperados» del README.

if __name__ == "__main__":
    partidas = lee_partidas("./data/partidas.csv")
     test_lee_partidas()
