from turtle import *

reset()
speed(0)
color("red")
def vieleck(anzahl_ecken, groesse, umdrehungen):
    for i in range(umdrehungen):
        left(360 / umdrehungen)
        zaehler = 0
        while zaehler < anzahl_ecken:
            forward(groesse)
            left(360 / anzahl_ecken)
            zaehler = zaehler + 1
def stern (anzahl):
    for i in range (50):
        forward(100)
        left(170)
#Hier Werte verändern
vieleck(8, 20, 8)
penup()
forward(200)
pendown()
stern(1)
penup()
forward(50)
left(50)
#Sprossachse
pendown()
color("green")
pensize(4)
forward(100)
right(90)
#Anfang boden
begin_fill()
for i in range(4):
    forward(1000)
    left(90)
fillcolor("green")
left(180)
for i in range(4):
    forward(500)
    right(90)
end_fill()
exitonclick()