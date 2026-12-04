#JR maze generator final project thingamajiggy

import turtle
import random

escape_line = turtle.Turtle()
escape_line.hideturtle()
escape_line.left(90)
escape_line.forward(500)
escape_line.right(90)
escape_line.forward(240)
escape_line.right(90)
escape_line.forward(25)

box_turtle = turtle.Turtle()
box_turtle.hideturtle()
box_turtle.forward(500)
box_turtle.left(90)
box_turtle.forward(500)
box_turtle.left(90)
box_turtle.forward(240)

escape_line.speed("fastest")

# 0 = Right, 180 = Left, 270 = Down (90 = Up is excluded)
allowed_directions = [0, 180, 270]

for _ in range(100):
    escape_line.setheading(random.choice(allowed_directions))
    escape_line.forward(30)

'''while True:
    if random.randint(1,3) == 1:
        escape_line.right(90)
        escape_line.forward(25)
        escape_line.forward(25)
    elif random.randint(1,3) == 2:
        escape_line.right(90)
        escape_line.forward(25)
        escape_line.left(90)
        escape_line.forward(25)
    elif random.randint(1,3) == 3:
        escape_line.right(90)
        escape_line.forward(25)
        escape_line.right(90)
        escape_line.forward(25)'''
        
turtle.done()
    
