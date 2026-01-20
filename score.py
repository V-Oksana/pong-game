from turtle import Turtle

FONT = ("Courier", 20, "normal")

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.l_score = 0
        self.r_score = 0

        self.penup()
        self.hideturtle()
        self.goto(0, 275)
        self.color("white")
        self.write(f"{self.l_score} | {self.r_score}", move=False, align="center", font=FONT)

    def update_score(self):
        self.clear()
        self.write(f"{self.l_score} | {self.r_score}", move=False, align="center", font=FONT)


    def l_point(self):
        self.l_score += 1
        self.update_score()


    def r_point(self):
        self.r_score += 1
        self.update_score()
