import turtle

screen = turtle.Screen()
t = turtle.Turtle()
t.speed(0)
t.pensize(30)
for i in range(360):
    t.fd(4)
    t.rt(1)
    
screen.mainloop()
