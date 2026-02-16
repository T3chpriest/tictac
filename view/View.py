import tkinter as tk
from tkinter.messagebox import showinfo


class View:
    FIELD_SIZE = 3

    def __init__(self, root, controller):
        self.__root = root
        self.__controller = controller
        self.__field = self.create_field()

    def set_mark(self, x, y, mark):
        self.__field[x][y]["text"] = mark

    def end_game_event(self, message):
        self.__show_endgame_message(message)
        self.__block_field()

    def __show_endgame_message(self, message):
        showinfo(title="Игра окончена", message=message)

    def __block_field(self):
        for row in range(3):
            for col in range(3):
                self.__field[row][col]["state"] = tk.DISABLED

    def create_field(self):
        self.__root.title("TicTacToe")
        self.__root.geometry("300x300")

        buttons_frame = tk.Frame(self.__root)
        buttons_frame.pack()
        field = []
        for row in range(self.FIELD_SIZE):
            field_row = []
            for col in range(self.FIELD_SIZE):
                button = tk.Button(
                    buttons_frame,
                    width=30,
                    height=15,
                    command=lambda r=row, c=col: self.__controller.make_turn(r, c),
                )

                button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

                buttons_frame.grid_rowconfigure(row, weight=1)
                buttons_frame.grid_columnconfigure(col, weight=1)

                field_row.append(button)
            field.append(field_row)
        return field
