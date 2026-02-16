import tkinter as tk
from model.Game import Game
from model.GameState import GameState
from view.View import View


class Controller:
    def __init__(self, root: tk.Tk):

        self.model = Game()
        self.view = View(root, self)

    def make_turn(self, r, c):
        if self.model.human_turn(r, c):
            self.view.set_mark(r, c, "x")
            if self.model.check_state() == GameState.IN_PROGRESS:
                self.view.set_mark(*self.model.computer_turn(), mark="o")
        match self.model.check_state():
            case GameState.IN_PROGRESS:
                return
            case GameState.COMPUTER_WIN:
                self.view.end_game_event("Победил компьютер")
            case GameState.HUMAN_WIN:
                self.view.end_game_event("Победил игрок")
