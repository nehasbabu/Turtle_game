from turtle import Turtle,Screen
import random
screen=Screen()
screen.setup(500,400)
name=screen.textinput("Make your bet","who will win the race?Enter a color : ")
colors=["red","orange","yellow","green","blue","purple"]
ypos=[-70,-40,-10,20,50,80]
tommy=[]
for i in range(5):
    tim = Turtle("turtle")
    tim.color(colors[i])
    tim.penup()
    tim.goto(-230,ypos[i])
    tommy.append(tim)
go=False
if name:
    go=True
while go:
    for i in tommy:
        i.forward(random.randint(0,10))
        if i.xcor()>230:#as tutle is about 20/20
            go = False
            if name==i.pencolor():
                print("You won.")
            else:
                print(f"You lose.And the winner is {i.pencolor()}")

# tim1=Turtle("turtle")
# tim2=Turtle("turtle")
# tim3=Turtle("turtle")
# tim4=Turtle("turtle")
# tim5 =Turtle("turtle")
# tim=[tim1,tim2,tim3,tim4,tim5]
# ypos=[-70,-40,-10,20,50,80]
# for i in range(5):
#     tim[i].color(colors[i])
#     tim[i].penup()
#     tim[i].goto(-230,ypos[i])

#
# tim2.penup()
# tim2.goto(-230,50)
# tim3.penup()
# tim3.goto(-230,-50)
# tim4.penup()
# tim4.goto(-230,100)
# tim5.penup()
# tim5.goto(-230,-100)
# def forward():
#     tim1.forward(50)
# def backward():
#     tim1.backward(50)
# def counter():
#     tim1.left(10)
# def clock():
#     tim1.right(10)
# def cleandr():
#     tim1.clear()
#     tim1.penup()
#     tim1.home()
#     tim1.pendown()
screen.listen()
# screen.onkey(forward,"w")
# screen.onkey(backward,"s")
# screen.onkey(counter,"a")
# screen.onkey(clock,"d")
# screen.onkey(cleandr,"c")
screen.exitonclick()