# Ukázka 6 – "živý" strom s náhodou a barvami (bonus pro rychlejší žáky)
import random
import turtle

t = turtle.Turtle()
t.hideturtle()
turtle.tracer(0)            # kreslí se bez animace, ukáže se najednou
t.left(90)
t.penup()
t.goto(0, -280)
t.pendown()


def strom(delka, hloubka):
    if hloubka == 0:
        return
    t.pensize(hloubka)                       # tlusté dole, tenké nahoře
    t.color("saddlebrown" if hloubka > 3 else "forestgreen")
    t.forward(delka)
    uhel_l = random.randint(15, 40)
    uhel_p = random.randint(15, 40)
    t.left(uhel_l)
    strom(delka * random.uniform(0.65, 0.8), hloubka - 1)
    t.right(uhel_l + uhel_p)
    strom(delka * random.uniform(0.65, 0.8), hloubka - 1)
    t.left(uhel_p)
    # Návrat se zvednutým perem: větve mezitím změnily barvu i tloušťku pera,
    # takže bychom jinak přes hnědý kmen přetáhli tenkou zelenou čáru.
    t.penup()
    t.backward(delka)
    t.pendown()


strom(110, 9)
turtle.update()
turtle.done()
