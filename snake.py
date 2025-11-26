from turtle import Turtle, Screen
from time import sleep
STARTING_POS = [(0,0),(-20,0),(-40,0)]

MOVING_DISTANCE = 20
UP = 90
LEFT = 180
RIGHT = 0
DOWN = 270
screen = Screen()
screen.tracer(0)
class Snake:

    def __init__(self):
        self.cubes = []
        self.create_snake()
        self.head = self.cubes[0]

    def create_snake(self):
        for num in range(0,3):
            cube = Turtle("square")
            cube.color("blue")
            cube.penup()
            cube.setpos(STARTING_POS[num])
            self.cubes.append(cube)

    def add_cube(self):
        cube = Turtle("square")
        cube.color("white")
        cube.penup()
        cube.setpos(self.cubes[-1].pos())
        self.cubes.append(cube)


    def move(self):

        for cube_num in range(len(self.cubes)- 1,0,-1):
            self.cubes[cube_num].goto(self.cubes[cube_num-1].pos())

        self.cubes[0].forward(MOVING_DISTANCE)


    def up(self):
        if self.head.heading() != DOWN:
            self.cubes[0].setheading(UP)
    def down(self):
        if self.head.heading() != UP:
            self.cubes[0].setheading(DOWN)
    def left(self):
        if self.head.heading() != RIGHT:
            self.cubes[0].setheading(LEFT)
    def right(self):
        if self.head.heading() != LEFT:
            self.cubes[0].setheading(RIGHT)


    def controls(self,screen_object):
        screen_object.listen()
        screen_object.onkey(self.up,"w")
        screen_object.onkey(self.down, "s")
        screen_object.onkey(self.left, "a")
        screen_object.onkey(self.right, "d")

    def stop(self):
        global MOVING_DISTANCE
        MOVING_DISTANCE = 0

    def reset(self):
        for e in self.cubes:
            e.setpos(500,500)
        self.cubes.clear()
        self.create_snake()
        self.head = self.cubes[0]
        self.move()

















