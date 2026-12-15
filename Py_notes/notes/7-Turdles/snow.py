import turtle
import random as r

screen = turtle.Screen()
screen.bgcolor("sky blue")


t= turtle.Turtle()
t.speed(0)


snowflake=[]
for i in range(100):
    flake = turtle.Turtle()
    flake.shape("turtle")
    flake.speed(0)
    flake.color("snow4")
    flake.teleport(r.randint(-1080,1080),r.randint(-512,512))
    flake.shapesize(r.randint(1,3))
    snowflake.append(flake)

while(True):
    for s in snowflake:
        x,y = s.pos()
        newX,newY = x,y-5
        s.teleport(newX,newY)
        if snowflake.newY <=-512:
            snowflake(x,512)




screen.mainloop() 
