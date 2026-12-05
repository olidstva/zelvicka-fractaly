# Ukázka 5 – Sierpińského trojúhelník (úloha pro rychlejší žáky)
# Trojúhelník = tři poloviční trojúhelníky v rozích.
import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()


def trojuhelnik(delka):
    for _ in range(3):
        t.forward(delka)
        t.left(120)


def sierpinski(delka, hloubka):
    if hloubka == 0:                    # základní případ: obyčejný trojúhelník
        trojuhelnik(delka)
        return
    polovina = delka / 2
    sierpinski(polovina, hloubka - 1)   # levý dolní
    t.forward(polovina)
    sierpinski(polovina, hloubka - 1)   # pravý dolní
    t.backward(polovina)
    t.left(60)
    t.forward(polovina)
    t.right(60)
    sierpinski(polovina, hloubka - 1)   # horní
    t.left(60)                          # návrat do výchozího rohu a směru
    t.backward(polovina)
    t.right(60)


t.penup()
t.goto(-200, -170)
t.pendown()
sierpinski(400, 4)

turtle.done()
