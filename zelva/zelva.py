"""
zelva.py – česká želví grafika pro děti, postavená na standardním modulu turtle.

Třída Zelva dědí z turtle.Turtle, takže umí všechno, co originál, a navíc:

  * české příkazy (fungují s háčky i bez: dopredu i dopředu),
  * délky v centimetrech (nebo milimetrech) místo pixelů,
  * úhly vždy ve stupních – radiány nejdou zapnout,
  * směr jako na kompasu a ve Scratchi: 0° = nahoru, 90° = doprava,
  * české názvy barev a barvy RGB v rozsahu 0–255,
  * srozumitelné české chybové hlášky (třeba při desetinné čárce).

Příklad:

    from zelva import Zelva, hotovo

    z = Zelva()
    for _ in range(4):
        z.dopredu(5)        # 5 cm
        z.vpravo(90)        # 90 stupňů
    hotovo()

Anglické příkazy originálu (forward, left, goto, ...) fungují dál, ale počítají
v pixelech. Pro děti používejte jen české příkazy.
"""

import functools
import turtle
import unicodedata

__all__ = ["Zelva", "ZelvaChyba", "okno", "pozadi", "hotovo"]

_PX_NA_CM_ZALOHA = 96 / 2.54          # běžné rozlišení 96 DPI

_BARVY_CESKY = {
    "černá": "black",
    "bílá": "white",
    "červená": "red",
    "zelená": "green",
    "modrá": "blue",
    "žlutá": "yellow",
    "oranžová": "orange",
    "fialová": "purple",
    "růžová": "hot pink",
    "hnědá": "saddle brown",
    "šedá": "gray",
    "světle modrá": "light sky blue",
    "tmavě modrá": "navy",
    "světle zelená": "light green",
    "tmavě zelená": "dark green",
    "tyrkysová": "turquoise",
    "zlatá": "gold",
    "béžová": "beige",
    "vínová": "dark red",
    "olivová": "olive drab",
}

_RYCHLOSTI = {
    "nejrychleji": 0,
    "rychle": 10,
    "normalne": 6,
    "pomalu": 3,
    "nejpomaleji": 1,
}

_SMERY = {
    "nahoru": 0, "sever": 0,
    "doprava": 90, "vychod": 90,
    "dolu": 180, "jih": 180,
    "doleva": 270, "zapad": 270,
}

_JEDNOTKY = {"cm": 1.0, "mm": 0.1, "px": None}


class ZelvaChyba(Exception):
    """Chyba s vysvětlením v češtině."""


def _bez_hacku(text):
    """'Světle Modrá' -> 'svetle modra'"""
    rozlozeny = unicodedata.normalize("NFD", str(text))
    bez = "".join(z for z in rozlozeny if unicodedata.category(z) != "Mn")
    return " ".join(bez.lower().replace("_", " ").replace("-", " ").split())


_BARVY = {_bez_hacku(k): v for k, v in _BARVY_CESKY.items()}


def _cislo(hodnota, prikaz, co="číslo"):
    """Ověří, že dítě poslalo číslo, a vrátí ho jako float."""
    if isinstance(hodnota, bool) or not isinstance(hodnota, (int, float)):
        if isinstance(hodnota, str):
            raise ZelvaChyba(
                f"Příkaz {prikaz} potřebuje {co}, ale dostal text '{hodnota}'. "
                f"Napiš číslo bez uvozovek, třeba {prikaz}(10)."
            )
        raise ZelvaChyba(f"Příkaz {prikaz} potřebuje {co}, ale dostal {hodnota!r}.")
    return float(hodnota)


def _hlida_carku(pocet):
    """Pozná desetinnou čárku: dopredu(2,5) pošle dvě čísla místo jednoho."""
    def obal(funkce):
        @functools.wraps(funkce)
        def kontrola(self, *args, **kwargs):
            if len(args) > pocet and all(isinstance(a, int) for a in args):
                if pocet == 1 and len(args) == 2:
                    rada = f"Napiš {funkce.__name__}({args[0]}.{args[1]}), ne {funkce.__name__}({args[0]},{args[1]})."
                else:
                    rada = "Desetinná čísla se v Pythonu píšou s tečkou, třeba 2.5."
                raise ZelvaChyba(
                    f"Příkaz {funkce.__name__} dostal víc čísel, než čeká. "
                    f"Nepsal jsi desetinnou čárku? {rada}"
                )
            return funkce(self, *args, **kwargs)
        return kontrola
    return obal


def _preloz_barvu(barva):
    if isinstance(barva, str):
        return _BARVY.get(_bez_hacku(barva), barva)
    return barva                       # (r, g, b) v rozsahu 0–255


def _znam_barvy():
    return ", ".join(_BARVY_CESKY)


