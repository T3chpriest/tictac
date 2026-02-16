from Cell import Cell
import CellState


class Field:
    """Отображает текущее состояние игрового поля"""

    FIELD_SIZE = 3

    def __init__(self):
        self.cells = [
            [Cell(i, j) for j in range(self.FIELD_SIZE)] for i in range(self.FIELD_SIZE)
        ]

    def __getitem__(self, x):
        return self.cells[x]

    @staticmethod
    def check_index(x, y):
        if x >= Field.FIELD_SIZE or y >= Field.FIELD_SIZE:
            raise IndexError("Координаты за пределами игрового поля")
