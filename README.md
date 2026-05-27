# juego de la vida de conway

implementacion del automata celular de conway en python, con aceleracion numba.

## instalacion

```bash
pip install -r requirements.txt
```

## como correr

```bash
python main.py
```

al arrancar hay una pausa breve mientras numba compila el kernel. solo ocurre la primera vez.

## opciones del menu

```
1. ver patrones clasicos (32x32)
2. ver patrones clasicos (128x128)
3. animar glider
4. animar blinker
5. animar toad
6. animar pulsar
7. simulacion aleatoria
8. benchmark de rendimiento
0. salir
```

## reglas de conway

- celda viva con 2 o 3 vecinos sobrevive
- celda viva con menos de 2 o mas de 3 vecinos muere
- celda muerta con exactamente 3 vecinos nace

los bordes son toroidales (el borde derecho es vecino del izquierdo, y asi con todos).

## archivos

```
juego_de_la_vida.py   clase GameOfLife + kernel numba + patrones
visualize.py          animaciones y graficas
benchmark.py          medicion de rendimiento
main.py               menu principal
```