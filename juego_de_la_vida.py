"""
juego_de_la_vida.py
implementacion orientada a objetos del juego de la vida de conway.
acelerado con numba @njit para compilar el calculo de vecinos a codigo maquina.
"""

import numpy as np
from numba import njit


# compila a codigo maquina con numba para mayor velocidad
@njit(cache=True)
def _calcular_siguiente(board):
    rows, cols = board.shape
    new_board = np.zeros((rows, cols), dtype=np.uint8)

    for r in range(rows):
        for c in range(cols):
            # suma los 8 vecinos usando modulo para bordes toroidales
            # (el borde derecho es vecino del izquierdo, y el de arriba del de abajo)
            vecinos = (
                board[(r - 1) % rows, (c - 1) % cols] +
                board[(r - 1) % rows,  c             ] +
                board[(r - 1) % rows, (c + 1) % cols] +
                board[ r,             (c - 1) % cols] +
                board[ r,             (c + 1) % cols] +
                board[(r + 1) % rows, (c - 1) % cols] +
                board[(r + 1) % rows,  c             ] +
                board[(r + 1) % rows, (c + 1) % cols]
            )

            viva = board[r, c]

            # supervivencia: celda viva con 2 o 3 vecinos sobrevive
            # reproduccion: celda muerta con exactamente 3 vecinos nace
            # soledad/superpoblacion: cualquier otro caso muere o sigue muerta
            if viva == 1:
                if vecinos == 2 or vecinos == 3:
                    new_board[r, c] = 1
            else:
                if vecinos == 3:
                    new_board[r, c] = 1

    return new_board


def _compilar_numba():
    # corre el kernel una vez con un tablero vacio para forzar la compilacion jit
    # asi el tiempo de compilacion no afecta las mediciones del benchmark
    dummy = np.zeros((4, 4), dtype=np.uint8)
    _calcular_siguiente(dummy)


# compila numba al importar el modulo, antes de cualquier simulacion
print("compilando kernel numba... ", end="", flush=True)
_compilar_numba()
print("listo.")


class GameOfLife:

    def __init__(self, rows: int, cols: int, initial_state=None):
        self.rows = rows
        self.cols = cols
        self.generacion = 0

        if initial_state is not None:
            # verifica que el estado inicial tenga el tamaño correcto
            assert initial_state.shape == (rows, cols), (
                f"initial_state debe tener shape ({rows}, {cols})"
            )
            self.board = initial_state.astype(np.uint8)
        else:
            # tablero aleatorio con 30% de celdas vivas
            self.board = np.random.choice(
                [0, 1], size=(rows, cols), p=[0.7, 0.3]
            ).astype(np.uint8)

    def step(self):
        # avanza una generacion y actualiza el contador
        self.board = _calcular_siguiente(self.board)
        self.generacion += 1
        return self.board

    def run(self, steps: int):
        # ejecuta varios pasos y guarda el historial de estados
        historial = []
        for _ in range(steps):
            historial.append(self.step().copy())
        return historial

    def get_state(self):
        # retorna copia para evitar modificar el estado interno
        return self.board.copy()

    def reset(self, initial_state=None):
        # reinicia la generacion y el tablero
        self.generacion = 0
        if initial_state is not None:
            self.board = initial_state.astype(np.uint8)
        else:
            self.board = np.random.choice(
                [0, 1], size=(self.rows, self.cols), p=[0.7, 0.3]
            ).astype(np.uint8)

    def contar_vivas(self):
        # suma todos los 1s del tablero
        return int(self.board.sum())

    def __repr__(self):
        return (
            f"GameOfLife(rows={self.rows}, cols={self.cols}, "
            f"generacion={self.generacion}, vivas={self.contar_vivas()})"
        )


# patrones clasicos

# nave espacial que se desplaza en diagonal, periodo 4
def make_glider(rows, cols, offset_r=1, offset_c=1):
    board = np.zeros((rows, cols), dtype=np.uint8)
    glider = np.array([
        [0, 1, 0],
        [0, 0, 1],
        [1, 1, 1],
    ], dtype=np.uint8)
    # insertar patron en la posicion indicada
    board[offset_r:offset_r + 3, offset_c:offset_c + 3] = glider
    return board


# oscilador de periodo 2: tres celdas en linea que alternan horizontal/vertical
def make_blinker(rows, cols):
    board = np.zeros((rows, cols), dtype=np.uint8)
    cr, cc = rows // 2, cols // 2
    board[cr, cc - 1:cc + 2] = 1
    return board


# oscilador de periodo 2: dos filas desplazadas una celda
def make_toad(rows, cols):
    board = np.zeros((rows, cols), dtype=np.uint8)
    cr, cc = rows // 2, cols // 2
    board[cr,     cc:cc + 3]     = 1
    board[cr + 1, cc - 1:cc + 2] = 1
    return board


# estructura estatica: cuadrado 2x2 que nunca cambia
def make_block(rows, cols):
    board = np.zeros((rows, cols), dtype=np.uint8)
    cr, cc = rows // 2, cols // 2
    board[cr:cr + 2, cc:cc + 2] = 1
    return board


# oscilador de periodo 3, se centra automaticamente en el tablero
def make_pulsar(rows, cols):
    board = np.zeros((rows, cols), dtype=np.uint8)
    patron = np.array([
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [1,0,0,0,0,1,0,1,0,0,0,0,1],
        [0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,0,1,1,1,0,0,0,1,1,1,0,0],
    ], dtype=np.uint8)
    pr, pc = patron.shape
    # calcula posicion para centrar el patron en el tablero
    cr = (rows - pr) // 2
    cc = (cols - pc) // 2
    board[cr:cr + pr, cc:cc + pc] = patron
    return board