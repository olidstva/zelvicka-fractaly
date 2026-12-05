# Příprava na výuku – Rekurze: kreslíme fraktály s želvou

Michal Ketner · prosinec 2026

## Identifikační údaje

Dvouhodinovka zavádí rekurzi přes kreslení fraktálů: žáci za 90 minut napíšou první rekurzivní funkci, nakreslí rekurzivní strom a podle slovního pravidla sestaví Kochovu křivku.

| Položka | Údaj |
| --- | --- |
| Škola | Střední průmyslová škola, obor 18-20-M/01 Informační technologie (simulace pro seminář Didaktika programování) |
| Ročník a třída | 2. ročník, půlená třída (cca 15 žáků), počítačová učebna |
| Předmět | Programování |
| Tematický celek | Funkce a rekurze |
| Téma | Rekurze – kreslíme fraktály s želvou (Python, modul turtle) |
| Typ hodiny | Výklad nového učiva spojený s procvičováním |
| Časová dotace | 2 × 45 min (dvouhodinovka); z ní 20 min odučím jako výstup na semináři |
| Prostředí | Python 3, IDE Thonny (má krokovací debugger, který každé volání funkce ukáže jako samostatné okno) |
| Vyučující | Michal Ketner |

## Zařazení do RVP/ŠVP a návaznost

Hodina naplňuje obsahový okruh RVP *Programování a vývoj aplikací*. Rekurzi RVP výslovně nejmenuje, konkrétní zařazení proto určuje ŠVP školy; tady jde o předmět Programování ve 2. ročníku, hned za tematickým celkem Funkce.

- **RVP 18-20-M/01 Informační technologie** ([zdroj](https://edu.gov.cz/wp-content/uploads/2020/12/18-20-M01-Informacni-technologie-s-revizemi.pdf)), okruh Programování a vývoj aplikací. Hodina přispívá k výsledkům vzdělávání „zanalyzuje úlohu a algoritmizuje ji“ a „vytvoří jednoduché strukturované programy“ a k odborné kompetenci „programovat a vyvíjet uživatelská, databázová a webová řešení“.
- **ŠVP (modelově):** Programování, 2. ročník, tematický celek Funkce a rekurze, 2 vyučovací hodiny.
- **Co žáci už umí (předpoklady):** podmínka `if`, cyklus `for`, definice funkce s parametry, návrat z funkce do místa volání, základní příkazy želvy (`forward`, `left`, `right`, `penup`, `pendown`, `goto`).
- **Na co hodina navazuje později:** rekurze bez grafiky (faktoriál, Fibonacci a proč je naivní verze pomalá, binární vyhledávání, třídění sléváním, procházení složek). V matematice se ve stejné době probírají rekurentně zadané posloupnosti.

**Proč právě fraktály:** rekurze je pro žáky abstraktní. Želva dává okamžitou vizuální zpětnou vazbu a každé vnořené volání je vidět jako kus obrázku, takže hodina stojí na zásadě názornosti. Želví grafika navíc pochází z jazyka Logo (Seymour Papert, MIT, 60. léta), který stál u začátků výuky programování na školách.

## Výchovně-vzdělávací cíle

Hlavní cíl: žák pochopí, že rekurzivní funkce řeší úlohu tak, že zavolá sama sebe na menší verzi téže úlohy, a umí takovou funkci napsat. Cíle jsou formulované měřitelně (aktivní slovesa podle revidované Bloomovy taxonomie), takže je ověří exit ticket na konci.

**Kognitivní cíle – žák:**

1. vlastními slovy vysvětlí, co je rekurze, a pojmenuje její dvě nutné části: základní případ (zastavovací podmínku) a rekurzivní krok na menší problém *(porozumění)*;
2. předpoví výstup funkce `tam_a_zpet(3)` a pořadí, v jakém želva kreslí větve stromu *(aplikace, analýza)*;
3. podle slovního pravidla napíše rekurzivní funkci pro Kochovu křivku *(aplikace, tvorba)*;
4. rozpozná chybějící zastavovací podmínku jako příčinu chyby `RecursionError` a opraví ji *(hodnocení)*.

**Dovednostní cíle – žák:** spustí a upraví program v IDE Thonny, krokuje rekurzivní volání v debuggeru a systematicky mění parametry (úhel, koeficient zkrácení, hloubku).

**Postojové (afektivní) cíle – žák:** zažije, že pár řádků kódu vytvoří složitý obrazec, a získá chuť experimentovat; ve dvojici respektuje roli partnera; bere chybu jako běžnou součást programování.

**Cíle sdělené žákům na začátku hodiny (na tabuli):**

> Na konci dvouhodinovky budu umět: 1) vysvětlit, co je rekurze a z čeho se skládá, 2) napsat funkci, která volá sama sebe, 3) nakreslit rekurzivní strom a Kochovu vločku.

