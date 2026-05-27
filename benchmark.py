"""
mide el tiempo promedio por iteracion para distintos tamaños de tablero,
genera graficas en escala normal y log-log, y compara con curvas teoricas.
"""

import time
import numpy as np
import matplotlib.pyplot as plt

from juego_de_la_vida import GameOfLife


def medir_tiempo(rows, cols, steps=10, repeticiones=5):
    tiempos = []

    for _ in range(repeticiones):
        game = GameOfLife(rows, cols)
        inicio = time.perf_counter()
        game.run(steps)
        fin = time.perf_counter()
        # tiempo por iteracion = tiempo total / numero de pasos
        tiempos.append((fin - inicio) / steps)

    # promedio entre repeticiones para reducir ruido
    return float(np.mean(tiempos))


def correr_benchmark():
    # tamaños de grilla a probar: de 32x32 hasta 1024x1024
    lados = [32, 64, 128, 256, 512, 1024]
    tamanhos = [lado ** 2 for lado in lados]
    tiempos = []

    print(f"\n{'grilla':<12} {'celdas':<12} {'tiempo/iter (ms)'}")
    print("-" * 42)

    for lado in lados:
        t = medir_tiempo(lado, lado, steps=10, repeticiones=5)
        tiempos.append(t)
        print(f"{lado}x{lado:<8} {lado**2:<12,} {t * 1000:.3f}")

    return tamanhos, tiempos


def graficar_resultados(tamanhos, tiempos):
    tamanhos = np.array(tamanhos)
    tiempos  = np.array(tiempos)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # grafica izquierda: escala normal
    ax1.plot(tamanhos, tiempos * 1000, "o-", color="steelblue",
             linewidth=2, markersize=7, label="tiempo medido")
    ax1.set_xlabel("numero de celdas (n)")
    ax1.set_ylabel("tiempo por iteracion (ms)")
    ax1.set_title("rendimiento empirico - escala normal")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # grafica derecha: escala log-log para identificar la complejidad
    n = tamanhos
    factor = tiempos[0]  # normalizar curvas teoricas al primer punto medido

    # curvas teoricas normalizadas
    on     = factor * (n / n[0])
    onlogn = factor * (n * np.log(n)) / (n[0] * np.log(n[0]))
    on2    = factor * (n / n[0]) ** 2

    ax2.loglog(tamanhos, tiempos * 1000, "o-", color="steelblue",
               linewidth=2, markersize=7, label="tiempo medido")
    ax2.loglog(n, on     * 1000, "--", color="green",  alpha=0.7, label="o(n)")
    ax2.loglog(n, onlogn * 1000, "--", color="orange", alpha=0.7, label="o(n log n)")
    ax2.loglog(n, on2    * 1000, "--", color="red",    alpha=0.7, label="o(n^2)")

    # regresion lineal en log-log para estimar la pendiente empirica
    # una pendiente cercana a 1 indica complejidad o(n)
    pendiente, _ = np.polyfit(np.log(n), np.log(tiempos), 1)

    ax2.set_xlabel("numero de celdas (n) - escala log")
    ax2.set_ylabel("tiempo por iteracion (ms) - escala log")
    ax2.set_title(f"rendimiento empirico - log-log\npendiente empirica: {pendiente:.3f}")
    ax2.legend()
    ax2.grid(True, which="both", alpha=0.3)

    plt.suptitle("analisis de complejidad empirica - juego de la vida", fontsize=13)
    plt.tight_layout()
    plt.savefig("benchmark_resultados.png", dpi=150, bbox_inches="tight")
    plt.show()

    # mostrar interpretacion de la pendiente en consola
    print(f"\ngrafica guardada como 'benchmark_resultados.png'")
    print(f"pendiente log-log estimada: {pendiente:.3f}")
    if pendiente < 1.2:
        print("interpretacion: complejidad cercana a o(n) - muy eficiente")
    elif pendiente < 1.7:
        print("interpretacion: complejidad entre o(n) y o(n^1.5)")
    else:
        print("interpretacion: complejidad cercana a o(n^2)")


# para correr directamente este archivo
if __name__ == "__main__":
    print("corriendo benchmark...\n")
    tamanhos, tiempos = correr_benchmark()
    print("\ngenerando graficas...")
    graficar_resultados(tamanhos, tiempos)