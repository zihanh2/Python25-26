import turtle
bob = turtle.Turtle()
from random import randint
#comet
def comet(c, distance, angle):
  bob.color(c)
  for times in range(10):
    bob.pensize(times / 2)
    bob.forward(distance)
    bob.left(angle)


#jump
def jump(x,y):
    bob.penup()
    bob.goto(x,y)
    bob.pendown()

#polygon
def polygon(sides, dist, color):
  bob.color(color)
  angle = 360/sides
  for times in range(sides):        
    bob.forward(dist)
    bob.left(angle)

#home
def home():
  bob.penup()
  bob.home()
  bob.pendown()
  
#mosaic
def mosaic(amount, color, dist):
  for times in range(amount + 9):
    polygon(3, dist * times, color)
    bob.left(132)