**Rozvíjené klíčové kompetence (RVP SOV):**

| Kompetence | Jak ji hodina rozvíjí |
| --- | --- |
| K řešení problémů | Rozklad úlohy na menší stejné podúlohy (dekompozice), hledání příčiny chyby |
| Matematické | Počet úseček stromu 1, 3, 7, 15 → 2ⁿ − 1; zkracování délek jako geometrická posloupnost |
| Komunikativní | Vysvětlení postupu partnerovi při párovém programování, sdílení řešení před třídou |
| Personální a sociální | Spolupráce ve dvojici, střídání rolí, přijetí zpětné vazby |
| Digitální / využívat prostředky ICT | Práce v IDE, ladění, čtení chybových hlášek |

## Metody, formy, pomůcky a mezipředmětové vztahy

Páteří hodiny je postup PRIMM (Predict – Run – Investigate – Modify – Make): žák nejdřív předpovídá, co cizí kód udělá, pak ho spustí, zkoumá, upraví a teprve nakonec píše vlastní. Postup je ověřený právě pro začátečníky v textovém programování a střídá metody, což drží pozornost.

| Fáze PRIMM | Co žáci dělají v této hodině | Metoda |
| --- | --- | --- |
| Predict | Na papír napíšou výstup `tam_a_zpet(3)`; tipnou si, kterou větev strom nakreslí první | Heuristický rozhovor, metoda predikce |
| Run | Spustí odpočet, spirálu a strom a porovnají s tipem | Demonstrace (live coding učitele), praktická činnost |
| Investigate | Mění hloubku a počítají úsečky; smažou `backward` a vysvětlí rozbitý strom; krokují v debuggeru | Řízené objevování, práce s chybou |
| Modify | Mění úhel, koeficient, barvy, přidají třetí větev | Praktická činnost ve dvojici |
| Make | Napíšou Kochovu křivku podle slovního pravidla (šablona s TODO) | Samostatná tvůrčí práce |

**Další metody:** motivační rozhovor (fraktály v přírodě), výklad s analogií (matrjoška), aktivita bez počítače „lidský zásobník“ (žáci hrají jednotlivá volání funkce), ústní zkoušení, exit ticket.

**Organizační formy:** frontální výuka (úvod, výklad, shrnutí), individuální práce (spirála, čtverce), párové programování (pilot píše, navigátor kontroluje a radí, výměna rolí po 8 minutách), krátká prezentace výsledků před třídou.

**Pomůcky:**

- PC s Pythonem 3 a Thonny (modul `turtle` je součást standardní knihovny, nic se neinstaluje), dataprojektor, tabule;
- soubory s ukázkami (složka `ukazky/`) nakopírované na sdílený disk nebo do Teams;
- vytištěný pracovní list (Příloha B), papírky pro exit ticket;
- 4 kartičky pro „lidský zásobník“ s nápisy `tam_a_zpet(3)`, `tam_a_zpet(2)`, `tam_a_zpet(1)`, `tam_a_zpet(0)`;
- 3 obrázky na úvodní snímek: kapradí, sněhová vločka, strom (v prezentaci jsou vykreslené Pythonem, lze je nahradit fotkami);
- záloha pro případ výpadku techniky: obrázky stromů různé hloubky a rozbitého stromu (viz Příloha A).

**Mezipředmětové vztahy:**

- *Matematika:* úhly a rovnostranný trojúhelník (60°, 120°), geometrická posloupnost délek (×0,7), mocniny dvou (počet úseček 2ⁿ − 1), rekurentní posloupnosti;
- *Biologie:* soběpodobnost v přírodě (větvení stromů, kapradí, cévy, říční delty);
- *Fyzika / zeměpis:* fraktální pobřeží a délka hranic závisející na měřítku (jen jako zajímavost).

## Průběh 1. vyučovací hodiny: Co je rekurze (0.–45. minuta)

