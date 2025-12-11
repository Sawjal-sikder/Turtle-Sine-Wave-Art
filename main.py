import turtle, math

t = turtle.Turtle()
t.speed(0)
t.color("cyan")
screen = turtle.Screen()
screen.bgcolor("black")

for i in range(360):
    t.goto(math.sin(i/10)*100, i-180)
    t.dot(3)

turtle.done()