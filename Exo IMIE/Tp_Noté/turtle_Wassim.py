import turtle

tr1_a = 100
def triangle1(a):
    for _ in range(3):
        turtle.forward(a)
        turtle.left(120)

def triangle2(a):
    turtle.penup()
    turtle.backward(a)  
    turtle.pendown()
    for _ in range(3):
        turtle.forward(a)
        turtle.right(120)

def triangle3(a, angle):
    turtle.setheading(angle)
    for _ in range(3):
        turtle.forward(a)
        turtle.left(120)

carre_a = 100
def carre(a):
    for _ in range(4):
        turtle.forward(a)
        turtle.right(90)

def ligne_de_carre(a, n):
    for _ in range(n):
        carre(a)
        turtle.penup()
        turtle.forward(a + 10)  
        turtle.pendown()

def carre_croissants(a, n):
    s = a / 4
    for _ in range(n):
        carre(a)
        turtle.penup()
        turtle.forward(a + s)
        turtle.pendown()
        a *= 1.25
        s *= 1.25

def triangle_fill(a):
    turtle.fillcolor('orange')
    turtle.pendown()
    turtle.begin_fill()
    for _ in range(3):
        turtle.forward(a)
        turtle.left(120)
    turtle.end_fill()

def triangle_inv(a):
    turtle.fillcolor('orange')
    turtle.pendown()
    turtle.begin_fill()
    for _ in range(3):
        turtle.forward(a)
        turtle.right(120)
    turtle.end_fill()

def carre_fill(a):
    turtle.fillcolor('orange')
    turtle.pendown()
    turtle.begin_fill()
    for _ in range(4):
        turtle.forward(a)
        turtle.right(90)
    turtle.end_fill()

def figures_pleines(n, a):
    turtle.pensize(3)
    turtle.pencolor('purple')

    for _ in range(n):
        triangle_inv(a)  
        turtle.penup()
        turtle.forward(a)  
        turtle.pendown()
        carre_fill(a)  
        turtle.penup()
        turtle.forward(a)  
        turtle.setheading(0)  
        turtle.pendown()

def rayons(n, d):
    angle = 360 / n
    turtle.pensize(1)  
    for _ in range(n):
        turtle.forward(d)
        turtle.backward(d)
        turtle.right(angle)

turtle.speed(8)
turtle.setup(width=1200, height=1000)  

turtle.penup()
turtle.goto(-200, 0)  
turtle.pendown()
triangle1(tr1_a)  

turtle.penup()
turtle.goto(-100, 0)  
turtle.pendown()
triangle2(tr1_a)  

turtle.penup()
turtle.goto(0, 0) 
turtle.pendown()
triangle3(tr1_a, 30)  

turtle.penup()
turtle.goto(-200, -100)  
turtle.setheading(0)  
turtle.pendown()
carre(carre_a)

turtle.penup()
turtle.goto(-200, -200)  
turtle.pendown()

for _ in range(5):
    carre(50)
    turtle.penup()
    turtle.forward(60)  
    turtle.pendown()

turtle.penup()
turtle.goto(-200, -300)  
turtle.setheading(0)  
turtle.pendown()

carre_croissants(50, 5)

turtle.penup()
turtle.goto(-300, 300)  
turtle.setheading(0)
turtle.pendown()
figures_pleines(4, 40)

turtle.penup()
turtle.goto(250, 300) 
turtle.setheading(0)
turtle.pendown()
turtle.pencolor("black")
rayons(18, 60)

def polygone(a, n):
    angle = 360 / n  
    for _ in range(n):
        turtle.forward(a)  
        turtle.right(angle)  

def etoile(a, n):
    angle = 360 / n  
    for _ in range(n):
        turtle.forward(a)  
        turtle.right(angle * 2)  
        turtle.forward(a)  
        turtle.left(angle)  

turtle.speed(8)
turtle.setup(width=1200, height=1000)

turtle.penup()
turtle.goto(-200, 200)
turtle.pendown()
polygone(50, 6)

turtle.penup()
turtle.goto(200, 200)
turtle.pendown()
etoile(50, 5)

turtle.exitonclick()
