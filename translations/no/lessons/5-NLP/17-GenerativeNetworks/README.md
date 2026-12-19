# Generative nettverk

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rekurrente nevrale nettverk (RNN-er) og deres gatede cellevarianter, som Long Short Term Memory-celler (LSTM-er) og Gated Recurrent Units (GRU-er) gir en mekanisme for språkmodellering ved at de kan lære ordrekkefølge og gi prediksjoner for det neste ordet i en sekvens. Dette gjør at vi kan bruke RNN-er til **generative oppgaver**, som vanlig tekstgenerering, maskinoversettelse og til og med bildeteksting.

> ✅ Tenk på alle gangene du har hatt nytte av generative oppgaver, for eksempel tekstfullføring mens du skriver. Undersøk favorittapplikasjonene dine for å finne ut om de bruker RNN-er.

I RNN-arkitekturen vi diskuterte i forrige enhet, produserte hver RNN-enhet den neste skjulte tilstanden som et resultat. Vi kan imidlertid også legge til et nytt resultat til hver rekurrent enhet, slik at vi kan produsere en **sekvens** (som har samme lengde som den opprinnelige sekvensen). I tillegg kan vi bruke RNN-enheter som ikke mottar et inndata ved hvert trinn, men bare tar en innledende tilstandsvektor og deretter produserer en sekvens av utdata.

Dette gir ulike nevrale arkitekturer, som vist på bildet nedenfor:

![Bilde som viser vanlige mønstre for rekurrente nevrale nettverk.](../../../../../translated_images/no/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Bilde fra blogginnlegget [Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) av [Andrej Karpaty](http://karpathy.github.io/)

* **Én-til-én** er et tradisjonelt nevralt nettverk med ett inndata og ett utdata
* **Én-til-mange** er en generativ arkitektur som tar én inndataverdi og genererer en sekvens av utdata. Hvis vi for eksempel vil trene et **bildetekstings** nettverk som skal produsere en tekstlig beskrivelse av et bilde, kan vi bruke et bilde som inndata, sende det gjennom et CNN for å hente ut den skjulte tilstanden og deretter la en rekurrent kjede generere bildeteksten ord for ord
* **Mange-til-én** tilsvarer RNN-arkitekturene vi beskrev i forrige enhet, for eksempel tekstklassifisering
* **Mange-til-mange**, eller **sekvens-til-sekvens** tilsvarer oppgaver som **maskinoversettelse**, der den første RNN-en samler all informasjon fra inndatasekvensen i den skjulte tilstanden, og en annen RNN-kjede ruller ut denne tilstanden til utdatasekvensen.

I denne enheten skal vi fokusere på enkle generative modeller som hjelper oss med å generere tekst. For enkelhets skyld bruker vi tokenisering på tegnnivå.

Vi skal trene denne RNN-en til å generere tekst trinn for trinn. Ved hvert trinn tar vi en sekvens med tegn med lengden `nchars`, og ber nettverket generere det neste utdata-tegnet for hvert inndatategn:

![Bilde som viser et eksempel på at en RNN genererer ordet «HELLO».](../../../../../translated_images/no/rnn-generate.56c54afb52f9781d.webp)

Når vi genererer tekst (under inferens), starter vi med en **ledetekst**, som sendes gjennom RNN-celler for å generere en mellomliggende tilstand. Genereringen starter deretter fra denne tilstanden. Vi genererer ett tegn om gangen og sender tilstanden og det genererte tegnet til en annen RNN-celle for å generere det neste tegnet, helt til vi har generert nok tegn.

<img src="../../../../../translated_images/no/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Bilde av forfatteren

## ✍️ Øvelser: Generative nettverk

Fortsett læringen i følgende notatbøker:

* [Generative nettverk med PyTorch](GenerativePyTorch.ipynb)
* [Generative nettverk med TensorFlow](GenerativeTF.ipynb)

## Myk tekstgenerering og temperatur

Utdataene fra hver RNN-celle er en sannsynlighetsfordeling over tegn. Hvis vi alltid velger tegnet med høyest sannsynlighet som det neste tegnet i den genererte teksten, kan teksten ofte bli «fastlåst» i de samme tegnsekvensene om og om igjen, som i dette eksemplet:

```
today of the second the company and a second the company ...
```

Men hvis vi ser på sannsynlighetsfordelingen for det neste tegnet, kan det hende at forskjellen mellom noen av de høyeste sannsynlighetene ikke er stor, for eksempel kan ett tegn ha sannsynligheten 0,2, et annet 0,19 og så videre. Når vi for eksempel ser etter det neste tegnet i sekvensen '*play*', kan det neste tegnet like gjerne være et mellomrom som **e** (som i ordet *player*).

Dette får oss til å konkludere med at det ikke alltid er «rettferdig» å velge tegnet med høyere sannsynlighet, fordi det nest mest sannsynlige tegnet fortsatt kan føre til meningsfull tekst. Det er bedre å **trekke** tegn fra sannsynlighetsfordelingen som nettverksutdataene gir. Vi kan også bruke en parameter, **temperatur**, som gjør sannsynlighetsfordelingen flatere hvis vi vil legge til mer tilfeldighet, eller brattere hvis vi vil holde oss mer til tegnene med høyest sannsynlighet.

Utforsk hvordan denne myke tekstgenereringen er implementert i notatbøkene som er lenket til ovenfor.

## Konklusjon

Selv om tekstgenerering kan være nyttig i seg selv, ligger de største fordelene i muligheten til å generere tekst med RNN-er fra en innledende egenskapsvektor. Tekstgenerering brukes for eksempel som en del av maskinoversettelse (sekvens-til-sekvens, der tilstandsvektoren fra *koderen* brukes til å generere eller *dekode* den oversatte meldingen), eller til å generere en tekstlig beskrivelse av et bilde (der egenskapsvektoren kommer fra en CNN-ekstraktor).

## 🚀 Utfordring

Ta noen leksjoner om dette emnet på Microsoft Learn

* Tekstgenerering med [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Repetisjon og selvstudium

Her er noen artikler som kan utvide kunnskapen din

* Ulike tilnærminger til tekstgenerering med Markov-kjede, LSTM og GPT-2: [blogginnlegg](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Eksempel på tekstgenerering i [Keras-dokumentasjonen](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Oppgave](lab/README.md)

Vi har sett hvordan man genererer tekst tegn for tegn. I laboratorieoppgaven skal du utforske tekstgenerering på ordnivå.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->