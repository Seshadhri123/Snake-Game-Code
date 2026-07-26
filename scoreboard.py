from turtle import Turtle



class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.scoreofsnake = 0
        self.hideturtle()
        self.penup()
        self.color("white")
        self.goto(-50, 280)
        self.write(f"Score: {self.scoreofsnake} ", False, align="left", font=("Arial", 12, "bold"))

    def scorechange(self):
        self.scoreofsnake += 1

    def gameover(self):
        self.goto(-50, 0)
        self.write("GAME OVER", font=("Arial", 12, "bold"))

    def scoremaintainer(self):
        self.clear()
        self.write(f"Score: { self.scoreofsnake } ", False, align="left", font=("Arial", 12, "bold"))
