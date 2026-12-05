# Ukázka pro děti: domeček, sluníčko a nápis – vše v centimetrech a stupních
from zelva import Zelva, hotovo, okno, pozadi

okno(24, 18, "Domeček")
pozadi("světle modrá")

z = Zelva()
z.rychlost("rychle")

# stěny: čtverec 6 × 6 cm
z.zvedni_pero()
z.jdi_na(-3, -6)
z.poloz_pero()
z.tloustka(1)                   # 1 mm
z.barva("hnědá", "béžová")
z.zacni_vyplnovat()
for _ in range(4):
    z.dopredu(6)                # želva na začátku kouká nahoru
    z.vpravo(90)
z.skonci_vyplnovat()

# střecha: rovnostranný trojúhelník
z.dopredu(6)
z.vpravo(30)
z.barva("vínová", "červená")
z.zacni_vyplnovat()
for _ in range(3):
    z.dopredu(6)
    z.vpravo(120)
z.skonci_vyplnovat()

# sluníčko
z.zvedni_pero()
z.jdi_na(7, 5)
z.tecka(3, "žlutá")

# nápis
z.jdi_na(-4, -8)
z.barva("tmavě modrá")
z.napis("Můj domeček", 18)

z.schovej()
hotovo()
