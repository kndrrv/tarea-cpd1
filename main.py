"""
main.py
punto de entrada principal del juego de la vida de conway.
menu interactivo para ejecutar visualizaciones y benchmark.
"""

from juego_de_la_vida import (
    GameOfLife,
    make_glider,
    make_blinker,
    make_toad,
    make_block,
    make_pulsar,
)
from visualize import animar_patron, comparar_patrones
from benchmark import correr_benchmark, graficar_resultados


def menu():
    # imprime las opciones disponibles y retorna la eleccion del usuario
    print("\njuego de la vida de conway")
    print("1. ver patrones clasicos (32x32)")
    print("2. ver patrones clasicos (128x128)")
    print("3. animar glider")
    print("4. animar blinker")
    print("5. animar toad")
    print("6. animar pulsar")
    print("7. simulacion aleatoria")
    print("8. benchmark de rendimiento")
    print("0. salir")
    return input("opcion: ").strip()


def main():
    while True:
        opcion = menu()

        if opcion == "1":
            comparar_patrones(rows=32, cols=32, steps=10)

        elif opcion == "2":
            comparar_patrones(rows=128, cols=128, steps=10)

        elif opcion == "3":
            game = GameOfLife(32, 32, initial_state=make_glider(32, 32))
            animar_patron(game, steps=80, title="glider")

        elif opcion == "4":
            game = GameOfLife(32, 32, initial_state=make_blinker(32, 32))
            animar_patron(game, steps=20, title="blinker")

        elif opcion == "5":
            game = GameOfLife(32, 32, initial_state=make_toad(32, 32))
            animar_patron(game, steps=20, title="toad")

        elif opcion == "6":
            game = GameOfLife(40, 40, initial_state=make_pulsar(40, 40))
            animar_patron(game, steps=30, interval=200, title="pulsar")

        elif opcion == "7":
            try:
                # el usuario define el tamaño y duracion de la simulacion
                lado = int(input("tamaño de la grilla (ej: 64): "))
                pasos = int(input("generaciones a animar: "))
                game = GameOfLife(lado, lado)
                animar_patron(game, steps=pasos, title=f"aleatorio {lado}x{lado}")
            except ValueError:
                print("ingresa numeros validos.")

        elif opcion == "8":
            # mide tiempos y genera las graficas de complejidad
            tamanhos, tiempos = correr_benchmark()
            graficar_resultados(tamanhos, tiempos)

        elif opcion == "0":
            # salir del loop principal
            break


if __name__ == "__main__":
    main()