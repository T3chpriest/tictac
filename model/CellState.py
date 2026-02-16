from enum import Enum


class CellState(Enum):
    """Класс, отвечающий за состояние клетки игрового поля. 0 - пустая клетка, 1 - клетка, занятая игроком, 2 - клетка, занятая компьютером"""

    EMPTY = 0
    HUMAN_MARK = 1
    COMPUTER_MARK = 2
