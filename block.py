from turtle import Turtle
import random
import sys
from player import Player

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]


class Block:
    def __init__(self):
        super().__init__()
        self.all_blocks = []
        sys.getrecursionlimit()
        self.max_x_cor = 370
        self.max_y_cor = 50
        self.starting_y_cor = 250
        self.starting_x_cor = -360

    def generate_block(self):
        while self.starting_y_cor > -self.max_y_cor:
            self.create_block()

    def create_block(self):
        new_block = Turtle("square")
        new_block.shapesize(stretch_wid=1.70, stretch_len=2.80)
        new_block.penup()
        new_block.color(random.choice(COLORS))
        new_block.goto(self.starting_x_cor, self.starting_y_cor)
        self.all_blocks.append(new_block)
        self.starting_x_cor += 70

        if self.starting_x_cor >= self.max_x_cor:
            self.starting_y_cor -= 60
            self.starting_x_cor = -340