class Zelva(turtle.Turtle):
    """Želva s českými příkazy, centimetry, stupni a kompasovým směrem."""

    def __init__(self, jednotka="cm", kompas=True, tvar="turtle"):
        if jednotka not in _JEDNOTKY:
            raise ZelvaChyba("Jednotka může být 'cm', 'mm' nebo 'px'.")
        obrazovka = turtle.Screen()
        # Režim "logo": 0° = nahoru, úhly rostou po směru hodinových ručiček.
        # Přepíná se jen jednou, protože změna režimu smaže celé plátno.
        chci = "logo" if kompas else "standard"
        if obrazovka.mode() != chci:
            obrazovka.mode(chci)
        obrazovka.colormode(255)
        super().__init__(shape=tvar)
        super().degrees()               # úhly vždy ve stupních
        self._jednotka = jednotka
        try:
            px_na_cm = obrazovka.getcanvas().winfo_fpixels("1c")
        except Exception:
            px_na_cm = _PX_NA_CM_ZALOHA
        self._px_na_mm = px_na_cm / 10
        self._meritko = 1.0 if jednotka == "px" else px_na_cm * _JEDNOTKY[jednotka]

    # --- měřítko -----------------------------------------------------------

    def nastav_meritko(self, pixelu_na_cm):
        """Ruční kalibrace: přilož pravítko k obrazovce a změř úsečku dopredu(10)."""
        pixelu_na_cm = _cislo(pixelu_na_cm, "nastav_meritko")
        self._px_na_mm = pixelu_na_cm / 10
        if self._jednotka != "px":
            self._meritko = pixelu_na_cm * _JEDNOTKY[self._jednotka]

    def _na_px(self, hodnota, prikaz):
        return _cislo(hodnota, prikaz, "délku") * self._meritko

    def _z_px(self, hodnota):
        return round(hodnota / self._meritko, 2)

    # --- úhly: jen stupně --------------------------------------------------

    def radians(self):
        raise ZelvaChyba(
            "Želva počítá úhly ve stupních (celé kolo = 360°). "
            "Radiány tady zapnout nejdou."
        )

    # --- pohyb -------------------------------------------------------------

    @_hlida_carku(1)
    def dopredu(self, delka):
        """Popojde dopředu o zadanou délku (v cm)."""
        self.forward(self._na_px(delka, "dopredu"))

    @_hlida_carku(1)
    def dozadu(self, delka):
        """Couvne o zadanou délku (v cm), natočení se nemění."""
        self.backward(self._na_px(delka, "dozadu"))

    @_hlida_carku(1)
    def vlevo(self, uhel):
        """Otočí se vlevo o úhel ve stupních."""
        self.left(_cislo(uhel, "vlevo", "úhel ve stupních"))

    @_hlida_carku(1)
    def vpravo(self, uhel):
        """Otočí se vpravo o úhel ve stupních."""
        self.right(_cislo(uhel, "vpravo", "úhel ve stupních"))

    def natoc_se(self, smer):
        """Natočí se: číslo ve stupních (0 = nahoru, 90 = doprava) nebo slovo
        'nahoru', 'dolů', 'doleva', 'doprava', 'sever', 'jih', 'východ', 'západ'."""
        if isinstance(smer, str):
            klic = _bez_hacku(smer)
            if klic not in _SMERY:
                raise ZelvaChyba(
                    f"Směr '{smer}' neznám. Použij číslo ve stupních nebo "
                    "nahoru, dolů, doleva, doprava."
                )
            uhel = _SMERY[klic]
            if self.screen.mode() != "logo":
                uhel = (90 - uhel) % 360
            self.setheading(uhel)
        else:
            self.setheading(_cislo(smer, "natoc_se", "úhel ve stupních"))

    def smer(self):
        """Vrátí, kam želva kouká, ve stupních."""
        return round(self.heading(), 2)

    @_hlida_carku(2)
    def jdi_na(self, x, y):
        """Přejde na souřadnice x, y (v cm, střed okna je 0, 0).
        Když je pero dole, kreslí."""
        self.goto(self._na_px(x, "jdi_na"), self._na_px(y, "jdi_na"))

    def pozice(self):
        """Vrátí souřadnice (x, y) v cm."""
        x, y = self.position()
        return (self._z_px(x), self._z_px(y))

    def vzdalenost_k(self, x, y):
        """Vzdálenost k bodu x, y v cm."""
        return self._z_px(self.distance(self._na_px(x, "vzdalenost_k"),
                                        self._na_px(y, "vzdalenost_k")))

    def domu(self):
        """Vrátí se doprostřed okna a natočí se do výchozího směru."""
        self.home()

    def kruh(self, polomer, uhel=None):
        """Nakreslí kruh o poloměru v cm (střed je vlevo od želvy).
        S úhlem nakreslí jen oblouk, třeba kruh(3, 180) je půlkruh."""
        polomer_px = self._na_px(polomer, "kruh")
        if uhel is None:
            self.circle(polomer_px)
        else:
            self.circle(polomer_px, _cislo(uhel, "kruh", "úhel ve stupních"))

    # --- pero a barvy ------------------------------------------------------

    def zvedni_pero(self):
        """Od teď se želva pohybuje bez kreslení."""
        self.penup()

    def poloz_pero(self):
        """Od teď želva při pohybu kreslí."""
        self.pendown()

    def tloustka(self, mm):
        """Tloušťka čáry v milimetrech."""
        self.pensize(max(1.0, _cislo(mm, "tloustka", "tloušťku v mm") * self._px_na_mm))

    def barva(self, pero, vypln=None):
        """Barva pera (a případně výplně): 'červená', 'modrá', ... nebo (r, g, b) 0–255."""
        try:
            if vypln is None:
                self.color(_preloz_barvu(pero))
            else:
                self.color(_preloz_barvu(pero), _preloz_barvu(vypln))
        except turtle.TurtleGraphicsError as chyba:
            raise ZelvaChyba(
                f"Barvu {pero!r} neznám. Zkus třeba: {_znam_barvy()}. "
                "Nebo zadej barvu jako (r, g, b), každé číslo 0–255."
            ) from chyba

    def barva_vyplne(self, barva):
        """Barva, kterou se vyplní obrazec mezi zacni_vyplnovat a skonci_vyplnovat."""
        try:
            self.fillcolor(_preloz_barvu(barva))
        except turtle.TurtleGraphicsError as chyba:
            raise ZelvaChyba(f"Barvu {barva!r} neznám. Zkus třeba: {_znam_barvy()}.") from chyba

    def zacni_vyplnovat(self):
        self.begin_fill()

    def skonci_vyplnovat(self):
        self.end_fill()

    def tecka(self, prumer=0.5, barva=None):
        """Nakreslí tečku o průměru v cm."""
        prumer_px = max(1, round(self._na_px(prumer, "tecka")))
        if barva is None:
            self.dot(prumer_px)
        else:
            self.dot(prumer_px, _preloz_barvu(barva))

    def napis(self, text, velikost=14):
        """Napíše text tam, kde želva stojí."""
        self.write(str(text), font=("Arial", int(velikost), "normal"))

    # --- ostatní -----------------------------------------------------------

    def rychlost(self, rychlost):
        """0–10 nebo slovy: 'nejpomaleji', 'pomalu', 'normálně', 'rychle', 'nejrychleji'."""
        if isinstance(rychlost, str):
            klic = _bez_hacku(rychlost)
            if klic not in _RYCHLOSTI:
                raise ZelvaChyba(
                    f"Rychlost '{rychlost}' neznám. Použij číslo 0–10 nebo "
                    "nejpomaleji, pomalu, normálně, rychle, nejrychleji."
                )
            self.speed(_RYCHLOSTI[klic])
        else:
            self.speed(_cislo(rychlost, "rychlost"))

    def schovej(self):
        """Schová želvu (kreslí se rychleji)."""
        self.hideturtle()

    def ukaz(self):
        """Ukáže želvu."""
        self.showturtle()

    def smaz(self):
        """Smaže, co tahle želva nakreslila; želva zůstane, kde je."""
        self.clear()


