# pieces.py - фигуры (1 - есть квадратик, 0 - пусто)
import random
from settings import COLORS

SHAPES = [
    [[1]],
    [[1, 1]],
    [[1], [1]],
    [[1, 1, 1]],
    [[1], [1], [1]],
    [[1, 1], [1, 1]],
    [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
    [[1, 1], [1, 0]],
    [[1, 1], [0, 1]],
    [[1, 0], [1, 1]],
    [[0, 1], [1, 1]],
    [[1, 1, 1, 1]],
    [[1], [1], [1], [1]],
    [[1, 0, 0], [1, 0, 0], [1, 1, 1]],
]


def new_piece():
    shape = random.choice(SHAPES)
    color = random.choice(COLORS)
    return {"shape": shape, "color": color}


def new_pieces():
    return [new_piece(), new_piece(), new_piece()]
