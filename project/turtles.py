import turtle
import time
import random


WIDTH, HEIGHT = 500, 500
COLOR = ['red', 'blue', 'yellow', 'orange', 'brown', 'black', 'green', 'cyan', 'pink', 'purple']

def GetNumberOfRacer():
    racers = 0
    while True:
        racers = input("enter the number of racers (2-10): ")
        if racers.isdigit():
            racers = int (racers)
        else:
            print("input is not numeric .. Try Again! ")
            continue
        if 2 <= racers <=10:
            return racers
        else:
            print("Numbers is not in range 2-10. Try again ")

def race(colors):
    turtles = CreateTurtles(colors)
    while True:
        for racer in turtles:
            distance = random.randrange(1, 20)
            racer.forward(distance)
            
            x, y = racer.pos()
            if y >= HEIGHT // 2-10:
                return colors[turtles.index(racer)]


def CreateTurtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)
    for i , color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.left(90)
        racer.penup()
        racer.setpos( -WIDTH //2 + (i+1) * spacingx, -HEIGHT // 2 + 20)
        racer.pendown()
        turtles.append(racer)
    return turtles

def initTurtles():
    SCREEN = turtle.Screen()
    SCREEN.setup (WIDTH, HEIGHT)
    SCREEN.title ("Turtle race!")


racers = GetNumberOfRacer()
initTurtles()
random.shuffle(COLOR)
colors = COLOR[:racers]

winner = race(colors)
print("The winner is the turtle with color",winner)
time.sleep(5)