from turtle import Screen
from snake import Snake
import time
from food import Food
from scoreboard import Scoreboard


screen = Screen()
screen.setup(width = 600, height = 600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)
#Simple version
#tim = Turtle("square")
#tim.color("white")
#tim.goto(-20,0)

#tim1 = Turtle()
#tim1.shape("square")
#tim1.color("white")
#tim1.goto(0,0)

#tim2 = Turtle()
#tim2.shape("square")
#tim2.color("white")
#tim2.goto(20,0)


#STEP NUMBER 1 : CREATE THE SNAKE


snake = Snake()
food = Food()
score = Scoreboard()

screen.listen()
screen.onkey(snake.up ,"Up")
screen.onkey(snake.down ,"Down")
screen.onkey(snake.left ,"Left")
screen.onkey(snake.right ,"Right")

#STEP NUMBER 2 : MOVE THE SNAKE

is_game_on = True
while is_game_on:
    screen.update()
    time.sleep(0.1)

    snake.move()

    #Detect collision with snake
    if snake.segments[0].distance(food) < 15:
        food.jump()
        score.scorechange()
        score.scoremaintainer()
        snake.extend()

    # Detect collision with wall

    if snake.segments[0].xcor() > 295 or snake.segments[0].xcor() < -295 or snake.segments[0].ycor() > 295 or snake.segments[0].ycor() <-295:
        score.gameover()
        is_game_on = False

    # Detect collision with tail
    for segment in snake.segments[1:]:
        if snake.segments[0].distance(segment) < 10:
            is_game_on = False
            score.gameover()




screen.exitonclick()