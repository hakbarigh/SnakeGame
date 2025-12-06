import tkinter as tk
import random

CELL_SIZE = 15
GRID_SIZE = 30

class Snake:
    def __init__(self, window):
        self.window = window

        self.canvas = tk.Canvas(
            window,
            width=CELL_SIZE * GRID_SIZE,
            height=CELL_SIZE * GRID_SIZE,
            background="white"
        )
        self.canvas.pack()

        self.direction = "Right"
        self.body = [(5, 5), (4, 5), (3, 5)]
        self.food = None
        self.game_over_text = None

        self.window.bind("<Key>", self.change_direction)

    def game_start(self):
        self.place_food()
        self.game_loop()

    def game_loop(self):
        self.draw()
        self.check_status()
        if self.game_over_text is not None:
            self.game_over()
        else:
            self.move()
            self.window.after(120, self.game_loop)

    def change_direction(self, event):
        key = event.keysym

        opposites = {("Left", "Right"), ("Up", "Down"), ("Right", "Left"), ("Down", "Up")}
        if (self.direction, key) not in opposites:
            if key in ["Left", "Right", "Up", "Down"]:
                self.direction = key

    def check_status(self):
        head_x, head_y = self.body[0]
        if head_x > GRID_SIZE or head_x < 0 or head_y > GRID_SIZE or head_y < 0:
            self.game_over_text = "Wall Collision"
        elif (head_x, head_y) in self.body[1:]:
            self.game_over_text = "Self Collision"

    def move(self):
        head_x, head_y = self.body[0]

        if self.direction == "Right": head_x += 1
        elif self.direction == "Left": head_x -= 1
        elif self.direction == "Up": head_y -= 1
        elif self.direction == "Down": head_y += 1

        new_head = (head_x, head_y)
        self.body.insert(0, new_head)

        if new_head == self.food:
            self.place_food()
        else:
            self.body.pop()

    def draw(self):
        self.canvas.delete("all")

        self.draw_food()
        for i in range(0, len(self.body)):
            b_x, b_y = self.body[i]
            color = "black" if i % 2 == 0 else "white"
            self.draw_body_cell(b_x, b_y, color)

    def place_food(self):
        self.food = (
            random.randrange(0, GRID_SIZE - 1),
            random.randrange(0, GRID_SIZE - 1)
        )

    def draw_food(self):
        f_x, f_y = self.food

        self.canvas.create_oval(
            f_x * CELL_SIZE,
            f_y * CELL_SIZE,
            f_x * CELL_SIZE + CELL_SIZE,
            f_y * CELL_SIZE + CELL_SIZE,
            fill="orange",
            outline="orange"
        )

    def draw_body_cell(self, x, y, color):
        self.canvas.create_rectangle(
            x * CELL_SIZE,
            y * CELL_SIZE,
            x * CELL_SIZE + CELL_SIZE,
            y * CELL_SIZE + CELL_SIZE,
            fill=color,
            outline="black"
        )

    def game_over(self):
        self.canvas.create_text(
            GRID_SIZE * CELL_SIZE / 2,
            GRID_SIZE * CELL_SIZE / 2,
            fill="black",
            text=f"Your snake has eaten {len(self.body)} foods.\n\nGAME OVER!\nBecause of: {self.game_over_text}",
        )
        self.window.after_cancel(self.game_loop)