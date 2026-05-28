from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("circle")
        self.penup()
        self.x_move = 10
        self.y_move = 10
        self.move_speed = 0.1

    def move(self):
        new_x = self.xcor() - self.x_move
        new_y = self.ycor() - self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        self.move_speed *= 0.9

    def reset_position(self):
        self.goto(0, -50)
        self.move_speed = 0.1
        self.bounce_x()

    def check_collision_with_block(self, block):
        # Get the coordinates and size of the block
        block_x = block.xcor()  # X position of the block
        block_y = block.ycor()  # Y position of the block

        # Calculate block's width and height based on shapesize
        block_width = block.shapesize()[1] * 20  # Horizontal size: stretch_len * 20
        block_height = block.shapesize()[0] * 20  # Vertical size: stretch_wid * 20

        # Get the coordinates of the ball
        ball_x = self.xcor()
        ball_y = self.ycor()
        ball_radius = self.shapesize()[0] * 10  # Ball's radius (based on its stretch_wid)

        # Check if the ball's coordinates are within the block's boundaries
        if (block_x - block_width / 2 < ball_x + ball_radius and
                block_x + block_width / 2 > ball_x - ball_radius and
                block_y - block_height / 2 < ball_y + ball_radius and
                block_y + block_height / 2 > ball_y - ball_radius):
            # Collision has occurred, return True
            return True

        return False  # No collision
