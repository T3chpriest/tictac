import tkinter as tk
from controller.Controller import Controller

"""запуск окна приложения"""
root = tk.Tk()
app = Controller(root)


root.mainloop()
