from turtle import Turtle
import random

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("circle")
        self.color("white")
        self.goto(0, 0)
        self.setheading(random.randint(-60, 60))

    def move(self):
        if -280 < self.ycor() < 280:
            self.forward(10)
        else:
            self.setheading(360 - self.heading())
            self.forward(10)

    def bounce_off_paddle(self):
        self.setheading(180 - self.heading())
        self.forward(10)

    def reset_position(self):
        x = self.xcor()
        self.hideturtle()
        self.goto(0, 0)
        self.showturtle()
        if x > 0:
            self.setheading(random.randint(120, 240))
        else:
            self.setheading(random.randint(-60, 60))
