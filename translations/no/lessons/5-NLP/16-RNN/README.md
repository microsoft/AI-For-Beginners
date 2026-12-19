# Rekurrente nevrale nettverk

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/31)

I de foregående delene har vi brukt rike semantiske representasjoner av tekst og en enkel lineær klassifikator oppå embeddingene. Denne arkitekturen fanger opp den samlede betydningen av ordene i en setning, men tar ikke hensyn til **rekkefølgen** på ordene, fordi aggregeringsoperasjonen oppå embeddingene fjernet denne informasjonen fra originalteksten. Siden disse modellene ikke kan modellere ordrekkefølge, kan de ikke løse mer komplekse eller tvetydige oppgaver som tekstgenerering eller spørsmålsbesvarelse.

For å fange opp betydningen av tekstsekvenser må vi bruke en annen arkitektur for nevrale nettverk, som kalles et **rekurrent nevralt nettverk**, eller RNN. I et RNN sender vi setningen gjennom nettverket ett symbol om gangen, og nettverket produserer en **tilstand**, som vi deretter sender tilbake til nettverket sammen med det neste symbolet.

![RNN](../../../../../translated_images/no/rnn.27f5c29c53d727b5.webp)

> Bilde av forfatteren

Gitt inndatasekvensen av tokener X<sub>0</sub>,...,X<sub>n</sub>, oppretter RNN en sekvens med blokker av nevrale nettverk og trener denne sekvensen ende til ende ved hjelp av backpropagation. Hver nettverksblokk tar inn et par (X<sub>i</sub>,S<sub>i</sub>) som inndata, og produserer S<sub>i+1</sub> som resultat. Den endelige tilstanden S<sub>n</sub> eller (utdata Y<sub>n</sub>) sendes til en lineær klassifikator for å produsere resultatet. Alle nettverksblokkene deler de samme vektene og trenes ende til ende med én omgang backpropagation.

Fordi tilstandsvektorene S<sub>0</sub>,...,S<sub>n</sub> sendes gjennom nettverket, kan det lære sekvensielle avhengigheter mellom ord. For eksempel kan det lære å negere bestemte elementer i tilstandsvektoren når ordet *ikke* dukker opp et sted i sekvensen, slik at det oppstår en negasjon.

> ✅ Siden vektene til alle RNN-blokkene i bildet over er delt, kan det samme bildet representeres som én blokk (til høyre) med en rekurrent tilbakekoblingssløyfe, som sender nettverkets utgangstilstand tilbake til inndataene.

## Oppbygningen av en RNN-celle

La oss se hvordan en enkel RNN-celle er organisert. Den tar inn den forrige tilstanden S<sub>i-1</sub> og det gjeldende symbolet X<sub>i</sub> som inndata, og skal produsere utgangstilstanden S<sub>i</sub> (og noen ganger er vi også interessert i en annen utdata Y<sub>i</sub>, slik tilfellet er med generative nettverk).

En enkel RNN-celle inneholder to vektmatriser: Den ene transformerer et inndatasymbol (la oss kalle den W), og den andre transformerer en inndatatilstand (H). I dette tilfellet beregnes nettverkets utdata slik &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), der &sigma; er aktiveringsfunksjonen, og b er en ekstra bias.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/no/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Bilde av forfatteren

I mange tilfeller sendes inndatatokener gjennom et embeddinglag før de går inn i RNN-et, for å redusere dimensjonaliteten. I dette tilfellet, hvis dimensjonen til inndatavektorene er *emb_size*, og tilstandsvektoren er *hid_size* – er størrelsen på W *emb_size*&times;*hid_size*, og størrelsen på H *hid_size*&times;*hid_size*.

## Long Short-Term Memory (LSTM)

Et av hovedproblemene med klassiske RNN-er er det såkalte problemet med **forsvinnende gradienter** . Fordi RNN-er trenes ende til ende i én omgang med backpropagation, er det vanskelig å propagere feilen tilbake til de første lagene i nettverket. Dermed kan ikke nettverket lære sammenhenger mellom tokener som ligger langt fra hverandre. En måte å unngå dette problemet på er å innføre **eksplisitt tilstandsstyring** ved å bruke såkalte **porter**. Det finnes to velkjente arkitekturer av denne typen: **Long Short-Term Memory** (LSTM) og **Gated Relay Unit** (GRU).