První hodina zavede pojem na textových příkladech a jednoduché spirále; strom záměrně šetří na druhou hodinu, kde bude „aha“ moment. Struktura vychází z modelu úvod 5 – opakování 7–8 – výklad a procvičení – shrnutí 5, jen roztaženého na dvouhodinovku.

| Čas | Fáze | Činnost učitele | Činnost žáků | Metoda, forma |
| --- | --- | --- | --- | --- |
| 0–5 | Úvod, motivace | Pozdrav, docházka, žáci spouští Thonny. Promítne 3 obrázky (kapradí, vločka, strom) a zeptá se, co mají společného. Napíše na tabuli 3 cíle dvouhodinovky. | Hledají společný znak: malá část vypadá jako celek | Motivační rozhovor, frontální |
| 5–13 | Opakování, ústní zkoušení | Vyvolá 1 žáka k projektoru: napsat `ctverec(delka)` a `mnohouhelnik(n, delka)`. Klade doplňující otázky (níže), třída kontroluje. Krátce ohodnotí. | Zkoušený píše a odpovídá, ostatní hledají chyby | Ústní zkoušení |
| 13–18 | Výklad: pojem rekurze | Matrjoška: „Kolik panenek je uvnitř? Otevřu jednu a stejnou otázku položím té menší.“ Na tabuli definice: rekurzivní funkce volá sama sebe a má 1) základní případ, 2) rekurzivní krok na menší problém. | Zapisují, hledají další příklady (zrcadlo proti zrcadlu, „předek = rodič nebo předek rodiče“) | Výklad s analogií |
| 18–25 | Lidský zásobník | Všichni nejdřív napíšou na papír tip, co vypíše `tam_a_zpet(3)`. Pak 4 dobrovolníci s kartičkami hrají volání (pravidla v sekci Scénář simulace). Učitel zapisuje výstup na tabuli. | Hrají, porovnávají s tipem | Aktivita bez počítače, predikce |
| 25–31 | Live coding a záměrná chyba | V Thonny napíše `odpocet` a `tam_a_zpet`, krokuje v debuggeru (každé volání má vlastní okno a vlastní `n`). Smaže podmínku → `RecursionError` po zhruba 1 000 voláních; vysvětlí zásobník volání a jeho limit. | Sledují, odpovídají | Demonstrace, práce s chybou |
| 31–42 | Procvičení: spirála a čtverce | Rozdá `02_spirala.py`: předpověď, spuštění, otázky v komentářích. Úloha Make: napsat `ctverce(delka)` – řada čtverců, každý další 0,8× menší, konec pod 10. Obchází a pomáhá. | Individuálně zkoumají a píšou | Samostatná práce |
| 42–45 | Mezishrnutí | Ptá se na dvě části rekurze a na to, zda by spirála šla i cyklem. Navnadí: „Po přestávce uvidíte, kde cyklus nestačí.“ | Odpovídají | Frontální |

**Připravené otázky (s očekávanou odpovědí):**

- *Opakování:* Co je parametr a co argument? → parametr je proměnná v definici, argument hodnota při volání.
- *Opakování (klíčová):* Funkce A zavolá funkci B. Co se stane, když B skončí? → program pokračuje v A hned za místem volání. Na této představě stojí celé pochopení rekurze.
- *Opakování:* O jaký úhel se želva otáčí u pravidelného n-úhelníku? → 360/n.
- *Výklad:* Co se stane, když funkce zavolá sama sebe a nic ji nezastaví? → volá se pořád dál, Python ji po zhruba 1 000 voláních zastaví chybou.
- *Lidský zásobník:* Proč se po „dno“ vypíše „zpět 1“ dřív než „zpět 3“? → poslední zavolaná funkce skončí první (zásobník, LIFO).
- *Mezishrnutí:* Šla by spirála napsat cyklem `while`? → ano; rekurzi s jedním voláním jde vždy přepsat na cyklus.

## Průběh 2. vyučovací hodiny: Fraktály (45.–90. minuta)

Druhá hodina ukáže, kde rekurze skutečně vyhrává nad cyklem: strom má v každém kroku dvě volání. Jádrem je párová práce podle pracovního listu, aby většina času patřila žákům.

