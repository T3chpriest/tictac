from Field import Field
from CellState import CellState
from model.GameState import GameState


class Game:
    """Класс, отвечающий за логику игровой сессии"""

    def __init__(self):
        self.field = Field()
        self.game_state = GameState.IN_PROGRESS
        self.cells = [
            cell for row in self.field.cells for cell in row
        ]  # формирование одномерного массива из всех ячеек игрового поля. Здесь и далее - не нарушает связи
        self.rcells = [
            cell for row in list(map(list, zip(*self.field.cells))) for cell in row
        ]  # формирование одномерного массива из всех ячеек перевернутого поля - для удобства взятия срезов далее
        self.combinations = [
            self.cells[:3],
            self.cells[3:6],
            self.cells[6:],
            self.rcells[:3],
            self.rcells[3:6],
            self.rcells[6:],
            [self.cells[0], self.cells[4], self.cells[8]],
            [self.cells[2], self.cells[4], self.cells[6]],
        ]  # список всех выигрышных комбинаций в игре

    def __is_empty_cell(self, x, y):
        return self.field[x][y].state

    def check_state(self):
        for combination in self.combinations:
            states = [x.state for x in combination]
            if states.count(CellState.HUMAN_MARK) == 3:
                self.game_state = GameState.HUMAN_WIN
            if states.count(CellState.COMPUTER_MARK) == 3:
                self.game_state = GameState.COMPUTER_WIN
        return self.game_state

    def human_turn(self, x, y):
        self.field.check_index(x, y)
        if self.__is_empty_cell(x, y):
            self.field[x][y].state = CellState.HUMAN_MARK
            return True
        else:
            return False

    def computer_turn(self):
        """логика хода компьютера"""
        for combination in self.combinations:
            states = [x.state for x in combination]
            if (
                states.count(CellState.HUMAN_MARK) == 2
                or states.count(CellState.COMPUTER_MARK) == 2
            ):
                for cell in combination:
                    if cell.state == CellState.EMPTY:
                        cell.state = CellState.COMPUTER_MARK
                        return cell.x, cell.y
                    else:
                        continue
            else:  # штатное завершение цикла означает, что следующий ход не принесет победу ни одной из сторон
                for cell in self.cells:
                    if cell.state == CellState.EMPTY:
                        cell.state = CellState.COMPUTER_MARK
                        return cell.x, cell.y
                    else:
                        continue


game = Game()
game.human_turn(0, 0)
game.human_turn(0, 1)
game.human_turn(0, 2)

print(game.check_state())
