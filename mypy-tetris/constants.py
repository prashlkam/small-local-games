
# Tetris Game Constants

# Grid dimensions
GRID_WIDTH = 10
GRID_HEIGHT = 20

# Block dimensions in pixels
BLOCK_SIZE = 30

# Colors (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)

# Tetrimino shapes and colors
# Each shape is a list of rotations, where each rotation is a list of (x_offset, y_offset) tuples.
# 0 represents the empty cell, non-zero represents a block piece part.

# I Piece: Cyan
I_SHAPE = [
    [(0, 0), (1, 0), (2, 0), (3, 0)], # Horizontal
    [(0, 0), (0, 1), (0, 2), (0, 3)]  # Vertical
]
I_COLOR = (0, 255, 255)

# O Piece: Yellow
O_SHAPE = [
    [(0, 0), (1, 0), (0, 1), (1, 1)]
]
O_COLOR = (255, 255, 0)

# T Piece: Purple
T_SHAPE = [
    [(0, 0), (1, 0), (2, 0), (1, 1)],
    [(0, 0), (1, 0), (2, 0), (1, -1)],
    [(0, 0), (1, 0), (2, 0), (1, 1)], # Duplicate rotation for simplicity in initial build
    [(0, 0), (0, 1), (0, 2), (1, 1)]
]
T_COLOR = (128, 0, 128)

# S Piece: Green
S_SHAPE = [
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    [(0, 0), (0, 1), (1, 1), (1, 2)]
]
S_COLOR = (0, 255, 0)

# Z Piece: Red
Z_SHAPE = [
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    [(0, 0), (0, 1), (1, 0), (1, -1)]
]
Z_COLOR = (255, 0, 0)

# J Piece: Blue
J_SHAPE = [
    [(0, 0), (0, 1), (1, 1), (2, 1)],
    [(0, 0), (1, 0), (1, 1), (1, 2)]
]
J_COLOR = (0, 0, 255)

# L Piece: Orange
L_SHAPE = [
    [(0, 0), (0, 1), (1, 1), (2, 1)],
    [(0, 0), (1, 0), (1, 1), (1, 2)]
]
L_COLOR = (255, 165, 0)


# Dictionary mapping piece names to their definitions
PIECES = {
    'I': {'shapes': I_SHAPE, 'color': I_COLOR},
    'O': {'shapes': O_SHAPE, 'color': O_COLOR},
    'T': {'shapes': T_SHAPE, 'color': T_COLOR},
    'S': {'shapes': S_SHAPE, 'color': S_COLOR},
    'Z': {'shapes': Z_SHAPE, 'color': Z_COLOR},
    'J': {'shapes': J_SHAPE, 'color': J_COLOR},
    'L': {'shapes': L_SHAPE, 'color': L_COLOR}
}
