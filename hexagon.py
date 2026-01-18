import turtle
import colorsys

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

h = 0.0  # hue value

while True:
    color = colorsys.hsv_to_rgb(h, 1, 1)
    t.pencolor(color)

    for _ in range(6):  # hexagon
        t.forward(100)
        t.left(60)

    t.left(5)  # slight rotation each loop
    h += 0.01
    if h > 1:
        h = 0
