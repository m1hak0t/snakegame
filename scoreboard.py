from turtle import Turtle
class Scoreboard(Turtle):

    def __init__(self,score):
        super().__init__()
        self.highscore = int(open(r"data").read())
        self.hideturtle()
        self.pencolor("white")
        self.penup()
        self.goto(0,250)
        self.pendown()
        self.score = score
        self.refresh()

    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
            with open(r"..\..\data", mode="w") as file:
                file.write(f"{self.highscore}")

        self.score = 0
        self.refresh()



    def refresh(self):
        self.clear()
        self.write(f"Score : {self.score} Highscore: {self.highscore}",False,align="center",font=('Arial',20,"normal"))


    def gameover(self):
        self.penup()
        self.goto(0, 0)
        self.pendown()
        self.write("Game over!", False, align="center", font=('Arial', 20, "normal"))