# Stejné příkazy s háčky a čárkami
_S_HACKY = {
    "dopředu": "dopredu",
    "natoč_se": "natoc_se",
    "směr": "smer",
    "vzdálenost_k": "vzdalenost_k",
    "domů": "domu",
    "polož_pero": "poloz_pero",
    "tloušťka": "tloustka",
    "barva_výplně": "barva_vyplne",
    "začni_vyplňovat": "zacni_vyplnovat",
    "skonči_vyplňovat": "skonci_vyplnovat",
    "tečka": "tecka",
    "napiš": "napis",
    "ukaž": "ukaz",
    "smaž": "smaz",
    "nastav_měřítko": "nastav_meritko",
}
for _s, _bez in _S_HACKY.items():
    setattr(Zelva, _s, getattr(Zelva, _bez))


# --- funkce pro celé okno ----------------------------------------------------

def okno(sirka=20, vyska=15, titulek="Želva"):
    """Nastaví velikost okna v centimetrech a jeho nadpis."""
    obrazovka = turtle.Screen()
    try:
        px_na_cm = obrazovka.getcanvas().winfo_fpixels("1c")
    except Exception:
        px_na_cm = _PX_NA_CM_ZALOHA
    obrazovka.setup(round(_cislo(sirka, "okno") * px_na_cm),
                    round(_cislo(vyska, "okno") * px_na_cm))
    obrazovka.title(titulek)


def pozadi(barva):
    """Barva pozadí okna."""
    try:
        turtle.Screen().bgcolor(_preloz_barvu(barva))
    except turtle.TurtleGraphicsError as chyba:
        raise ZelvaChyba(f"Barvu {barva!r} neznám. Zkus třeba: {_znam_barvy()}.") from chyba


def hotovo():
    """Patří na konec programu: okno zůstane otevřené, dokud ho nezavřeš."""
    turtle.done()
