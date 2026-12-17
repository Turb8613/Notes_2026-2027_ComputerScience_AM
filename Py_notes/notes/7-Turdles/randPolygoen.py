import random
import turtle

screen = turtle.Screen()
screen.setup(width=1860, height=965)

max_x = screen.window_width() / 2
max_y = screen.window_height() / 2

def check_bounds():
    if abs(r.xcor()) > max_x or abs(r.ycor()) > max_y:
        r.penup()      # Optional: prevents drawing a line back to center
        r.goto(0, 0)
        r.pendown()    # Optional: resumes drawing

r=turtle.Turtle()
i=0
r.speed(0)
r.pensize(2)
r.shape("turtle")
while i in range(9):
    choice=["Red","Blue","Green","Orange","Purple","Blue"]
    r.fd(random.randint(0,50))
    r.rt(random.randint(0,300))
    r.color(random.choice(choice))
    check_bounds()
screen.mainloop