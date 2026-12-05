# Ukázka 3 – rekurzivní strom (hlavní ukázka hodiny)
# Každá větev je zase malý strom -> funkce volá sama sebe DVAKRÁT.
import turtle

t = turtle.Turtle()
t.speed(1)                  # pomalu, ať je vidět pořadí kreslení (pak dej 0)
t.left(90)                  # želva kouká nahoru
t.penup()
t.goto(0, -250)
t.pendown()


def strom(delka, hloubka):
    if hloubka == 0:        # základní případ: nic nekreslíme
        return
    t.forward(delka)        # kmen
    t.left(30)
    strom(delka * 0.7, hloubka - 1)     # levá větev = menší strom
    t.right(60)
    strom(delka * 0.7, hloubka - 1)     # pravá větev = menší strom
    t.left(30)              # vrátíme původní směr
    t.backward(delka)       # a vrátíme se dolů: želva končí tam, kde začala


# PREDIKCE: Kterou větev želva nakreslí jako první?
#           Kolik úseček nakreslí strom s hloubkou 3?
strom(120, 3)

# ZKOUMEJ: smaž (zakomentuj) řádek t.backward(delka). Co se stane a proč?
# UPRAV:   změň úhel, koeficient 0.7, hloubku 7 (a speed(0)).

turtle.done()
