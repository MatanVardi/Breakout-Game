from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(300, -260)
        self.score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(self.score, align="left", font=("Courier", 40, "normal"))

    def point(self):
        self.score += 4
        self.update_scoreboard()
