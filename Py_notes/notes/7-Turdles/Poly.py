import turtle
import math
sides =1
screen = turtle.Screen()
t= turtle.Turtle()
t.speed(0)
t.pensize(2)
while sides != 0:
    color= input("what color do you want ")
    sides= input("How many sides do you want for the polygon ")
    
    t.color(str(color))
    deg = 360/int(sides)
    length = int(sides)

    if int(sides) < 3:
        print(f"There is no {sides} sided polygon") 
    else:
        t.begin_fill()
        for i in range (length):
            t.fd(40)
            t.lt(deg)
        t.end_fill()
    
        
        
screen.mainloop()