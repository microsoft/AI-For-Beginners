# Genetiske algoritmer

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Genetiske algoritmer** (GA) er basert på en **evolusjonær tilnærming** til kunstig intelligens, der en populasjon av kandidatløsninger utvikler seg for å lete etter en god løsning. Genetiske algoritmer garanterer ikke et optimalt resultat. Metoden ble foreslått i 1975 av [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Genetiske algoritmer bygger på følgende ideer:

* Gyldige løsninger på problemet kan representeres som **gener**
* **Kryssing** lar oss kombinere to løsninger for å få en ny, gyldig løsning
* **Utvelgelse** brukes til å velge mer optimale løsninger ved hjelp av en **fitnessfunksjon**
* **Mutasjoner** innføres for å destabilisere optimaliseringen og få oss ut av det lokale minimumet

Hvis du vil implementere en genetisk algoritme, trenger du følgende:

 * Å finne en metode for å kode problemløsningene våre ved hjelp av **gener** g&in;&Gamma;
 * På mengden av gener &Gamma; må vi definere en **fitnessfunksjon** fit: &Gamma;&rightarrow;**R**. Mindre funksjonsverdier tilsvarer bedre løsninger.
 * Å definere en **kryssings** mekanisme for å kombinere to gener og få et nytt, gyldig gen crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Å definere en **mutasjons** mekanisme mutate: &Gamma;&rightarrow;&Gamma;.

I mange tilfeller er kryssing og mutasjon ganske enkle algoritmer for å manipulere gener som numeriske sekvenser eller bitvektorer.

Den konkrete implementasjonen av en genetisk algoritme kan variere fra tilfelle til tilfelle, men den overordnede strukturen er som følger:

1. Velg en innledende populasjon G&subset;&Gamma;
2. Velg tilfeldig én av operasjonene som skal utføres i dette trinnet: kryssing eller mutasjon
3. **Kryssing**:
  * Velg tilfeldig to gener g<sub>1</sub>, g<sub>2</sub> &in; G
  * Beregn kryssingen g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Hvis fit(g)<fit(g<sub>1</sub>) eller fit(g)<fit(g<sub>2</sub>) – erstatt det tilsvarende genet i populasjonen med g.
4. **Mutasjon** – velg et tilfeldig gen g&in;G og erstatt det med mutate(g)
5. Gjenta fra trinn 2 til vi får en tilstrekkelig liten verdi av fit, eller til grensen for antall trinn er nådd.

## Typiske oppgaver

Oppgaver som typisk løses med genetiske algoritmer, omfatter:

1. Optimalisering av tidsplaner
1. Optimal pakking
1. Optimal skjæring
1. Raskere uttømmende søk

## ✍️ Øvelser: Genetiske algoritmer

Fortsett læringen i følgende notatbøker:

Gå til [denne notatboken](Genetic.ipynb) for å se to eksempler på bruk av genetiske algoritmer:

1. Rettferdig fordeling av skatten
1. 8-dronningersproblemet

## Konklusjon

Genetiske algoritmer brukes til å løse mange problemer, blant annet logistikk- og søkeproblemer. Fagfeltet er inspirert av forskning som forente emner innen psykologi og informatikk. 

## 🚀 Utfordring

«Genetiske algoritmer er enkle å implementere, men det er vanskelig å forstå hvordan de oppfører seg.» [kilde](https://wikipedia.org/wiki/Genetic_algorithm) Undersøk en implementasjon av en genetisk algoritme, for eksempel for å løse en Sudoku-oppgave, og forklar hvordan den fungerer i form av en skisse eller et flytskjema.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Repetisjon og selvstudium

Se [denne flotte videoen](https://www.youtube.com/watch?v=qv6UVOQ0F44) om hvordan en datamaskin kan lære å spille Super Mario ved hjelp av nevrale nettverk trent med genetiske algoritmer. Vi skal lære mer om hvordan datamaskiner kan lære å spille slike spill [i neste del](../22-DeepRL/README.md).

## [Oppgave: Diofantisk ligning](Diophantine.ipynb)

Målet ditt er å løse det som kalles en **diofantisk ligning** – en ligning med heltallige røtter. Se for eksempel på ligningen a+2b+3c+4d=30. Du må finne heltallsrøttene som oppfyller denne ligningen.

*Denne oppgaven er inspirert av [dette innlegget](https://habr.com/post/128704/).*

Tips:

1. Du kan la røttene ligge i intervallet [0;30]
1. Du kan bruke en liste med rotverdier som gen

Bruk [Diophantine.ipynb](Diophantine.ipynb) som utgangspunkt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->