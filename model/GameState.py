from enum import Enum


class GameState(Enum):
    """Класс, отвечающий за текущее состояние игровой сессии. 0 - игра продолжается, 1 - победа игрока, 2 - победа компьютера"""

    IN_PROGRESS = 0
    HUMAN_WIN = 1
    COMPUTER_WIN = 2
