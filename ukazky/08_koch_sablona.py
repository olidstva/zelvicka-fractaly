# PRACOVNÍ LIST – úloha "Vytvoř": Kochova křivka
# Pravidlo: úsečku rozděl na třetiny a prostřední třetinu nahraď
# dvěma stranami rovnostranného trojúhelníku (hrot míří nahoru).
#
#   hloubka 0:  __________
#
#   hloubka 1:  ___/\___
#
# Nápověda: želva se při hloubce 1 otáčí postupně o 60° vlevo,
#           120° vpravo a 60° vlevo.
import turtle

t = turtle.Turtle()
t.speed(0)


def koch(delka, hloubka):
    # TODO 1: základní případ – při hloubce 0 nakresli rovnou čáru a skonči
    # TODO 2: rekurzivní krok – čtyřikrát zavolej koch() na třetinu délky
    #         a o jedna menší hloubku, mezi voláními otáčej želvu
    pass


t.penup()
t.goto(-200, 0)
t.pendown()
koch(400, 3)

# BONUS: napiš funkci vlocka(delka, hloubka), která složí tři Kochovy
#        křivky do trojúhelníku (mezi nimi se otoč o 120° vpravo).

turtle.done()
