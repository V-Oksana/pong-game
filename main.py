# Components:
# ball
# players
# score
# barrier

from turtle import Screen
from puddle import Puddle
from ball import Ball
from score import Score
import time


r_puddle = Puddle(350, 0)
l_puddle = Puddle(-350, 0)
ball = Ball()

screen = Screen()
screen.setup(height=600, width=800)
screen.bgcolor("black")
screen.title("Pong game")
score = Score()

screen.listen()
screen.onkey(r_puddle.move_up, "Up", )
screen.onkey(r_puddle.move_down, "Down", )
screen.onkey(l_puddle.move_up, "w", )
screen.onkey(l_puddle.move_down, "s", )

game_on = True

starting_speed = 0.08
speed_increment = 0.9
sleep_t = starting_speed


while game_on:
    time.sleep(sleep_t)
    ball.move()
    if ball.xcor() < 340 and ball.distance(r_puddle) < 50:
        ball.bounce_off_paddle()
        sleep_t *= speed_increment
    elif -340 < ball.xcor() and ball.distance(l_puddle) < 50:
        ball.bounce_off_paddle()
        sleep_t *= speed_increment

    if ball.xcor() < -380:
        ball.reset_position()
        sleep_t = starting_speed
        score.r_point()
    elif ball.xcor() > 380:
        ball.reset_position()
        sleep_t = starting_speed
        score.l_point()


screen.exitonclick()
