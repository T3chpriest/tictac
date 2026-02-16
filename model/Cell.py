from model.CellState import CellState as CS


class Cell:
    """Класс клетки игрового поля. Отображает состояние клетки, а также ее координаты"""

    def __init__(self, x, y):
        self.__x = x
        self.__y = y
        self.state = CS.EMPTY

    @property
    def x(self):
        return self.__x

    @property
    def y(self):
        return self.__y

    @property
    def state(self):
        return self.__value

    @state.setter
    def state(self, value):
        self.__value = value