| Čas | Fáze | Činnost učitele | Činnost žáků | Metoda, forma |
| --- | --- | --- | --- | --- |
| 45–50 | Navázání, problém | „Jak nakreslit strom, kde každá větev je zase malý strom? Zvládli byste to cyklem?“ Nechá žáky navrhnout postup, pak přivede k nápadu: funkce zavolá sama sebe dvakrát. | Navrhují postup, narazí na problém s cyklem | Problémový rozhovor |
| 50–62 | Strom: Predict a Run | Promítne `03_strom.py`. Žáci si tipnou první větev a počet úseček pro hloubku 3. Spustí s `speed(1)`. Pak společně tabulka hloubka → úsečky: 1, 3, 7, 15 a odvození 2ⁿ − 1. | Tipují, ověřují, odvozují vzorec | Demonstrace, heuristický rozhovor |
| 62–67 | Investigate: rozbitý strom | Zakomentuje `t.backward(delka)` a nechá žáky vysvětlit, proč se strom rozpadl. Na tabuli pravidlo: **želva po sobě uklidí** – funkce končí na stejném místě a se stejným směrem, jako začala. Pak hloubka 7 a `speed(0)` jako odměna. | Vysvětlují chybu | Práce s chybou |
| 67–82 | Párová práce | Rozdělí dvojice (pilot píše, navigátor radí, výměna rolí v 75. minutě). Úlohy 2–4 z pracovního listu. Obchází s kontrolním seznamem typických chyb (sekce Miskoncepce), rychlejším dává bonusové úlohy. | Upravují strom, píšou Kochovu křivku | Párové programování |
| 82–87 | Galerie výsledků | 2–3 dvojice ukážou výsledek na projektoru a řeknou jednu chybu, kterou cestou řešily. | Prezentují, ptají se | Prezentace, sdílení |
| 87–90 | Shrnutí, exit ticket, DÚ | Shrne 3 body: dvě části rekurze, problém se musí zmenšovat, želva se vrací. Rozdá exit ticket a zadá domácí úkol. | Odpovídají na papírek | Formativní hodnocení |

**Připravené otázky (s očekávanou odpovědí):**

- Kterou větev želva nakreslí jako první? → levou, a to *celou* včetně všech jejích větviček; pravá začne až po návratu z levého volání (kreslení do hloubky).
- Kolik úseček nakreslí strom hloubky 3, 4, n? → 7, 15, 2ⁿ − 1.
- Proč je potřeba `t.backward(delka)` a závěrečné `t.left(30)`? → bez nich želva zůstane na konci větve nebo natočená jinam a další větev začne ze špatného místa.
- Proč strom nejde jednoduše nakreslit jedním cyklem? → každá větev se dál větví; cyklem bychom si museli sami pamatovat všechna rozpracovaná místa, tedy ručně napodobit zásobník.
- Co když koeficient zkrácení nastavíme na 1,0? Skončí program? → skončí, protože konec hlídá `hloubka`, ne délka; obrázek jen přeroste okno.
- Kochova křivka: kolik úseček má při hloubce 0, 1, 2, 3? → 1, 4, 16, 64, tedy 4ⁿ.

## Scénář 20minutové simulace na semináři

Na semináři odučím zhuštěnou verzi celé dvouhodinovky, ne vytržený kus: úvod, opakování, výklad, procvičení i shrnutí se vejdou do 20 minut a hodnotitelé uvidí celou strukturu hodiny. Spolužáci hrají žáky 2. ročníku.

| Minuta | Fáze | Co dělám a říkám | Co dělají „žáci“ |
| --- | --- | --- | --- |
| 0–2 | Úvod, motivace, cíl | Promítnu 3 obrázky. „Co mají tyhle obrázky společného?“ Po odpovědi: „Dnes napíšete funkci, která volá sama sebe, a nakreslíte s ní strom.“ Cíl napíšu na tabuli. | Odpovídají: část vypadá jako celek |
| 2–5 | Opakování, ústní zkoušení | Vyvolám jednoho spolužáka: „Napiš funkci `ctverec(delka)`.“ Pak třídě: „Funkce A zavolá B. Kam se program vrátí, když B skončí?“ | Jeden píše, ostatní kontrolují |
| 5–9 | Lidský zásobník | Ostatní napíšou tip výstupu. 4 dobrovolníci hrají volání `tam_a_zpet(3)` podle kartiček (pravidla níže), já zapisuji výstup na tabuli. Pointa: „Všimněte si, že po návratu nikdo nezačal znovu, ale pokračoval tam, kde přestal. Přesně tohle dělá Python.“ Na tabuli dvě části rekurze. | Hrají, porovnají s tipem |
| 9–16 | Strom: Predict, Run, Investigate | V Thonny otevřu připravený `03_strom.py` (nepíšu od nuly, šetřím čas). „Kterou větev nakreslí první? Kolik čar při hloubce 3? Napište si tip.“ Spustím pomalu. Pak zakomentuji `t.backward(delka)`: „Co se stane?“ Vysvětlím pravidlo „želva po sobě uklidí“. Nakonec hloubka 7. | Tipují, vysvětlují rozbitý strom |
| 16–18 | Modify | „Jaké jedno číslo změníte, aby byl strom košatější?“ Změním podle návrhů (úhel 30 → 45, koeficient 0,7 → 0,75). | Navrhují změny |
| 18–20 | Shrnutí, exit ticket, DÚ | „Jaké dvě části musí mít rekurzivní funkce? Co se stane bez podmínky?“ Za 10 sekund ukážu `RecursionError`. Zadám DÚ: Kochova vločka podle šablony. | Odpovídají |

