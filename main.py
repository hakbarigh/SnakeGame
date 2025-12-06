import tkinter as tk
import random
from Entities.snake import Snake

window = tk.Tk()
window.title("Snake Game v0.1")
window.resizable(width=False, height=False)

snake = Snake(window)
snake.game_start()

window.mainloop()
