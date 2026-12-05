# Řešení úlohy z 1. hodiny – řada zmenšujících se čtverců
import turtle

t = turtle.Turtle()
t.speed(0)


def ctverec(delka):
    for _ in range(4):
        t.forward(delka)
        t.left(90)


def ctverce(delka):
    if delka < 10:              # základní případ
        return
    ctverec(delka)
    t.forward(delka)            # posun na začátek dalšího čtverce
    ctverce(delka * 0.8)        # rekurzivní krok: menší čtverec


t.penup()
t.goto(-280, -50)
t.pendown()
ctverce(100)

turtle.done()