![Bilde som viser et eksempel på en Long Short-Term Memory-celle](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Bildekilde mangler

LSTM-nettverket er organisert på en måte som ligner på RNN, men det er to tilstander som sendes fra lag til lag: selve tilstanden C og den skjulte vektoren H. I hver enhet settes den skjulte vektoren H<sub>i</sub> sammen med inndata X<sub>i</sub>, og de styrer hva som skjer med tilstanden C via **porter**. Hver port er et nevralt nettverk med sigmoid-aktivering (og utdata i intervallet [0,1]), som kan betraktes som en bitvis maske når den multipliseres med tilstandsvektoren. Følgende porter finnes (fra venstre mot høyre i bildet over):

* Den **glemmeporten** tar inn en skjult vektor og avgjør hvilke komponenter i vektoren C vi skal glemme, og hvilke vi skal sende videre.
* Inndataporten **tar** informasjon fra inndata- og de skjulte vektorene og legger den inn i tilstanden.
* Utdataporten **transformerer** tilstanden gjennom et lineært lag med *tanh* -aktivering, og velger deretter noen av komponentene ved hjelp av en skjult vektor H<sub>i</sub> for å produsere en ny tilstand C<sub>i+1</sub>.

Komponenter i tilstanden C kan betraktes som flagg som kan slås av og på. Når vi for eksempel støter på et navn som *Alice* i sekvensen, kan vi anta at det viser til en kvinnelig karakter og heve flagget i tilstanden som angir at setningen inneholder et hunkjønnsord. Når vi senere støter på uttrykk som *og Tom*, hever vi flagget som angir at vi har et substantiv i flertall. Ved å manipulere tilstanden kan vi altså holde styr på de grammatiske egenskapene til ulike deler av setningen.

> ✅ En utmerket ressurs for å forstå hvordan LSTM fungerer internt, er denne flotte artikkelen [Forstå LSTM-nettverk](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) av Christopher Olah.

## Toveis RNN-er og RNN-er med flere lag

Vi har diskutert rekurrente nettverk som opererer i én retning, fra begynnelsen av en sekvens til slutten. Det virker naturlig, siden det ligner på måten vi leser og lytter til tale på. Men i mange praktiske tilfeller har vi tilfeldig tilgang til inndatasekvensen, og da kan det være fornuftig å utføre rekurrent beregning i begge retninger. Slike nettverk kalles **toveis** RNN-er. Når vi arbeider med et toveis nettverk, trenger vi to skjulte tilstandsvektorer, én for hver retning.

Et rekurrent nettverk, enten det er enveis eller toveis, fanger opp bestemte mønstre i en sekvens og kan lagre dem i en tilstandsvektor eller sende dem videre til utdataene. Som med konvolusjonsnettverk kan vi bygge et nytt rekurrent lag oppå det første for å fange opp mønstre på et høyere nivå og bygge videre på mønstrene på lavt nivå som det første laget har hentet ut. Dette leder oss til begrepet **RNN med flere lag** som består av to eller flere rekurrente nettverk, der utdataene fra det foregående laget sendes videre til neste lag som inndata.

![Bilde som viser et RNN med flere Long Short-Term Memory-lag](../../../../../translated_images/no/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Bildet er hentet fra [dette flotte innlegget](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) av Fernando López*

## ✍️ Øvelser: Embeddings

Fortsett læringen i følgende notatbøker:

* [RNN-er med PyTorch](RNNPyTorch.ipynb)
* [RNN-er med TensorFlow](RNNTF.ipynb)

## Konklusjon

I denne enheten har vi sett at RNN-er kan brukes til sekvensklassifisering, men de kan faktisk håndtere mange flere oppgaver, som tekstgenerering, maskinoversettelse og annet. Vi skal se nærmere på disse oppgavene i neste enhet.

## 🚀 Utfordring

Les litt faglitteratur om LSTM-er, og se nærmere på bruksområdene deres:

- [Grid Long Short-Term Memory](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Vis, fokuser og fortell: bildetekster med nevrale nettverk
generert med visuell oppmerksomhet](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Repetisjon og selvstudium

- [Forstå LSTM-nettverk](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) av Christopher Olah.

## [Oppgave: Notatbøker](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->