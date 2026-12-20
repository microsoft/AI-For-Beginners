# Genetické algoritmy

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetické algoritmy** (GA) sú založené na **evolučnom prístupe** k umelej inteligencii, v ktorom sa populácia kandidátnych riešení vyvíja a hľadá dobré riešenie. Genetické algoritmy nezaručujú optimálny výsledok. Túto metódu navrhol v roku 1975 [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetické algoritmy sú založené na nasledujúcich myšlienkach:

* Platné riešenia problému možno reprezentovať ako **gény**
* **Kríženie** nám umožňuje skombinovať dve riešenia a vytvoriť tak nové platné riešenie
* **Výber** sa používa na výber optimálnejších riešení pomocou určitej **účelovej funkcie**
* **Mutácie** sa zavádzajú s cieľom narušiť optimalizáciu a dostať nás z lokálneho minima

Ak chcete implementovať genetický algoritmus, potrebujete toto:

 * Nájsť spôsob, ako zakódovať riešenia nášho problému pomocou **génov** g&in;&Gamma;
 * Na množine génov &Gamma; musíme definovať **účelovú funkciu** fit: &Gamma;&rightarrow;**R**. Menšie hodnoty funkcie zodpovedajú lepším riešeniam.
 * Definovať **kríženie** mechanizmus na skombinovanie dvoch génov a vytvorenie nového platného riešenia kríženie: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Definovať **mutáciu** mechanizmus na mutáciu mutate: &Gamma;&rightarrow;&Gamma;.

V mnohých prípadoch sú kríženie a mutácia pomerne jednoduché algoritmy na úpravu génov reprezentovaných číselnými postupnosťami alebo bitovými vektormi.

Konkrétna implementácia genetického algoritmu sa môže v jednotlivých prípadoch líšiť, no jeho celková štruktúra je takáto:

1. Vyberte počiatočnú populáciu G&subset;&Gamma;
2. Náhodne vyberte jednu z operácií, ktoré sa vykonajú v tomto kroku: kríženie alebo mutácia
3. **Kríženie**:
  * Náhodne vyberte dva gény g<sub>1</sub>, g<sub>2</sub> &in; G
  * Vypočítajte kríženie g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Ak fit(g)<fit(g<sub>1</sub>) alebo fit(g)<fit(g<sub>2</sub>) - nahraďte zodpovedajúci gén v populácii génom g.
4. **Mutácia** - vyberte náhodný gén g&in;G a nahraďte ho výsledkom mutate(g)
5. Opakujte od kroku 2, kým nedosiahneme dostatočne malú hodnotu fit alebo kým sa nedosiahne limit počtu krokov.

## Typické úlohy

Medzi úlohy, ktoré sa zvyčajne riešia genetickými algoritmami, patria:

1. Optimalizácia rozvrhu
1. Optimálne balenie
1. Optimálne rezanie
1. Urýchlenie vyčerpávajúceho vyhľadávania

## ✍️ Cvičenia: Genetické algoritmy

Pokračujte v štúdiu v nasledujúcich notebookoch:

Prejdite do [tohto notebooku](Genetic.ipynb) a pozrite si dva príklady použitia genetických algoritmov:

1. Spravodlivé rozdelenie pokladu
1. Problém ôsmich dám

## Záver

Genetické algoritmy sa používajú na riešenie mnohých problémov vrátane logistických problémov a problémov vyhľadávania. Táto oblasť je inšpirovaná výskumom, ktorý spojil témy z psychológie a informatiky. 

## 🚀 Výzva

„Genetické algoritmy sa implementujú jednoducho, no ich správanie sa ťažko chápe.“ [zdroj](https://wikipedia.org/wiki/Genetic_algorithm) Preskúmajte implementáciu genetického algoritmu, napríklad na riešenie sudoku, a vysvetlite, ako funguje, pomocou náčrtu alebo vývojového diagramu.

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Opakovanie a samoštúdium

Pozrite si [toto skvelé video](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tom, ako sa počítač môže naučiť hrať Super Mario pomocou neurónových sietí trénovaných genetickými algoritmami. Viac sa o tom, ako naučiť počítač hrať takéto hry, dozvieme [v nasledujúcej časti](../22-DeepRL/README.md).

## [Zadanie: Diofantická rovnica](Diophantine.ipynb)

Vaším cieľom je vyriešiť takzvanú **diofantickú rovnicu** - rovnicu s celočíselnými koreňmi. Zvážte napríklad rovnicu a+2b+3c+4d=30. Musíte nájsť celočíselné korene, ktoré túto rovnicu spĺňajú.

*Toto zadanie je inšpirované [týmto príspevkom](https://habr.com/post/128704/).*

Tipy:

1. Korene môžete hľadať v intervale [0;30]
1. Ako gén môžete použiť zoznam hodnôt koreňov

Použite [Diophantine.ipynb](Diophantine.ipynb) ako východiskový bod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->