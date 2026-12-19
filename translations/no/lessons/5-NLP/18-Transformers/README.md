# Oppmerksomhetsmekanismer og transformere

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Et av de viktigste problemene innen NLP er **maskinoversettelse**, en grunnleggende oppgave som ligger til grunn for verktøy som Google Translate. I denne delen fokuserer vi på maskinoversettelse, eller mer generelt på enhver *sekvens-til-sekvens-* oppgave (som også kalles **setningstransduksjon**).

Med RNN-er implementeres sekvens-til-sekvens med to tilbakevendende nettverk, der ett nettverk, **koderen**, komprimerer en inndatasekvens til en skjult tilstand, mens et annet nettverk, **dekoderen**, ruller ut denne skjulte tilstanden til et oversatt resultat. Denne tilnærmingen har et par problemer:

* Den siste tilstanden til koderens nettverk har vanskelig for å huske begynnelsen av en setning, noe som fører til dårlig modellkvalitet for lange setninger
* Alle ordene i en sekvens har samme innvirkning på resultatet. I virkeligheten har imidlertid bestemte ord i inndatasekvensen ofte større innvirkning på sekvensielle utdata enn andre.

**Oppmerksomhetsmekanismer** gjør det mulig å vekte den kontekstuelle betydningen av hver inndatavektor for hver utgangsprediksjon i RNN-et. Dette implementeres ved å opprette snarveier mellom mellomliggende tilstander i inndata-RNN-et og utdata-RNN-et. På denne måten tar vi, når vi genererer utgangssymbolet y<sub>t</sub>, hensyn til alle skjulte inndata-tilstander h<sub>i</sub>, med ulike vektkoeffisienter &alpha;<sub>t,i</sub>.

![Bilde som viser en kodermodell/med dekoder og et additivt oppmerksomhetslag](../../../../../translated_images/no/encoder-decoder-attention.7a726296894fb567.webp)