**Pravidla lidského zásobníku (text na kartičce):**

> Jsem volání `tam_a_zpet(n)`. Když je n = 0, řeknu „dno“ a vrátím kartičku. Jinak: 1) řeknu „tam n“, 2) dám kartičku `tam_a_zpet(n − 1)` sousedovi a **počkám**, až mi ji vrátí, 3) řeknu „zpět n“ a kartičku vrátím tomu, kdo mi ji dal.

Kdo je právě volán, postaví se, a sedne si, až skončí. Stojící žáci jsou doslova zásobník volání a jejich počet je aktuální hloubka rekurze. Správný výstup: tam 3, tam 2, tam 1, dno, zpět 1, zpět 2, zpět 3.

**Praktické poznámky k simulaci:**

- Hlídat čas stopkami v telefonu; když se nestíhá, vypustit fázi Modify, shrnutí zůstává vždy.
- V Thonny zvětšit písmo (Ctrl a +), aby byl kód čitelný ze zadní lavice.
- Když zbude čas, pustit `06_strom_nahodny.py` jako efektní závěr.
- Záloha při výpadku techniky: lidský zásobník funguje bez počítače, strom ukážu na vytištěných obrázcích z Přílohy A.

## Očekávané chyby a miskoncepce žáků

Nejzávažnější miskoncepce je takzvaný smyčkový model: žák chápe rekurzi jako skok zpět na začátek funkce a nečeká, že se po návratu provede kód za voláním. Proti ní míří lidský zásobník, debugger i rozbitý strom. Tabulka slouží jako kontrolní seznam při obcházení třídy.

| Chyba nebo miskoncepce | Jak se projeví | Reakce učitele |
| --- | --- | --- |
| Chybí základní případ | `RecursionError: maximum recursion depth exceeded` | „Kdy má funkce přestat? Ukaž řádek, kde se o tom rozhoduje.“ Chybu předvést záměrně už ve výkladu, až ji žáci poznají. |
| Problém se nezmenšuje (`strom(delka, hloubka)` místo `hloubka - 1`) | Totéž `RecursionError`, přestože podmínka v kódu je | „Podmínka tam je, ale dojdeš k ní někdy?“ Nechat vypsat `print(hloubka)` na začátku funkce. |
| Smyčkový model (rekurze = skok na začátek) | V predikci `tam_a_zpet(3)` chybí řádky „zpět“ | Lidský zásobník; krokování v debuggeru Thonny, kde má každé volání vlastní okno. |
| Želva se nevrátí (chybí `backward` nebo obnovení úhlu) | Místo stromu klikatá čára: každá větev roste z konce předchozí | Pravidlo „želva po sobě uklidí“. Na papír nakreslit pozici a směr želvy před voláním a po něm. |
| Větve změní barvu nebo tloušťku pera | Tenká zelená čára přes hnědý kmen | Stav pera je také stav želvy: před návratem zvednout pero, nebo nastavit barvu znovu (řešení v `06_strom_nahodny.py`). |
| Prohozené úhly u Kochovy křivky | Hrot míří dolů nebo křivka „uteče“ | Nakreslit hloubku 1 na papír a ke každému zlomu zapsat otočení: 60° vlevo, 120° vpravo, 60° vlevo. |
| Příliš velká hloubka (strom 15 = 32 767 úseček) | Kreslení trvá minuty, vypadá to jako zamrznutí | Připomenout 2ⁿ − 1; pro velké hloubky `turtle.tracer(0)` a na konci `turtle.update()`. |
| Okno se hned zavře nebo nereaguje | Program skáče, obrázek zmizí | Na konec souboru patří `turtle.done()`. |
| Soubor pojmenovaný `turtle.py` | `AttributeError: partially initialized module 'turtle' has no attribute 'Turtle'` | `import turtle` načte žákův vlastní soubor. Přejmenovat, smazat případný `__pycache__`. |

