from turtle import Turtle

class Puddle(Turtle):
    def __init__(self, x=None, y=None):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.color("white")
        self.shape("square")
        self.setheading(90)
        self.shapesize(stretch_len=5, stretch_wid=1)
        self.set_position(x, y)
        self.showturtle()

    def set_position(self, x, y):
        self.goto(x, y)

    def move_up(self):
        self.forward(20)

    def move_down(self):
        self.backward(20)