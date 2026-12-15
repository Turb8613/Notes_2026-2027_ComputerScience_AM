import turtle
import math
sides =1
screen = turtle.Screen()
t= turtle.Turtle()

while sides != 0:
    sides= input("How many sides do you want for the polygon ")
    
    deg = 360/int(sides)
    length = int(sides)

    if int(sides) < 3:
        print(f"There is no {sides} sided polygon") 
    else:
        for i in range (length):
            t.fd(40)
            t.lt(deg)
    
    
        
        
screen.mainloop()