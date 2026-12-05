# Želvička a fraktály

Materiály k cvičné hodině programování pro 2. ročník SŠ: rekurze vysvětlená přes kreslení fraktálů v Pythonu s modulem `turtle`. Vznikly pro seminář Didaktika programování.

![Rekurzivní stromy, Kochova vločka a Sierpińského trojúhelník](priprava/ocekavane_vystupy.png)

## Co tu je

| Složka | Obsah |
| --- | --- |
| [`priprava/`](priprava/priprava-hodiny.md) | Písemná příprava dvouhodinovky: cíle, metody (PRIMM), průběh s minutáží, scénář 20minutové simulace, miskoncepce, pracovní list, exit ticket |
| [`ukazky/`](ukazky) | Python ukázky k hodině: odpočet, spirála, rekurzivní strom, Kochova vločka, Sierpińského trojúhelník a šablona pro žáky |
| [`zelva/`](zelva) | Modul `zelva` pro mladší děti: české příkazy, délky v centimetrech, úhly jen ve stupních, směr jako ve Scratchi |

Prezentace k simulaci: [Rekurze – kreslíme fraktály s želvou](https://claude.ai/artifact/5mBzkXGVNFuzRhd3tqr3mM)

## Jak to spustit

```bash
git clone https://github.com/olidstva/zelvicka-fractaly
cd zelvicka-fractaly
```

Stačí Python 3 s Tkinterem (ve Windows a macOS je součástí instalace, v Linuxu balík `python3-tk`). Pro výuku doporučuji [Thonny](https://thonny.org), který umí krokovat rekurzivní volání.

```bash
python ukazky/03_strom.py
python zelva/zelva_ukazka_strom.py
```

Testy modulu `zelva` potřebují grafické prostředí (na serveru přes `xvfb-run`):

```bash
python zelva/test_zelva.py
```

## Pořadí ukázek v hodině

| Soubor | Kdy |
| --- | --- |
| `01_odpocet.py` | 1. hodina, výklad: první rekurzivní funkce a záměrná chyba |
| `02_spirala.py`, `07_ctverce.py` | 1. hodina, procvičení |
| `03_strom.py` | 2. hodina a simulace: hlavní ukázka |
| `08_koch_sablona.py` | 2. hodina a domácí úkol (řešení v `04_koch.py`) |
| `05_sierpinski.py`, `06_strom_nahodny.py` | Bonus pro rychlejší žáky |

## Licence

Kód (`ukazky/`, `zelva/`) je pod licencí [MIT](LICENSE). Výukové materiály a obrázky ve složce `priprava/` jsou pod licencí [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.cs): můžete je volně používat a upravovat, stačí uvést autora.

Autor: Michal Ketner