> Modellen med koder og dekoder med additiv oppmerksomhetsmekanisme i [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), sitert fra [dette blogginnlegget](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Oppmerksomhetsmatrisen {&alpha;<sub>i,j</sub>} vil representere graden av hvor mye bestemte inndataord bidrar til genereringen av et gitt ord i utdataene. Nedenfor er et eksempel på en slik matrise:

![Bilde som viser en eksempeljustering funnet av RNNsearch-50, hentet fra Bahdanau – arviz.org](../../../../../translated_images/no/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figur fra [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig. 3)

Oppmerksomhetsmekanismer står for mye av den nåværende eller nærmest toppmoderne ytelsen innen NLP. Bruk av oppmerksomhet øker imidlertid antallet modellparametere betydelig, noe som førte til skaleringsproblemer med RNN-er. En viktig begrensning for skalering av RNN-er er at modellenes tilbakevendende natur gjør det utfordrende å gruppere data i batcher og parallellisere treningen. I et RNN må hvert element i en sekvens behandles i rekkefølge, noe som betyr at det ikke enkelt kan parallelliseres.

![En koder leser kinesiske tegn, mens en dekoder produserer den engelske frasen «Knowledge is power».](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figur fra [Googles blogg](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Innføringen av oppmerksomhetsmekanismer kombinert med denne begrensningen førte til opprettelsen av Transformer-modellene vi kjenner og bruker i dag, fra BERT (2018) til GPT-familien av store språkmodeller.

## Transformer-modeller

En av hovedideene bak transformere er å unngå RNN-enes sekvensielle natur og lage en modell som kan parallelliseres under trening. Dette oppnås ved å implementere to ideer:

* posisjonskoding
* bruk av selvoppmerksomhet for å fange opp mønstre i stedet for RNN-er (eller CNN-er) (derfor heter artikkelen som introduserer transformere *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Posisjonskoding/Innebygging

Ideen bak posisjonskoding er følgende. 
1. Når vi bruker RNN-er, representeres tokenenes relative posisjon av antallet steg, og trenger derfor ikke representeres eksplisitt. 
2. Når vi derimot går over til oppmerksomhet, må vi kjenne til tokenenes relative posisjoner i en sekvens. 
3. For å få posisjonskoding utvider vi sekvensen av token med en sekvens av tokenposisjoner i sekvensen (dvs. en sekvens med tallene 0, 1, 2, ...; figuren nedenfor begynner å telle fra 1, som fungerer på samme måte).
4. Deretter blander vi tokenposisjonen med en tokeninnebyggingsvektor. For å gjøre posisjonen (heltallet) om til en vektor kan vi bruke ulike tilnærminger:

* Trenbar innebygging, på samme måte som tokeninnebygging. Dette er tilnærmingen vi bruker her. Vi legger innebyggingslag oppå både tokenene og posisjonene deres, slik at vi får innebyggingsvektorer med samme dimensjoner, som vi deretter legger sammen.
* Fast posisjonskodingsfunksjon, slik det ble foreslått i den opprinnelige artikkelen.

<img src="../../../../../translated_images/no/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Bilde av forfatteren

Resultatet vi får med posisjonsinnebygging representerer både det opprinnelige tokenet og dets posisjon i en sekvens.

### Flerhodet selvoppmerksomhet

Deretter må vi fange opp noen mønstre i sekvensen vår. For å gjøre dette bruker transformere en **selvoppmerksomhets-** mekanisme, som i hovedsak er oppmerksomhet brukt på samme sekvens som inndata og utdata. Ved å bruke selvoppmerksomhet kan vi ta hensyn til **konteksten** i setningen og se hvilke ord som er knyttet til hverandre. For eksempel kan vi se hvilke ord det vises til gjennom koreferanser, som *det*, og også ta konteksten med i betraktningen:

![I «The animal didn't cross the street because it was too tired» er oppmerksomheten fra «it» sterkest på «animal». Når «tired» endres til «wide», er den sterkest på «street».](../../../../../translated_images/no/CoreferenceResolution.861924d6d384a7d6.webp)

> Bilde fra [Google-bloggen](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

I transformere bruker vi **flerhodet oppmerksomhet** for å gi nettverket mulighet til å fange opp flere ulike typer avhengigheter, f.eks. langvarige kontra kortvarige ordrelasjoner, koreferanse kontra noe annet osv.

[TensorFlow-notatboken](TransformersTF.ipynb) inneholder flere detaljer om implementeringen av transformerlager.

### Koder-dekoder-oppmerksomhet

I transformere brukes oppmerksomhet på to steder:

* Fange opp mønstre i inndatateksten ved hjelp av selvoppmerksomhet
* Utføre sekvensoversettelse – dette er oppmerksomhetslaget mellom koderen og dekoderen.

Koder-dekoder-oppmerksomhet ligner svært på oppmerksomhetsmekanismen som brukes i RNN-er, slik det ble beskrevet i begynnelsen av denne delen. Dette animerte diagrammet forklarer hvilken rolle koder-dekoder-oppmerksomhet spiller.

![Animert GIF som viser hvordan evalueringene utføres i transformermodeller.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Siden hver inndataposisjon tilordnes uavhengig til hver utposisjon, kan transformere parallellisere bedre enn RNN-er. Dette gjør det mulig å lage mye større og mer uttrykksfulle språkmodeller. Hvert oppmerksomhetshode kan brukes til å lære ulike relasjoner mellom ord, noe som forbedrer nedstrømsoppgaver innen naturlig språkbehandling.

## BERT

**BERT** (Bidireksjonale koderepresentasjoner fra transformere) er et svært stort transformernettverk med flere lag, med 12 lag for *BERT-base*, og 24 for *BERT-large*. Modellen forhåndstrenes først på et stort tekstkorpus (Wikipedia + bøker) ved hjelp av uovervåket trening (prediksjon av maskerte ord i en setning). Under forhåndstreningen tilegner modellen seg betydelig språkforståelse, som deretter kan utnyttes med andre datasett ved hjelp av finjustering. Denne prosessen kalles **overføringslæring**.

![BERT mottar en setning med et maskert ord og predikerer ordet ut fra utdataene ved den maskerte posisjonen.](../../../../../translated_images/no/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Bilde [kilde](http://jalammar.github.io/illustrated-bert/)

## ✍️ Øvelser: Transformere

Fortsett læringen i følgende notatbøker:

* [Transformere i PyTorch](TransformersPyTorch.ipynb)
* [Transformere i TensorFlow](TransformersTF.ipynb)

## Konklusjon

I denne leksjonen lærte du om transformere og oppmerksomhetsmekanismer, som alle er viktige verktøy i NLP-verktøykassen. Det finnes mange varianter av transformere, blant annet BERT, DistilBERT, BigBird og GPT, som kan finjusteres. Pakken [HuggingFace](https://github.com/huggingface/) tilbyr et repositorium for trening av mange av disse arkitekturene med PyTorch. Transformers v5 støtter ikke lenger TensorFlow, så [TensorFlow-notatboken](TransformersTF.ipynb) implementerer en transformerblokk med Keras og bruker ikke Hugging Face-modeller.

## 🚀 Utfordring

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Repetisjon og selvstudium

* [Blogginnlegg](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), som forklarer den klassiske [Attention is all you need](https://arxiv.org/abs/1706.03762) -artikkelen om transformere.
* [En serie blogginnlegg](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) om transformere, som forklarer arkitekturen i detalj.

## [Oppgave](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->