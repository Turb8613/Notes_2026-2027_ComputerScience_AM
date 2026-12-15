import random
import turtle

screen = turtle.Screen()
r=turtle.Turtle()
i=0

while i in range(9):
    r.fd(random.randint(0,30))
    r.rt(random.randint(0,100))

screen.mainloop