from turtle import Screen
from time import sleep
from snake import Snake
from food import Food
from scoreboard import Scoreboard
DISPLAY_BOARDER = 290

screen = Screen()
screen.setup(600,600)
screen.bgcolor("black")
screen.title("My snake game!")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard(0)

gameon = True


while gameon:
    screen.listen()
    screen.update()
    sleep(0.1)
    ####
    snake.move()
    snake.controls(screen)
    ####
    #Check if che food is eaten

    if snake.head.distance(food.pos()) < 20:
        food.refresh()
        snake.add_cube()
        scoreboard.score += 1
        scoreboard.refresh()

    #Detect a collision with wall

    if snake.head.xcor() > DISPLAY_BOARDER or snake.head.xcor() < -DISPLAY_BOARDER or snake.head.ycor() > DISPLAY_BOARDER or snake.head.ycor() < -DISPLAY_BOARDER:
        scoreboard.reset()
        snake.reset()

    #Detect a collision with the tail

    for cube in snake.cubes[2:len(snake.cubes)]:
        if snake.head.distance(cube) < 3:
            scoreboard.reset()
            snake.reset()


screen.exitonclick()
