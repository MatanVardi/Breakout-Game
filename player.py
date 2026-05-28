from turtle import Turtle

class Player(Turtle):
    def __init__(self, coordinates):
        super().__init__()
        self.current_y = self.ycor()
        self.color("white")
        self.shape("square")
        self.turtlesize(stretch_wid= 0.7, stretch_len= 6)
        self.penup()
        self.setpos(coordinates)


    def go_right(self):
        new_x = self.xcor() + 30
        self.goto(new_x,self.ycor())

    def go_left(self):
        new_x = self.xcor() - 30
        self.goto(new_x, self.ycor())
