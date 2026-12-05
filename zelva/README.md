# zelva – česká želví grafika pro děti

`zelva.py` stačí nakopírovat vedle žákova programu. Nic se neinstaluje, používá standardní modul `turtle`.

```python
from zelva import Zelva, hotovo

z = Zelva()
for _ in range(4):
    z.dopredu(5)     # 5 cm
    z.vpravo(90)     # 90 stupňů
hotovo()
```

## Čím se liší od originálního `turtle`

| | `turtle` | `zelva` |
| --- | --- | --- |
| Délky | pixely | centimetry (`Zelva(jednotka="mm")` pro milimetry) |
| Úhly | stupně, ale jdou přepnout na radiány | jen stupně, `radians()` vyhodí srozumitelnou chybu |
| Výchozí směr | doprava, 90° = nahoru | nahoru, 90° = doprava (jako kompas a Scratch); `Zelva(kompas=False)` vrátí původní chování |
| Barvy | anglicky, RGB 0–1 | česky s háčky i bez, RGB 0–255 |
| Tloušťka čáry | pixely | milimetry |
| Chyby | anglicky | česky s radou, např. při `dopredu(2,5)` poradí `dopredu(2.5)` |

Třída `Zelva` dědí z `turtle.Turtle`, takže anglické příkazy fungují dál (v pixelech).

## Příkazy

Všechny jdou psát i s háčky (`dopředu`, `polož_pero`, `natoč_se` …).

| Příkaz | Co dělá |
| --- | --- |
| `dopredu(cm)`, `dozadu(cm)` | pohyb vpřed a vzad |
| `vlevo(stupně)`, `vpravo(stupně)` | otočení |
| `natoc_se(stupně nebo "nahoru"/"dolů"/"doleva"/"doprava")` | natočení na směr |
| `jdi_na(x, y)`, `pozice()`, `domu()`, `vzdalenost_k(x, y)` | souřadnice v cm, střed okna je 0, 0 |
| `zvedni_pero()`, `poloz_pero()` | kreslit / nekreslit |
| `barva("červená")`, `barva("modrá", "žlutá")`, `barva((255, 128, 0))` | barva pera (a výplně) |
| `tloustka(mm)` | tloušťka čáry |
| `zacni_vyplnovat()`, `skonci_vyplnovat()` | vyplnění obrazce |
| `kruh(poloměr_cm, úhel=None)`, `tecka(průměr_cm, barva)` | kruh nebo oblouk, tečka |
| `napis(text, velikost)` | text na místě želvy |
| `rychlost(0–10 nebo "pomalu"/"rychle"/"nejrychleji")` | rychlost kreslení |
| `schovej()`, `ukaz()`, `smaz()` | viditelnost želvy, smazání kresby |
| `nastav_meritko(px_na_cm)` | ruční kalibrace, když 1 cm na monitoru nesedí s pravítkem |

Funkce pro celé okno: `okno(šířka_cm, výška_cm, titulek)`, `pozadi(barva)`, `hotovo()` (patří na konec programu).

Centimetry se přepočítávají podle DPI, které hlásí systém. Na monitorech se zvětšením nebo vysokým rozlišením se skutečný centimetr může lišit; pak pomůže `nastav_meritko`.
