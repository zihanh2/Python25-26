from myFunctions import *
turtle.colormode(255)
turtle.bgcolor('black')
bob.speed(0)
bob.width(2)
turtle.tracer(0)
#1st Design
for times in range(30):
    r = randint(0, 148)
    g = randint(0, 148)
    b = randint(0, 148)
    c = (r, g, b)
    comet(c, times * 18 , 48)

home()
bob.width(2)
#2nd Design
for times in range(145):
    r = randint(120, 255)
    g = randint(120, 255)
    b = randint(120, 255)
    color= (r, g, b)
    polygon(3, times * 4, color)
    bob.left(132) 
#3rd Design
num = randint(20, 40)
for times in range(num):
    r = randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    x = randint(-300, 300)
    y = randint(-300, 300)
    color= (r, g, b)
    jump(x, y)
    mosaic(3, color, 5)