## Diferenciace, hodnocení a domácí úkol

Všichni žáci plní stejné jádro (strom upravit, Kochovu křivku napsat); liší se míra opory a bonusové úlohy. Hodnocení je hlavně formativní, známku dostane jen zkoušený žák.

**Diferenciace:**

- *Pomalejší žáci:* Kochova křivka jako Parsonsova úloha – správné řádky kódu dostanou zpřeházené a jen je seřadí (na papírcích nebo v souboru). Další stupeň opory: šablona, kde doplní jen úhly.
- *Rychlejší žáci:* Sierpińského trojúhelník (`05_sierpinski.py`), strom se třemi větvemi, „živý“ strom s náhodou a barvami (`06_strom_nahodny.py`), Kochova vločka s hroty dovnitř.
- *Nadaní žáci:* Hilbertova nebo dračí křivka; otázka, jak roste obvod Kochovy vločky s hloubkou (každý krok ×4/3, tedy roste nade všechny meze, zatímco plocha zůstává konečná).

**Hodnocení:**

- Ústní zkoušení v opakování: známka za správný kód `ctverec` a `mnohouhelnik` a za odpovědi na doplňující otázky.
- Průběžné pozorování při párové práci a v galerii: učitel si značí, kdo narazil na kterou miskoncepci.
- Exit ticket se neznámkuje. Slouží učiteli jako zpětná vazba, s čím začít příští hodinu.

**Exit ticket (papírek nebo krátký online formulář, 3 minuty):**

1. Jaké dvě části musí mít každá rekurzivní funkce? *(základní případ, rekurzivní krok na menší problém)*
2. Kolik úseček nakreslí `strom(100, 4)`? *(15)*
3. Co se stane, když z funkce `strom` smažeme řádek `t.backward(delka)`? *(želva se nevrátí, další větve začnou ze špatného místa, místo stromu vznikne klikatá čára)*
4. Sebehodnocení: zakroužkuj jednu možnost – „Rekurzi rozumím / částečně / zatím ne“.

**Domácí úkol (odevzdat do příští hodiny, .py a snímek obrazovky do Teams):**

1. Dokončit Kochovu křivku a vločku v `08_koch_sablona.py`.
2. Vymyslet a nakreslit vlastní fraktál (např. strom se třemi větvemi, čtvercový fraktál, vločka s hroty dovnitř) a jednou větou popsat jeho pravidlo.
3. Bonus: vyfotit fraktál v přírodě nebo v okolí.

## Příloha A: Kód ukázek

Všech osm souborů ve složce [`ukazky/`](../ukazky) je ověřených spuštěním v Pythonu 3.12 s modulem `turtle`.

| Soubor | Obsah | Kdy se použije |
| --- | --- | --- |
| `01_odpocet.py` | `odpocet`, `tam_a_zpet`, záměrná chyba bez základního případu | 1. hodina, výklad |
| `02_spirala.py` | Rekurzivní spirála s otázkami v komentářích | 1. hodina, procvičení |
| `07_ctverce.py` | Řada zmenšujících se čtverců (řešení) | 1. hodina, procvičení |
| `03_strom.py` | Rekurzivní strom | 2. hodina a simulace |
| `08_koch_sablona.py` | Šablona Kochovy křivky s TODO pro žáky | 2. hodina a DÚ |
| `04_koch.py` | Kochova křivka a vločka (řešení) | Učitel |
| `05_sierpinski.py` | Sierpińského trojúhelník | Bonus |
| `06_strom_nahodny.py` | Strom s náhodnými úhly, barvami a tloušťkou | Bonus, efektní závěr |

**Rekurzivní strom (`03_strom.py`, jádro):**

```python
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
```

**Kochova křivka (`04_koch.py`, řešení úlohy 4):**

```python
def koch(delka, hloubka):
    if hloubka == 0:            # základní případ: obyčejná rovná čára
        t.forward(delka)
        return
    tretina = delka / 3
    koch(tretina, hloubka - 1)
    t.left(60)
    koch(tretina, hloubka - 1)
    t.right(120)
    koch(tretina, hloubka - 1)
    t.left(60)
    koch(tretina, hloubka - 1)
```

