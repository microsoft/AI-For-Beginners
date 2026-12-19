# Å representere tekst som tensorer

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Tekstklassifisering

Gjennom den første delen av denne seksjonen vil vi fokusere på **tekstklassifisering** oppgaven. Vi skal bruke [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) Datasettet, som inneholder nyhetsartikler som den følgende:

* Kategori: Sci/Tech
* Tittel: Ky. Company Wins Grant to Study Peptides (AP)
* Brødtekst: AP – Et selskap grunnlagt av en kjemiforsker ved University of Louisville fikk et tilskudd til å utvikle...

Målet vårt er å klassifisere nyhetsartikkelen i én av kategoriene basert på teksten.

## Representasjon av tekst

Hvis vi vil løse oppgaver innen naturlig språkbehandling (NLP) med nevrale nettverk, trenger vi en måte å representere tekst som tensorer på. Datamaskiner representerer allerede teksttegn som tall som kobles til skrifttyper på skjermen, ved hjelp av kodinger som ASCII eller UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/no/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Bildekilde](https://www.seobility.net/en/wiki/ASCII)

Som mennesker forstår vi hva hver bokstav **representerer**, og hvordan alle tegnene sammen danner ordene i en setning. Datamaskiner har imidlertid ikke en slik forståelse i seg selv, og et nevralt nettverk må lære betydningen under treningen.

Derfor kan vi bruke ulike tilnærminger når vi representerer tekst:

* **Representasjon på tegnnivå**, der vi representerer tekst ved å behandle hvert tegn som et tall. Hvis vi har *C* ulike tegn i tekstkorpuset vårt, vil ordet *Hello* bli representert av en tensor på 5 ×*C* . Hver bokstav vil tilsvare en kolonne i tensoren, med én-til-koding.
* **Representasjon på ordnivå**, der vi oppretter et **ordforråd** med alle ordene i teksten vår, og deretter representerer ordene med én-til-koding. Denne tilnærmingen er på en måte bedre, fordi hver bokstav i seg selv ikke har særlig mye mening, og vi forenkler dermed oppgaven for det nevrale nettverket ved å bruke semantiske begreper på et høyere nivå – ord. Men siden ordboken er så stor, må vi håndtere glisne tensorer med høy dimensjonalitet.

Uansett representasjonsmåte må vi først konvertere teksten til en sekvens av **tokener**, der hvert token enten er et tegn, et ord eller noen ganger til og med en del av et ord. Deretter konverterer vi tokenet til et tall, vanligvis ved hjelp av et **ordforråd**, og dette tallet kan mates inn i et nevralt nettverk med én-til-koding.

## N-grammer

I naturlig språk kan den nøyaktige betydningen av ord bare fastslås ut fra sammenhengen. Betydningen av for eksempel *nevralt nettverk* og *nettverk for fiske* er helt forskjellig. En måte å ta hensyn til dette på er å bygge modellen vår på ordpar og behandle ordpar som egne ordforrådstokener. På denne måten vil setningen *Jeg liker å dra på fisketur* bli representert av følgende sekvens med tokener: *Jeg liker*, *liker å*, *å dra*, *dra på fisketur*. Problemet med denne tilnærmingen er at ordboken vokser betydelig, og kombinasjoner som *dra på fisketur* og *dra på shopping* representeres av ulike tokener som ikke deler noen semantisk likhet, til tross for at de har samme verb.  

I noen tilfeller kan vi også vurdere å bruke tri-grammer – kombinasjoner av tre ord. Denne tilnærmingen kalles derfor ofte **n-grammer**. Det gir også mening å bruke n-grammer sammen med representasjon på tegnnivå. Da vil n-grammene omtrent tilsvare ulike stavelser.

## Ordpose og TF/IDF

Når vi løser oppgaver som tekstklassifisering, må vi kunne representere tekst som én vektor med fast størrelse, som vi bruker som inndata til den siste, fullt tilkoblede klassifikatoren. En av de enkleste måtene å gjøre dette på er å kombinere representasjonene av alle enkeltord, for eksempel ved å legge dem sammen. Hvis vi legger sammen én-til-kodingene for hvert ord, får vi en frekvensvektor som viser hvor mange ganger hvert ord forekommer i teksten. En slik representasjon av tekst kalles **ordpose** (BoW).

<img src="../../../../../translated_images/no/bow.3811869cff59368d.webp" width="90%"/>

> Bilde av forfatteren

En BoW-representasjon viser i hovedsak hvilke ord som forekommer i teksten og hvor ofte de forekommer, noe som faktisk kan være en god indikasjon på hva teksten handler om. For eksempel vil en nyhetsartikkel om politikk sannsynligvis inneholde ord som *president* og *land*, mens en vitenskapelig publikasjon kan inneholde ord som *kollider*, *oppdaget*, og så videre. Ordfrekvenser kan altså ofte være en god indikator på innholdet i en tekst.

Problemet med BoW er at enkelte vanlige ord, som *og*, *er*, og så videre, forekommer i de fleste tekster og har de høyeste frekvensene, slik at de skjuler ordene som faktisk er viktige. Vi kan redusere betydningen av disse ordene ved å ta hensyn til hvor ofte de forekommer i hele dokumentsamlingen. Dette er hovedideen bak TF/IDF-tilnærmingen, som dekkes mer detaljert i notatbøkene som følger med denne leksjonen.

Ingen av disse tilnærmingene kan imidlertid fullt ut ta hensyn til tekstens **semantikk** . Vi trenger kraftigere modeller av nevrale nettverk for å gjøre dette, og dem skal vi diskutere senere i denne seksjonen.

## ✍️ Øvelser: Tekstrepresentasjon

Fortsett læringen i følgende notatbøker:

* [Tekstrepresentasjon med PyTorch](TextRepresentationPyTorch.ipynb)
* [Tekstrepresentasjon med TensorFlow](TextRepresentationTF.ipynb)

## Konklusjon

Så langt har vi studert teknikker som kan tilordne ulike ord en vekt basert på frekvens. De kan imidlertid ikke representere betydning eller rekkefølge. Som den kjente lingvisten J. R. Firth sa i 1935: «Den fullstendige betydningen av et ord er alltid kontekstavhengig, og ingen studie av betydning utenom konteksten kan tas på alvor.» Senere i kurset skal vi lære hvordan vi kan fange opp kontekstuell informasjon fra tekst ved hjelp av språkmodellering.

## 🚀 Utfordring

Prøv noen andre øvelser med ordposer og ulike datamodeller. Du kan få inspirasjon fra denne [konkurransen på Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Repetisjon og selvstudium

Øv på ferdighetene dine med tekstinnbygginger og ordposeteknikker på [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Oppgave: Notatbøker](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->