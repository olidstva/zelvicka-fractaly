import sys
from pathlib import Path
import turtle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zelva import Zelva, ZelvaChyba, _BARVY, pozadi  # noqa: E402

turtle.tracer(0)
z = Zelva()
ppcm = turtle.getcanvas().winfo_fpixels("1c")
print(f"px na cm (Tk): {ppcm:.3f}")

ok = 0


def check(podminka, popis):
    global ok
    assert podminka, popis
    ok += 1
    print("OK  ", popis)


def chyba(fn, *a, obsahuje=""):
    try:
        fn(*a)
    except ZelvaChyba as e:
        print("     hláška:", e)
        assert obsahuje in str(e), (obsahuje, str(e))
        return True
    return False


check(z.smer() == 0, "výchozí směr 0° = nahoru")
z.dopredu(5)
check(z.pozice() == (0.0, 5.0), f"dopredu(5) -> pozice {z.pozice()} cm")
check(abs(z.position()[1] - 5 * ppcm) < 1e-6, "5 cm = 5 × px_na_cm pixelů")
z.vpravo(90)
check(z.smer() == 90, "vpravo(90) -> směr 90° (doprava, jako ve Scratchi)")
z.dopredu(2.5)
check(z.pozice() == (2.5, 5.0), f"po vpravo(90), dopredu(2.5) -> {z.pozice()}")
z.domu()
check(z.pozice() == (0.0, 0.0) and z.smer() == 0, "domu()")

# čtverec se vrátí do výchozího bodu
for _ in range(4):
    z.dopředu(3)          # varianta s háčky
    z.vpravo(90)
check(z.pozice() == (0.0, 0.0) and z.smer() == 0, "čtverec 3 cm se uzavře (dopředu s háčkem)")

for slovo, uhel in [("doprava", 90), ("dolů", 180), ("Západ", 270), ("nahoru", 0)]:
    z.natoč_se(slovo)
    check(z.smer() == uhel, f"natoč_se('{slovo}') -> {uhel}°")

z.jdi_na(-2, 3)
check(z.pozice() == (-2.0, 3.0), "jdi_na(-2, 3)")
check(z.vzdalenost_k(1, -1) == 5.0, "vzdalenost_k: trojúhelník 3-4-5 cm")

# barvy: všechny české názvy musí Tk znát
for cesky in _BARVY:
    z.barva(cesky)
check(True, f"všech {len(_BARVY)} českých barev Tk přijalo")
z.barva("Světle Modrá")
check(z.pencolor() == "light sky blue", "barva s háčky a velkými písmeny")
z.barva((255, 128, 0))
check(z.pencolor() == (255.0, 128.0, 0.0), "RGB 0–255")
z.barva("červená", "žlutá")
check(z.fillcolor() == "yellow", "barva pera i výplně")
pozadi("bílá")

z.tloustka(2)
check(abs(z.pensize() - 2 * ppcm / 10) < 1e-6, f"tloustka(2 mm) = {z.pensize():.2f} px")

z.rychlost("nejrychleji")
check(z.speed() == 0, "rychlost('nejrychleji')")

# chybové hlášky
check(chyba(z.dopredu, "10", obsahuje="bez uvozovek"), "text místo čísla")
check(chyba(z.dopredu, 2, 5, obsahuje="dopredu(2.5)"), "desetinná čárka dopredu(2,5)")
check(chyba(z.vlevo, 1, 5, obsahuje="vlevo(1.5)"), "desetinná čárka vlevo(1,5)")
check(chyba(z.jdi_na, 1, 5, 3, obsahuje="tečkou"), "desetinná čárka v jdi_na")
check(chyba(z.radians, obsahuje="stupních"), "radiány nejdou zapnout")
check(chyba(z.barva, "fialovozelená", obsahuje="neznám"), "neznámá barva")
check(chyba(z.natoc_se, "šikmo", obsahuje="neznám"), "neznámý směr")
check(chyba(z.rychlost, "turbo", obsahuje="neznám"), "neznámá rychlost")

# milimetry
z2 = Zelva(jednotka="mm")
z2.dopredu(10)
check(abs(z2.position()[1] - ppcm) < 1e-6, "Zelva(jednotka='mm'): 10 mm = 1 cm")

# kalibrace
z.nastav_měřítko(40)
z.domu()
z.dopredu(1)
check(abs(z.position()[1] - 40) < 1e-6, "nastav_měřítko(40 px/cm)")

# kompas=False: klasická orientace originálu
turtle.Screen().clearscreen()
z3 = Zelva(kompas=False)
check(z3.smer() == 0 and turtle.Screen().mode() == "standard", "kompas=False -> klasický režim")
z3.natoc_se("nahoru")
check(z3.smer() == 90, "natoc_se('nahoru') funguje i v klasickém režimu (90°)")

# dědičnost: anglické příkazy fungují dál
check(isinstance(z3, turtle.Turtle) and callable(z3.forward), "Zelva je turtle.Turtle")
print(f"\nVšech {ok} kontrol prošlo.")
