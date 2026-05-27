"""
visualize.py
visualizacion del juego de la vida de conway.
animaciones y graficas estaticas usando matplotlib.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

from juego_de_la_vida import (
    GameOfLife,
    make_glider,
    make_blinker,
    make_toad,
    make_block,
    make_pulsar,
)


def mostrar_tablero(board, title="juego de la vida", generacion=0):
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.imshow(board, cmap="binary", interpolation="nearest")
    ax.set_title(f"{title} - generacion {generacion}")
    ax.axis("off")
    plt.tight_layout()
    plt.show()


def animar_patron(game, steps=50, interval=150, title="juego de la vida"):
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.axis("off")

    # muestra el estado inicial antes de empezar la animacion
    img = ax.imshow(game.get_state(), cmap="binary", interpolation="nearest")
    titulo = ax.set_title(f"{title} - generacion 0/{steps}")

    def init():
        # frame inicial sin avanzar generaciones
        img.set_data(game.get_state())
        titulo.set_text(f"{title} - generacion 0/{steps}")
        return [img, titulo]

    def update(frame):
        # avanza una generacion y actualizar la imagen
        game.step()
        img.set_data(game.get_state())
        titulo.set_text(f"{title} - generacion {frame}/{steps}")
        return [img, titulo]

    anim = animation.FuncAnimation(
        fig,
        update,
        frames=range(1, steps + 1),
        init_func=init,
        interval=interval,
        blit=False,
        repeat=False,
    )

    plt.tight_layout()
    plt.show()
    return anim


def comparar_patrones(rows=32, cols=32, steps=10):
    patrones = {
        "glider":  make_glider(rows, cols),
        "blinker": make_blinker(rows, cols),
        "toad":    make_toad(rows, cols),
        "block":   make_block(rows, cols),
        "pulsar":  make_pulsar(rows, cols),
    }

    fig, axes = plt.subplots(2, 3, figsize=(13, 9))
    axes = axes.flatten()

    for ax, (nombre, estado_inicial) in zip(axes, patrones.items()):
        # simula los pasos y mostrar el estado final de cada patron
        game = GameOfLife(rows, cols, initial_state=estado_inicial)
        game.run(steps)
        ax.imshow(game.get_state(), cmap="binary", interpolation="nearest")
        ax.set_title(f"{nombre} - gen {steps}")
        ax.axis("off")

    # oculta el subplot sobrante (5 patrones en grilla 2x3)
    for j in range(len(patrones), len(axes)):
        axes[j].set_visible(False)

    plt.suptitle(f"patrones clasicos ({rows}x{cols})", fontsize=14)
    plt.tight_layout()
    plt.show()


# para probar directamente este archivo
if __name__ == "__main__":
    print("mostrando comparacion de patrones clasicos...")
    comparar_patrones(rows=32, cols=32, steps=10)

    print("animando el glider en grilla 32x32...")
    game_glider = GameOfLife(32, 32, initial_state=make_glider(32, 32))
    animar_patron(game_glider, steps=60, title="glider")

    print("animando el blinker en grilla 32x32...")
    game_blinker = GameOfLife(32, 32, initial_state=make_blinker(32, 32))
    animar_patron(game_blinker, steps=20, title="blinker")