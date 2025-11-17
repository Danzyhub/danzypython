import turtle
import time

screen = turtle.Screen()
screen.setup(width=900,height=900)
screen.bgcolor("black")

pen = turtle.Turtle()
pen.speed(0)
pen.color("#ff5733")
pen.hideturtle()

pen.penup()
pen.goto(0,-150)
pen.pendown()

pen.begin_fill()
pen.left(140)
pen.forward(150)
pen.circle(-80,200)
pen.left(120)
pen.circle(-80,200)
pen.forward(150)
pen.end_fill()


writer = turtle.Turtle()
writer.hideturtle()
writer.color("white")
writer.penup()
writer.goto(0,-20)

message="I LOVE YOU"


for i in range(len(message)):
    writer.clear()
    writer.write(message[:i+1],align="center",
font=("Arial",32,"bold"))
    time.sleep(0.8)
    

turtle.done()
