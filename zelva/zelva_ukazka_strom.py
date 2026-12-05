# Ukázka pro děti: rekurzivní strom s českou želvou (délky v cm)
from zelva import Zelva, hotovo, okno

okno(24, 20, "Rekurzivní strom")

z = Zelva()                     # želva kouká nahoru, není třeba ji natáčet
z.rychlost("nejrychleji")
z.zvedni_pero()
z.jdi_na(0, -8)
z.poloz_pero()


def strom(delka, hloubka):
    if hloubka == 0:            # základní případ: nic nekreslíme
        return
    z.tloustka(hloubka * 0.5)   # tloušťka v mm: dole tlustší
    z.barva("hnědá" if hloubka > 2 else "zelená")
    z.dopredu(delka)
    z.vlevo(30)
    strom(delka * 0.7, hloubka - 1)
    z.vpravo(60)
    strom(delka * 0.7, hloubka - 1)
    z.vlevo(30)
    z.zvedni_pero()             # zpátky bez kreslení, ať nepřetřeme kmen
    z.dozadu(delka)
    z.poloz_pero()


strom(5, 7)                     # kmen 5 cm, hloubka 7
z.schovej()
hotovo()
