# field.py - игровое поле: проверки, постановка, сгорание линий
from settings import SIZE


def new_field():
    field = []
    for y in range(SIZE):
        row = []
        for x in range(SIZE):
            row.append(0)   # 0 - клетка пустая
        field.append(row)
    return field


def can_place(field, shape, cx, cy):
    # помещается ли фигура, если её левый верхний угол в клетке (cx, cy)
    for y in range(len(shape)):
        for x in range(len(shape[y])):
            if shape[y][x] == 1:
                fx = cx + x
                fy = cy + y
                if fx < 0 or fx >= SIZE or fy < 0 or fy >= SIZE:
                    return False
                if field[fy][fx] != 0:
                    return False
    return True


def place(field, piece, cx, cy):
    shape = piece["shape"]
    count = 0
    for y in range(len(shape)):
        for x in range(len(shape[y])):
            if shape[y][x] == 1:
                field[cy + y][cx + x] = piece["color"]
                count += 1
    return count


def clear_lines(field):
    # возвращает сколько линий сгорело
    full_rows = []
    full_cols = []
    for y in range(SIZE):
        if all(field[y][x] != 0 for x in range(SIZE)):
            full_rows.append(y)
    for x in range(SIZE):
        if all(field[y][x] != 0 for y in range(SIZE)):
            full_cols.append(x)
    # сначала нашли все, потом чистим
    for y in full_rows:
        for x in range(SIZE):
            field[y][x] = 0
    for x in full_cols:
        for y in range(SIZE):
            field[y][x] = 0
    return len(full_rows) + len(full_cols)


def any_move(field, pieces):
    # есть ли хоть один ход
    for piece in pieces:
        if piece is None:
            continue
        for cy in range(SIZE):
            for cx in range(SIZE):
                if can_place(field, piece["shape"], cx, cy):
                    return True
    return False
