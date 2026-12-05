# Ukázka 2 – rekurzivní spirála (první rekurzivní kresba)
import turtle

t = turtle.Turtle()
t.speed(0)


def spirala(delka):
    if delka < 5:           # základní případ: úsečka je moc krátká, končíme
        return
    t.forward(delka)
    t.left(90)
    spirala(delka - 5)      # rekurzivní krok: stejná úloha, kratší úsečka


spirala(200)

# ZKOUMEJ (Investigate):
#   - Změň úhel 90 na 91, 60 nebo 120. Co se stane?
#   - Změň "delka - 5" na "delka * 0.95". Proč se teď spirála stáčí jinak?
#   - Co se stane, když smažeš řádek s podmínkou? Kdy program skončí?
# OTÁZKA: Šla by spirála nakreslit i cyklem while? Jak?

turtle.done()
