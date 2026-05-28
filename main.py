from player import Player
from turtle import Screen
from block import Block
from ball import Ball
from scoreboard import Scoreboard
import time


screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Breakout Game")
screen.tracer(0)


# Ss for turtle screen If we have 800x600.
# It means that the 0,0 is the middle, and -400 is the leftest in the x axis and 400 is the rightest in the x axis
# And -300 is the the most down point in the y axis and 300 is the most up point in the y axis.

new_player = Player((0, -225))
ball = Ball()

block = Block()
block.generate_block()
all_blocks = block.all_blocks
scoreboard = Scoreboard()

screen.listen()
screen.onkey(new_player.go_right, "d")
screen.onkey(new_player.go_right, "Right")
screen.onkey(new_player.go_left, "a")
screen.onkey(new_player.go_left, "Left")


game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    # Detect collision with the paddle (player)
    if ball.distance(new_player) < 50 and ball.ycor() > -230:
        ball.bounce_y()

    # Detect collision with the left or right walls
    if ball.xcor() > 370:  # Right wall
        ball.bounce_x()
    if ball.xcor() < -370:  # Left wall
        ball.bounce_x()

    # detect collision with the roof
    if ball.ycor() > 290:
        ball.bounce_y()

    for block in all_blocks:
        if ball.check_collision_with_block(block):
            ball.bounce_y()  # Or bounce_x() depending on how the ball hits the block
            block.hideturtle()  # Hide the block after collision (or remove from list)
            all_blocks.remove(block)
            scoreboard.point()

    # Detect ball missed by the player (if it goes past the paddle)
    if ball.ycor() < -300:
        ball.reset_position()
        block = Block()
        block.generate_block()
        all_blocks = block.all_blocks
        scoreboard.score = 0
        scoreboard.update_scoreboard()

screen.exitonclick()
