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

 while True:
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
        escape_line.forward(25)
        
turtle.done()
    
