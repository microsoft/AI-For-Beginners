# Genetiska algoritmer

## [Förberedande quiz](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetiska algoritmer** (GA) bygger på ett **evolutionärt tillvägagångssätt** för AI, där en population av kandidatlösningar utvecklas för att söka efter en bra lösning. Genetiska algoritmer garanterar inte ett optimalt resultat. Metoden föreslogs 1975 av [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetiska algoritmer bygger på följande idéer:

* Giltiga lösningar på problemet kan representeras som **gener**
* **Korsning** gör det möjligt att kombinera två lösningar för att få en ny giltig lösning
* **Selektion** används för att välja mer optimala lösningar med hjälp av någon **fitnessfunktion**
* **Mutationer** införs för att destabilisera optimeringen och hjälpa oss ut ur ett lokalt minimum

Om du vill implementera en genetisk algoritm behöver du följande:

 * Hitta ett sätt att koda våra problemlösningar med hjälp av **gener** g&in;&Gamma;
 * För mängden gener &Gamma; behöver vi definiera en **fitnessfunktion** fit: &Gamma;&rightarrow;**R**. Mindre funktionsvärden motsvarar bättre lösningar.
 * Definiera en **korsnings** mekanism för att kombinera två gener och få en ny giltig lösning, korsning: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Definiera en **mutations** mekanism, mutera: &Gamma;&rightarrow;&Gamma;.

I många fall är korsning och mutation ganska enkla algoritmer för att manipulera gener som numeriska sekvenser eller bitvektorer.

Den specifika implementeringen av en genetisk algoritm kan variera från fall till fall, men den övergripande strukturen är följande:

1. Välj en initial population G&subset;&Gamma;
2. Välj slumpmässigt en av operationerna som ska utföras i det här steget: korsning eller mutation
3. **Korsning**:
  * Välj slumpmässigt två gener g<sub>1</sub>, g<sub>2</sub> &in; G
  * Beräkna korsningen g=korsning(g<sub>1</sub>,g<sub>2</sub>)
  * Om fit(g)<fit(g<sub>1</sub>) eller fit(g)<fit(g<sub>2</sub>) - ersätt motsvarande gen i populationen med g.
4. **Mutation** - välj en slumpmässig gen g&in;G och ersätt den med mutera(g)
5. Upprepa från steg 2 tills vi får ett tillräckligt litet värde på fit, eller tills gränsen för antalet steg har nåtts.

## Typiska uppgifter

Uppgifter som vanligtvis löses med genetiska algoritmer omfattar:

1. Schemaläggningsoptimering
1. Optimal packning
1. Optimal skärning
1. Snabbare uttömmande sökning

## ✍️ Övningar: Genetiska algoritmer

Fortsätt lära dig i följande anteckningsböcker:

Gå till [den här anteckningsboken](Genetic.ipynb) för att se två exempel på användning av genetiska algoritmer:

1. Rättvis fördelning av skatter
1. 8-damproblemet

## Slutsats

Genetiska algoritmer används för att lösa många problem, bland annat logistik- och sökproblem. Området har inspirerats av forskning som sammanförde ämnen inom psykologi och datavetenskap. 

## 🚀 Utmaning

”Genetiska algoritmer är enkla att implementera, men deras beteende är svårt att förstå.” [källa](https://wikipedia.org/wiki/Genetic_algorithm) Gör lite efterforskningar för att hitta en implementering av en genetisk algoritm, till exempel för att lösa ett Sudoku-pussel, och förklara hur den fungerar med en skiss eller ett flödesschema.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Repetition och självstudier

Titta på [den här fantastiska videon](https://www.youtube.com/watch?v=qv6UVOQ0F44) som handlar om hur datorer kan lära sig att spela Super Mario med neurala nätverk som tränats med genetiska algoritmer. Vi kommer att lära oss mer om hur datorer lär sig att spela sådana spel [i nästa avsnitt](../22-DeepRL/README.md).

## [Uppgift: Diofantisk ekvation](Diophantine.ipynb)

Ditt mål är att lösa en så kallad **diofantisk ekvation** - en ekvation med heltalsrötter. Betrakta till exempel ekvationen a+2b+3c+4d=30. Du behöver hitta heltalsrötterna som uppfyller denna ekvation.

*Den här uppgiften är inspirerad av [det här inlägget](https://habr.com/post/128704/).*

Tips:

1. Du kan anta att rötterna ligger i intervallet [0;30]
1. Använd listan med rotvärden som en gen

Använd [Diophantine.ipynb](Diophantine.ipynb) som utgångspunkt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->