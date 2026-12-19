# Genetické algoritmy

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetické algoritmy** (GA) jsou založeny na **evolučním přístupu** k umělé inteligenci, při němž se populace kandidátních řešení vyvíjí a hledá dobré řešení. Genetické algoritmy nezaručují optimální výsledek. Tuto metodu navrhl v roce 1975 [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetické algoritmy vycházejí z následujících myšlenek:

* Platná řešení problému lze reprezentovat jako **geny**
* **Křížení** nám umožňuje zkombinovat dvě řešení a získat tak nové platné řešení
* **Selekce** se používá k výběru optimálnějších řešení pomocí určité **účelové funkce**
* **Mutace** se zavádějí, aby narušily optimalizaci a pomohly nám uniknout z lokálního minima

Chcete-li implementovat genetický algoritmus, potřebujete následující:

 * Najít způsob, jak zakódovat řešení našeho problému pomocí **genů** g&in;&Gamma;
 * Na množině genů &Gamma; musíme definovat **účelovou funkci** fit: &Gamma;&rightarrow;**R**. Menší hodnoty funkce odpovídají lepším řešením.
 * Definovat **křížení** mechanismus pro kombinování dvou genů za účelem získání nového platného řešení crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Definovat **mutaci** mechanismus mutate: &Gamma;&rightarrow;&Gamma;.

V mnoha případech jsou křížení a mutace poměrně jednoduché algoritmy pro úpravu genů jako číselných posloupností nebo bitových vektorů.

Konkrétní implementace genetického algoritmu se může případ od případu lišit, ale obecná struktura je následující:

1. Vyberte počáteční populaci G&subset;&Gamma;
2. Náhodně vyberte jednu z operací, které se v tomto kroku provedou: křížení nebo mutaci
3. **Křížení**:
  * Náhodně vyberte dva geny g<sub>1</sub>, g<sub>2</sub> &in; G
  * Vypočítejte křížení g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Pokud fit(g)<fit(g<sub>1</sub>) nebo fit(g)<fit(g<sub>2</sub>) - nahraďte odpovídající gen v populaci genem g.
4. **Mutace** - vyberte náhodný gen g&in;G a nahraďte jej výsledkem mutate(g)
5. Opakujte od kroku 2, dokud nezískáme dostatečně malou hodnotu fit nebo dokud nebude dosažen limit počtu kroků.

## Typické úlohy

Mezi úlohy, které se obvykle řeší genetickými algoritmy, patří:

1. Optimalizace rozvrhu
1. Optimální balení
1. Optimální řezání
1. Urychlení vyčerpávajícího prohledávání

## ✍️ Cvičení: Genetické algoritmy

Pokračujte ve studiu v následujících noteboocích:

Přejděte do [tohoto notebooku](Genetic.ipynb) a prohlédněte si dva příklady použití genetických algoritmů:

1. Spravedlivé rozdělení pokladu
1. Problém osmi dam

## Závěr

Genetické algoritmy se používají k řešení mnoha problémů, včetně logistických úloh a úloh prohledávání. Tento obor čerpá inspiraci z výzkumu, který spojil témata z psychologie a informatiky. 

## 🚀 Výzva

„Genetické algoritmy se snadno implementují, ale jejich chování je obtížné pochopit.“ [zdroj](https://wikipedia.org/wiki/Genetic_algorithm) Proveďte průzkum a najděte implementaci genetického algoritmu, například pro řešení sudoku, a vysvětlete její fungování pomocí náčrtu nebo vývojového diagramu.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Opakování a samostudium

Podívejte se na [toto skvělé video](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tom, jak se počítač může naučit hrát Super Mario pomocí neuronových sítí trénovaných genetickými algoritmy. Více o tom, jak se počítače učí hrát podobné hry, se dozvíme [v následující části](../22-DeepRL/README.md).

## [Úkol: Diofantická rovnice](Diophantine.ipynb)

Vaším cílem je vyřešit takzvanou **diofantickou rovnici** – rovnici s celočíselnými kořeny. Uvažujte například rovnici a+2b+3c+4d=30. Musíte najít celočíselné kořeny, které této rovnici vyhovují.

*Tento úkol vychází z [tohoto příspěvku](https://habr.com/post/128704/).*

Nápovědy:

1. Kořeny můžete považovat za hodnoty z intervalu [0;30]
1. Jako gen můžete použít seznam hodnot kořenů

Použijte [Diophantine.ipynb](Diophantine.ipynb) jako výchozí bod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->