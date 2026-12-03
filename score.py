from turtle import Turtle
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.Lscore = 0
        self.Rscore = 0
        self.penup()
        self.color("white")
        self.hideturtle()
        self.goto(0,250)
        self.pendown()
    def write_Score(self):
        self.write(f"{self.Lscore}  :  {self.Rscore}",align="center",font=("Arial",24,"bold"))
    def incL_score(self):
        self.Lscore+=1
        self.clear()
        self.write_Score()
    def incR_score(self):
        self.Rscore+=1
        self.clear()
        self.write_Score()


