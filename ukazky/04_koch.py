# Ukázka 4 – Kochova křivka a Kochova vločka (řešení úlohy "Vytvoř")
# Pravidlo: úsečku rozděl na třetiny a prostřední třetinu nahraď
# dvěma stranami rovnostranného trojúhelníku. Každou ze 4 nových
# úseček pak zpracuj stejným pravidlem.
import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()


def koch(delka, hloubka):
    if hloubka == 0:            # základní případ: obyčejná rovná čára
        t.forward(delka)
        return
    tretina = delka / 3
    koch(tretina, hloubka - 1)
    t.left(60)
    koch(tretina, hloubka - 1)
    t.right(120)
    koch(tretina, hloubka - 1)
    t.left(60)
    koch(tretina, hloubka - 1)


def vlocka(delka, hloubka):
    for _ in range(3):          # tři Kochovy křivky do trojúhelníku
        koch(delka, hloubka)
        t.right(120)


t.penup()
t.goto(-150, 90)
t.pendown()
vlocka(300, 3)

# ZKOUMEJ: hloubka 0, 1, 2, 3, 4 – kolik úseček má jedna křivka? (1, 4, 16, ...)

turtle.done()
