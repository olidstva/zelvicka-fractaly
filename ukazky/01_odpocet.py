# Ukázka 1 – první rekurzivní funkce (bez želvy)
# Rekurzivní funkce má vždy dvě části:
#   1) základní případ  – kdy už se sama nevolá (zastavovací podmínka)
#   2) rekurzivní krok  – zavolá sama sebe na MENŠÍ problém


def odpocet(n):
    if n == 0:              # 1) základní případ
        print("Start!")
        return
    print(n)
    odpocet(n - 1)          # 2) rekurzivní krok: problém se zmenší o 1


def tam_a_zpet(n):
    """Ukazuje, že po návratu z vnořeného volání se pokračuje dál."""
    if n == 0:
        print("dno")
        return
    print("tam", n)
    tam_a_zpet(n - 1)
    print("zpět", n)        # tento řádek se provede až PO návratu z volání


def odpocet_bez_konce(n):
    """ZÁMĚRNÁ CHYBA: chybí základní případ."""
    print(n)
    odpocet_bez_konce(n - 1)


odpocet(3)
print("----------")

# PREDIKCE: než spustíš, napiš si na papír, co vypíše tam_a_zpet(3)
tam_a_zpet(3)

# Odkomentuj a spusť. Co se stane? Proč?
# odpocet_bez_konce(3)
