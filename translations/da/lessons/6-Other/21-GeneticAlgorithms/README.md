# Genetiske algoritmer

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetiske algoritmer** (GA) er baseret på en **evolutionær tilgang** til AI, hvor en population af mulige løsninger udvikler sig for at søge efter en god løsning. Genetiske algoritmer garanterer ikke et optimalt resultat. Metoden blev foreslået i 1975 af [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetiske algoritmer bygger på følgende idéer:

* Gyldige løsninger på problemet kan repræsenteres som **gener**
* **Krydsning** gør det muligt at kombinere to løsninger for at få en ny gyldig løsning
* **Selektion** bruges til at vælge mere optimale løsninger ved hjælp af en **fitnessfunktion**
* **Mutationer** indføres for at destabilisere optimeringen og få os ud af det lokale minimum

Hvis du vil implementere en genetisk algoritme, skal du bruge følgende:

 * At finde en metode til at kode vores problemløsninger ved hjælp af **gener** g&in;&Gamma;
 * På mængden af gener &Gamma; skal vi definere en **fitnessfunktion** fit: &Gamma;&rightarrow;**R**. Lavere funktionsværdier svarer til bedre løsninger.
 * At definere **krydsning** mekanisme til at kombinere to gener for at få en ny gyldig løsning, krydsning: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * At definere **mutation** mekanisme mutate: &Gamma;&rightarrow;&Gamma;.

I mange tilfælde er krydsning og mutation ganske enkle algoritmer, der manipulerer gener som numeriske sekvenser eller bitvektorer.

Den konkrete implementering af en genetisk algoritme kan variere fra tilfælde til tilfælde, men den overordnede struktur er følgende:

1. Vælg en indledende population G&subset;&Gamma;
2. Vælg tilfældigt en af de operationer, der skal udføres på dette trin: krydsning eller mutation
3. **Krydsning**:
  * Vælg tilfældigt to gener g<sub>1</sub>, g<sub>2</sub> &in; G
  * Beregn krydsningen g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Hvis fit(g)<fit(g<sub>1</sub>) eller fit(g)<fit(g<sub>2</sub>) - erstat det tilsvarende gen i populationen med g.
4. **Mutation** - vælg et tilfældigt gen g&in;G og erstat det med mutate(g)
5. Gentag fra trin 2, indtil vi får en tilstrækkelig lille værdi af fit, eller indtil grænsen for antal trin nås.

## Typiske opgaver

Opgaver, der typisk løses med genetiske algoritmer, omfatter:

1. Optimering af tidsplaner
1. Optimal pakning
1. Optimal skæring
1. Fremskynding af udtømmende søgning

## ✍️ Øvelser: Genetiske algoritmer

Fortsæt din læring i følgende notesbøger:

Gå til [denne notesbog](Genetic.ipynb) for at se to eksempler på brug af genetiske algoritmer:

1. Retfærdig fordeling af skatten
1. 8-dronningeproblemet

## Konklusion

Genetiske algoritmer bruges til at løse mange problemer, herunder logistik- og søgeproblemer. Feltet er inspireret af forskning, der forenede emner inden for psykologi og datalogi. 

## 🚀 Udfordring

"Genetiske algoritmer er enkle at implementere, men deres adfærd er svær at forstå." [kilde](https://wikipedia.org/wiki/Genetic_algorithm) Undersøg, hvordan man implementerer en genetisk algoritme, f.eks. til at løse en Sudoku, og forklar, hvordan den fungerer, som en skitse eller et flowdiagram.

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Gennemgang og selvstudium

Se [denne fantastiske video](https://www.youtube.com/watch?v=qv6UVOQ0F44) om, hvordan en computer kan lære at spille Super Mario ved hjælp af neurale netværk, der er trænet med genetiske algoritmer. Vi lærer mere om, hvordan computere lærer at spille spil som dette [i næste afsnit](../22-DeepRL/README.md).

## [Opgave: Diofantisk ligning](Diophantine.ipynb)

Dit mål er at løse en såkaldt **diofantisk ligning** - en ligning med heltalsrødder. Betragt for eksempel ligningen a+2b+3c+4d=30. Du skal finde de heltalsrødder, der opfylder denne ligning.

*Denne opgave er inspireret af [dette indlæg](https://habr.com/post/128704/).*

Tip:

1. Du kan betragte rødderne som værende i intervallet [0;30]
1. Overvej at bruge listen over rodværdier som et gen

Brug [Diophantine.ipynb](Diophantine.ipynb) som udgangspunkt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->