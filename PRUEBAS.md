# Comprobaciones visibles de M3

## Parte 1 · El juego

Prueba las funciones de lógica antes de abrir la interfaz gráfica (el bloque final de
`logic_student.py` es un buen punto de partida):

- `descubre_carta` devuelve `False` para una posición fuera del tablero, para una carta
  ya visible o encontrada y cuando ya hay dos cartas pendientes;
- nunca hay más de dos cartas en `"pendientes"`;
- `resuelve_turno` deja una pareja en `ENCONTRADA` y vuelve a ocultar dos símbolos
  distintos; en ambos casos suma un movimiento y vacía `"pendientes"`;
- `resuelve_turno` lanza `ValueError` si no hay exactamente dos cartas pendientes.

Después juega partidas de 2×4, 2×6 y 4×4 para comprobar la integración con el motor.

## Parte 2 · Las estadísticas

Escribe en `memory_stats_test.py` una función de prueba por ejercicio y comprueba que
`python memory_stats_test.py` imprime los «Resultados esperados» del README. Además:

- `ranking(partidas, "FACIL", 5)` ordena bien los empates: a igualdad de movimientos, menos
  segundos; a igualdad de segundos, la partida más antigua;
- `ranking([])` y `partidas_por_mes([])` devuelven una lista y un diccionario vacíos;
- `jugador_con_mas_victorias` resuelve un empate por orden alfabético: los datos de ejemplo
  no traen ninguno, así que pruébalo con una lista pequeña de `Partida` hecha a mano;
- en `mejor_tiempo_por_tablero`, la partida más rápida del tablero 6×6 no está terminada y
  no debe salir;
- al completar una partida en el juego, la tuya aparece en `data/mis_partidas.csv` y, si
  es de las mejores de su dificultad, en la clasificación.

## Pruebas que hemos realizado

Para comprobar que todo funcionaba bien, primero ejecutamos `python logic_student.py` y `python memory_stats_test.py`.

Con el primero comprobamos que se generaba el tablero y que las funciones de las cartas funcionaban sin dar errores.

Con el segundo se leyeron las 73 partidas del CSV y probamos los cinco ejercicios de estadísticas. Los rankings, el jugador con más victorias, los mejores tiempos por tablero y las partidas por mes dieron los resultados esperados.

Después probamos el juego con distintos tamaños de tablero:

- **4x4:** conseguimos las 8 parejas en 15 movimientos y 40 segundos.
- **2x4:** conseguimos las 4 parejas en 7 movimientos y 16 segundos.
- **2x6:** conseguimos las 6 parejas en 10 movimientos y 23 segundos.

En los tres casos pudimos terminar la partida y apareció la clasificación correspondiente.

También comprobamos que las partidas se guardaban en `data/mis_partidas.csv`. Después de jugar dos partidas, vimos que aparecían las dos y que la segunda no había borrado la primera.


