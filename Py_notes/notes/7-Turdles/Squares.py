#import
import turtle

#global var - objects
x=0
screen = turtle.Screen()
screen.bgcolor("grey")
#   class.constructor()
Bob = turtle.Turtle()
Bob.shape("turtle")
#functions
for i in range(4):
    Bob.forward(50)
    Bob.left(90)
    Bob.pencolor("purple")
    

for i in range(4):
    Bob.fd(50)
    Bob.rt(90)
    Bob.pencolor("red")
    
for i in range(4):
    Bob.back(50)
    Bob.rt(90)
    Bob.pencolor("blue")
    
for i in range(4):
    Bob.back(50)
    Bob.left(90)
    Bob.pencolor("green")
#mainloop
screen.mainloop()  #ALWAYS THE LAST LINE****
#will keep the windows open