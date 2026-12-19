# Embeddinger

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Da vi trente klassifikatorer basert på BoW eller TF/IDF, arbeidet vi med høytdimensjonale bag-of-words-vektorer med lengde `vocab_size`, og vi konverterte eksplisitt fra lavtdimensjonale posisjonsrepresentasjonsvektorer til sparsomme one-hot-representasjoner. Denne one-hot-representasjonen er imidlertid ikke minneeffektiv. I tillegg behandles hvert ord uavhengig av de andre, det vil si at one-hot-kodede vektorer ikke uttrykker noen semantisk likhet mellom ord.

Tanken bak **embedding** er å representere ord med lavere dimensjonale, tette vektorer som på en eller annen måte gjenspeiler den semantiske betydningen av et ord. Senere skal vi diskutere hvordan vi kan lage meningsfulle ordembeddinger, men foreløpig kan vi tenke på embeddinger som en måte å redusere dimensjonaliteten til en ordvektor på.

Embedding-laget tar altså et ord som inndata og produserer en utgangsvektor med angitt `embedding_size`. På en måte ligner det svært på et `Linear` lag, men i stedet for å ta en one-hot-kodet vektor kan det ta et ordnummer som inndata, slik at vi slipper å lage store one-hot-kodede vektorer.

Ved å bruke et embedding-lag som det første laget i klassifikatornettverket vårt kan vi gå fra en bag-of-words-modell til en **embedding bag** -modell, der vi først konverterer hvert ord i teksten til den tilsvarende embeddingen og deretter beregner en aggregert funksjon over alle disse embeddingene, for eksempel `sum`, `average` eller `max`.  

![Bilde som viser en embedding-klassifikator for fem sekvensord.](../../../../../translated_images/no/embedding-classifier-example.b77f021a7ee67eee.webp)

> Bilde av forfatteren

## ✍️ Øvelser: Embeddinger

Fortsett læringen i følgende notatbøker:
* [Embeddinger med PyTorch](EmbeddingsPyTorch.ipynb)
* [Embeddinger med TensorFlow](EmbeddingsTF.ipynb)

## Semantiske embeddinger: Word2Vec

Embedding-laget lærte å avbilde ord til vektorreprsentasjoner, men denne representasjonen hadde ikke nødvendigvis særlig semantisk betydning. Det hadde vært fint å lære en vektorreprsentasjon der lignende ord eller synonymer tilsvarer vektorer som ligger nær hverandre målt med en eller annen vektoravstand (f.eks. euklidsk avstand).

For å gjøre det må vi forhåndstrene embedding-modellen på en stor tekstsamling på en bestemt måte. En måte å trene semantiske embeddinger på kalles [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Den bygger på to hovedarkitekturer som brukes til å lage en distribuert representasjon av ord:

 - **Kontinuerlig bag-of-words** (CBoW) — i denne arkitekturen trener vi modellen til å forutsi et ord ut fra den omkringliggende konteksten. Gitt n-grammet $(W_{-2},W_{-1},W_0,W_1,W_2)$, er målet for modellen å forutsi $W_0$ ut fra $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** snur CBoW-oppgaven på hodet: den bruker det gjeldende ordet til å forutsi ord i den omkringliggende konteksten.

CBoW er raskere, mens skip-gram er langsommere, men gjør en bedre jobb med å representere sjeldne ord.

![Bilde som viser både CBoW- og Skip-Gram-algoritmene for å konvertere ord til vektorer.](../../../../../translated_images/no/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Bilde fra [denne artikkelen](https://arxiv.org/pdf/1301.3781.pdf)

Forhåndstrente Word2Vec-embeddinger (samt andre lignende modeller, som GloVe,) kan også brukes i stedet for embedding-laget i nevrale nettverk. Vi må imidlertid håndtere ordforrådene, fordi ordforrådet som ble brukt til å forhåndstrene Word2Vec/GloVe sannsynligvis er forskjellig fra ordforrådet i tekstkorpuset vårt. Se på notatbøkene ovenfor for å finne ut hvordan dette problemet kan løses.

## Kontekstuelle embeddinger

En viktig begrensning ved tradisjonelle forhåndstrente embedding-representasjoner, som Word2Vec, er problemet med å skille mellom ulike betydninger av et ord. Selv om forhåndstrente embeddinger kan fange opp noe av betydningen til ord i en kontekst, kodes alle mulige betydninger av et ord inn i den samme embeddingen. Dette kan skape problemer i modeller som bruker embeddingene videre, siden mange ord, som «play», har ulike betydninger avhengig av konteksten de brukes i.

For eksempel har ordet «play» ganske forskjellig betydning i disse to setningene:

- Jeg dro for å se et **teaterstykke** på teateret.
- John vil **leke** med vennene sine.

De forhåndstrente embeddingene ovenfor representerer begge disse betydningene av ordet «play» i den samme embeddingen. For å overvinne denne begrensningen må vi lage embeddinger basert på **språkmodellen**, som er trent på et stort tekstkorpus, og som *vet* hvordan ord kan settes sammen i ulike kontekster. En diskusjon av kontekstuelle embeddinger ligger utenfor omfanget av denne veiledningen, men vi kommer tilbake til dem når vi snakker om språkmodeller senere i kurset.

## Konklusjon

I denne leksjonen lærte du hvordan du kan lage og bruke embedding-lag i TensorFlow og PyTorch for bedre å gjenspeile ordenes semantiske betydninger.

## 🚀 Utfordring

Word2Vec har blitt brukt til noen interessante bruksområder, blant annet til å generere sangtekster og poesi. Ta en titt på [denne artikkelen](https://www.politetype.com/blog/word2vec-color-poems) som går gjennom hvordan forfatteren brukte Word2Vec til å generere poesi. Se også [denne videoen av Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) for å få en annen forklaring på teknikken. Prøv deretter å bruke disse teknikkene på ditt eget tekstkorpus, kanskje hentet fra Kaggle.

## Valgfritt tillegg: Sammenlign embeddinger på din egen datamaskin

Hvis du vil se en moderne embedding-modell ved siden av en enkel bag-of-words-modell, kan du prøve det valgfrie [Sammenlign embeddinger med en lokal modell](../../X-Extras/X4-Embeddings/README.md) laboratoriet. Det kjører en liten modell med Foundry Local på din egen datamaskin, krever ingen konto eller nøkkel og laster bare ned omtrent 495 MB hvis du samtykker. Ingenting annet i kurset er avhengig av det.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Repetisjon og selvstudium

Les denne artikkelen om Word2Vec: [Effektiv estimering av ordrepresentasjoner i vektorrom](https://arxiv.org/pdf/1301.3781.pdf)

## [Oppgave: Notatbøker](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->