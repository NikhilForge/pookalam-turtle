import turtle
import math
import random

# --- Setup Screen ---
turtle.speed(0)
turtle.tracer(0, 0)   
turtle.home()

# --- Functions ---
def circ(cl,r): 
    turtle.begin_fill()
    turtle.fillcolor(cl)
    turtle.pen(pencolor=cl,pensize="1")
    turtle.pu()
    turtle.rt(90)
    turtle.fd(r)
    turtle.left(90)
    turtle.down()
    turtle.circle(r)
    turtle.end_fill()
    turtle.pu()
    turtle.home()
    turtle.down()

def square(size):
    for i in range(4):
        turtle.fd(size)
        turtle.lt(90)

def big_flower(shade):
    for i in range(13):
        turtle.up()
        turtle.goto(0,0)
        turtle.down()
        turtle.fillcolor(shade)
        turtle.pencolor(shade)
        turtle.begin_fill()
        turtle.circle(305,70)
        turtle.left(110)
        turtle.circle(305,70)
        turtle.end_fill()
        turtle.right(1)

def draw_square(square,lll,cll):
    for i in range(0,2):
        square.begin_fill()
        square.fillcolor(cll)
        square.forward(lll)
        square.right(30)
        square.forward(lll)
        square.right(150)
        square.end_fill()

def draw_flower(coll,sizz):
	window = turtle.Screen()
	window.bgcolor("white")
	hello = turtle.Turtle()
	hello.speed(0)
	hello.hideturtle()
	hello.shape("triangle")
	hello.color(coll)
	for i in range(36):
		draw_square(hello,sizz,coll)
		hello.right(10)

def petal(t, r, angle):
    for i in range(2):
        t.circle(r,angle)
        t.left(180-angle)

def flower(t, n, r, angle):
    for i in range(n):
        petal(t, r, angle)
        t.left(360.0/n)

# --- Drawing Pookalam ---
turtle.pen(pencolor="#EA101B",pensize="1")
circ("#770E13",400)
circ("#E67B47",390)
circ("#ECE19F",380)

turtle.begin_fill()
turtle.pen(pencolor="red",pensize="1")
turtle.fillcolor("red")
for k in range(40):
    square(270)
    turtle.rt(10)
turtle.end_fill()

circ("orange",350)
big_flower("#383629")
turtle.right(60)
big_flower("#E80752")
turtle.right(60)
big_flower("#30F100")
circ("red",280)

t = turtle.Turtle()
t.speed(0)

turtle.begin_fill()
turtle.pen(pencolor="#ECE19F",pensize="1")
turtle.fillcolor("#ECE19F")
for k in range(12):
    square(197)
    turtle.rt(30)  
turtle.end_fill()

turtle.pen(pencolor="#FFD504",pensize="1")
t.begin_fill()
t.fillcolor("#FFD504")
for k in range(12):
    for i in range(6):
        t.forward(140)
        t.right(60) 
    t.rt(30)
t.end_fill()

circ("#F4E389",250)
draw_flower("orange",129)
circ("#E67B47",220)
circ("#2E7644",210)

turtle.begin_fill()
turtle.pen(pencolor="orange",pensize="1")
turtle.fillcolor("orange")
for k in range(40):
    square(148)
    turtle.rt(10)
turtle.end_fill()

circ("#F4E389",160)

turtle.begin_fill()
turtle.pen(pencolor="red",pensize="1")
turtle.fillcolor("red")
for k in range(9):
    for i in range(6):
        turtle.forward(100)  
        turtle.right(60)  
    turtle.rt(40)
turtle.end_fill()

circ("#C8520A",172)
circ("#E84B0E",162)
circ("#E67B47",152)
circ("orange",142)

# Flower layers
turtle.begin_fill()
turtle.fillcolor("#383629")
flower(turtle, 9, 140.0, 60.0)
turtle.end_fill()
turtle.lt(30)

turtle.begin_fill()
turtle.fillcolor("#EFE19A")
flower(turtle, 9, 140.0, 60.0)
turtle.end_fill()
turtle.lt(30)

turtle.begin_fill()
turtle.fillcolor("#98EB09")
flower(turtle, 9, 140.0, 60.0)
turtle.end_fill()
turtle.lt(30)

# Small alternating squares
for k in range(6):
    turtle.begin_fill()
    if k%2==0:
        turtle.fillcolor("yellow")
        turtle.pencolor("yellow")
    else:
        turtle.fillcolor("orange")
        turtle.pencolor("orange")
    square(40)
    turtle.rt(60)
    turtle.end_fill()

# Update the screen once at the end (fast drawing)
turtle.update()
turtle.exitonclick()