**Očekávané výstupy** (vyrenderováno z ukázkových souborů, stromy ve stejném měřítku; slouží i jako záloha při výpadku techniky):

![Rekurzivní strom hloubky 1, 2, 3, 4 a 7, strom bez návratu želvy, Kochova vločka, Sierpińského trojúhelník a náhodný barevný strom](ocekavane_vystupy.png)

## Příloha B: Pracovní list pro žáky

**Rekurze a fraktály** – jméno: ______________ dvojice: ______________

**Úloha 1 – Předpověz (bez počítače).** Co vypíše volání `tam_a_zpet(2)`? Napiš všechny řádky v pořadí.

```python
def tam_a_zpet(n):
    if n == 0:
        print("dno")
        return
    print("tam", n)
    tam_a_zpet(n - 1)
    print("zpět", n)
```

**Úloha 2 – Zkoumej strom (`03_strom.py`).**

1. Spouštěj strom s různou hloubkou a doplň tabulku. Najdeš vzorec pro hloubku n?
2. Zakomentuj řádek `t.backward(delka)`. Popiš, co se stalo, a vysvětli proč.
3. K čemu slouží poslední `t.left(30)`? Zkus ho smazat.

| Hloubka | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Počet úseček |  |  |  |  |  |

**Úloha 3 – Uprav strom.** Splň aspoň dvě ze čtyř úprav:

- najdi nejhezčí kombinaci úhlu (místo 30) a koeficientu (místo 0,7);
- ať je kmen tlustý a větvičky tenké: `t.pensize(hloubka)`;
- ať je kmen hnědý a konce větví zelené (barva podle hloubky);
- nakresli strom se třemi větvemi: vlevo, rovně a vpravo.

**Úloha 4 – Vytvoř Kochovu křivku (`08_koch_sablona.py`).** Pravidlo: úsečku rozděl na třetiny a prostřední třetinu nahraď dvěma stranami rovnostranného trojúhelníku. Každou ze čtyř nových úseček zpracuj stejným pravidlem. Pak slož tři křivky do vločky.

**Bonus:** Sierpińského trojúhelník (trojúhelník = tři poloviční trojúhelníky v rozích) nebo strom s náhodnými úhly (`random.randint`).

**Řešení pro učitele:** úloha 1 → tam 2, tam 1, dno, zpět 1, zpět 2. Úloha 2 → 1, 3, 7, 15, 31, tedy 2ⁿ − 1; bez `backward` zůstane želva na konci větve a další větev roste odtud; bez závěrečného `left(30)` se želva vrací šikmo a místo stromu vznikne změť čar. Úloha 4 → `04_koch.py`.

## Zdroje

- Pšenčíková, J.: *Algoritmizace*. Computer Media. (doporučená literatura semináře)
- Sentance, S., Waite, J., Kallia, M. (2019): Teaching computer programming with PRIMM: a sociocultural perspective. *Computer Science Education*, 29(2–3), 136–176. (metoda PRIMM)
- Götschi, T., Sanders, I., Galpin, V. (2003): Mental models of recursion. *SIGCSE '03*, 346–350. (smyčkový model a další miskoncepce)
- Parsons, D., Haden, P. (2006): Parson's programming puzzles: a fun and effective learning tool for first programming courses. *ACE '06*. (Parsonsovy úlohy)
- Papert, S. (1980): *Mindstorms: Children, Computers, and Powerful Ideas*. Basic Books. (původ želví grafiky v Logu)
- [Rámcový vzdělávací program 18-20-M/01 Informační technologie](https://edu.gov.cz/wp-content/uploads/2020/12/18-20-M01-Informacni-technologie-s-revizemi.pdf), MŠMT.
- [Dokumentace modulu turtle](https://docs.python.org/3/library/turtle.html), Python Software Foundation.
- [Thonny – Python IDE pro začátečníky](https://thonny.org).

## Reflexe po hodině

Vyplnit hned po odučení simulace, dokud jsou dojmy čerstvé.

| Otázka | Poznámka |
| --- | --- |
| Splnění cílů podle exit ticketu (kolik žáků správně u otázek 1–3) |  |
| Co fungovalo |  |
| Kde se ztratil čas, co nefungovalo |  |
| Které miskoncepce se objevily |  |
| Co příště změním |  |
