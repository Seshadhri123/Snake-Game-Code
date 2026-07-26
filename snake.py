from turtle import Turtle, Screen
startingposition = [(0, 0), (-20, 0), (-40, 0)]
move_distance = 20

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
    def create_snake(self):
        for position in startingposition:
            self.addsegment(position)

    def addsegment(self,position):
        tim = Turtle("square")
        tim.color("white")
        tim.penup()
        tim.goto(position)
        self.segments.append(tim)

    def extend(self):
        self.addsegment(self.segments[-1].position())
    def move(self):
        for segments1 in range(len(self.segments) - 1, 0, -1):
            new_xcor = self.segments[segments1 - 1].xcor()
            new_ycor = self.segments[segments1 - 1].ycor()
            self.segments[segments1].goto(new_xcor, new_ycor)
        self.segments[0].forward(move_distance)
    def up(self):
        if self.segments[0].heading() == 270:
            None
        else:
            self.segments[0].setheading(90)

    def down(self):
        if self.segments[0].heading() == 90:
            None
        else:
            self.segments[0].setheading(270)
    def left(self):
        if self.segments[0].heading() == 0:
            None
        else:
            self.segments[0].setheading(180)
    def right(self):
        if self.segments[0].heading() == 180:
            None
        else:
            self.segments[0].setheading(0)