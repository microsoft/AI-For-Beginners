# Rammeverk for nevrale nettverk

Som vi allerede har lært, må vi gjøre to ting for å kunne trene nevrale nettverk effektivt:

* Utføre operasjoner på tensorer, for eksempel multiplisere og addere, og beregne funksjoner som sigmoid eller softmax
* Beregne gradientene til alle uttrykk for å kunne utføre gradientnedstigningsoptimalisering

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Selv om `numpy` biblioteket kan gjøre den første delen, trenger vi en mekanisme for å beregne gradienter. I [rammeverket vårt](../04-OwnFramework/OwnFramework.ipynb) som vi utviklet i forrige del, måtte vi programmere alle deriverte funksjoner manuelt i `backward` metoden, som utfører backpropagation. Ideelt sett bør et rammeverk gi oss muligheten til å beregne gradienter for *hvilket som helst uttrykk* som vi kan definere.

En annen viktig ting er å kunne utføre beregninger på GPU eller andre spesialiserte beregningsenheter, for eksempel [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Trening av dype nevrale nettverk krever *mange* beregninger, og det er svært viktig å kunne parallellisere disse beregningene på GPU-er.

> ✅ Å **parallellisere** en beregning betyr å utføre uavhengige deler samtidig, for eksempel på mange prosesseringsenheter i en GPU eller på tvers av flere enheter.

To mye brukte rammeverk for nevrale nettverk er [TensorFlow](https://www.tensorflow.org/) og [PyTorch](https://pytorch.org/). Begge tilbyr tensoroperasjoner og automatisk derivasjon. [Keras](https://keras.io/keras_3/) tilbyr API-er på et høyere nivå for modellbygging og trening; Keras 3 kan bruke TensorFlow, PyTorch eller JAX som backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) tilbyr verktøy på høyere nivå for trening med PyTorch.

API på lavt nivå | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API på høyt nivå| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 kan også kjøres på PyTorch eller JAX, så denne tabellen viser den vanlige kombinasjonen, ikke den eneste muligheten.

**API-er på lavt nivå** i begge rammeverkene lar deg bygge såkalte **beregningsgrafer**. Denne grafen definerer hvordan utdataene beregnes (vanligvis tapsfunksjonen) med de angitte inndataparametrene, og kan sendes til beregning på GPU hvis den er tilgjengelig. Det finnes funksjoner for å derivere denne beregningsgrafen og beregne gradienter, som deretter kan brukes til å optimalisere modellparametere.

**API-er på høyt nivå** gjør det enklere å konstruere og trene nevrale nettverk. En enkel modell kan bestå av en sekvens med lag, mens mer komplekse modeller kan ha forgreninger eller delte lag. Keras tilbyr en `fit` metode; andre biblioteker kan organisere treningsgrensesnittene sine på en annen måte.

API-et på høyt nivå gjør det mulig å konstruere typiske nevrale nettverk svært raskt uten å bekymre seg for mange detaljer. Samtidig gir API-et på lavt nivå mye større kontroll over treningsprosessen, og derfor brukes det mye i forskning når man arbeider med nye arkitekturer for nevrale nettverk.

Det er også viktig å forstå at du kan bruke begge API-ene sammen. Du kan for eksempel utvikle din egen arkitektur for nettverkslag ved hjelp av API-et på lavt nivå og deretter bruke den i et større nettverk som er konstruert og trent med API-et på høyt nivå. Eller du kan definere et nettverk som en sekvens av lag ved hjelp av API-et på høyt nivå og deretter bruke din egen treningssløyfe på lavt nivå til å utføre optimalisering. Begge API-ene bruker de samme grunnleggende konseptene og er utformet for å fungere godt sammen.

## Læring

I dette kurset tilbyr vi det meste av innholdet både for PyTorch og TensorFlow. Du kan velge rammeverket du foretrekker og bare gå gjennom de tilhørende notatbøkene. Hvis du er usikker på hvilket rammeverk du skal velge, kan du lese noen diskusjoner på nettet om **PyTorch versus TensorFlow**. Du kan også se nærmere på begge rammeverkene for å få en bedre forståelse.

Der det er mulig, bruker vi API-er på høyt nivå for enkelhets skyld. Vi mener imidlertid det er viktig å forstå hvordan nevrale nettverk fungerer helt fra grunnen av, så i starten arbeider vi med API-et på lavt nivå og tensorer. Hvis du derimot vil komme raskt i gang og ikke ønsker å bruke mye tid på å lære disse detaljene, kan du hoppe over dem og gå rett til notatbøkene om API-er på høyt nivå.

## ✍️ Øvelser: Rammeverk

Fortsett læringen i følgende notatbøker:

API på lavt nivå | [TensorFlow+Keras-notatbok](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API på høyt nivå| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Når du har fått god oversikt over rammeverkene, kan vi repetere begrepet overtilpasning.

# Overtilpasning

Overtilpasning er et svært viktig begrep innen maskinlæring, og det er svært viktig å forstå det riktig!

Se på følgende problem der fem punkter skal tilnærmes (representert ved `x` i grafene nedenfor):

![lineær](../../../../../translated_images/no/overfit1.f24b71c6f652e59e.webp) | ![overtilpasset](../../../../../translated_images/no/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineær modell, 2 parametere** | **Ikke-lineær modell, 7 parametere**
Treningsfeil = 5,3 | Treningsfeil = 0
Valideringsfeil = 5,1 | Valideringsfeil = 20

* Til venstre ser vi en god tilnærming med en rett linje. Siden antallet parametere er passende, fanger modellen opp mønsteret i punktfordelingen.
* Til høyre er modellen for kraftig. Siden vi bare har fem punkter og modellen har sju parametere, kan den tilpasses slik at den går gjennom alle punktene, og treningsfeilen blir dermed 0. Dette hindrer imidlertid modellen i å forstå det riktige mønsteret i dataene, og derfor blir valideringsfeilen svært høy.

Det er svært viktig å finne den rette balansen mellom hvor kompleks modellen er (antallet parametere) og antallet treningseksempler.

## Hvorfor overtilpasning oppstår

  * For lite treningsdata
  * For kraftig modell
  * For mye støy i inndataene

## Slik oppdager du overtilpasning

Som du ser av grafen ovenfor, kan overtilpasning oppdages ved en svært lav treningsfeil og en høy valideringsfeil. Vanligvis ser vi under trening at både treningsfeilen og valideringsfeilen begynner å synke. På et tidspunkt kan valideringsfeilen slutte å synke og begynne å øke. Dette er et tegn på overtilpasning og en indikasjon på at vi sannsynligvis bør stoppe treningen på dette tidspunktet (eller i det minste ta et øyeblikksbilde av modellen).

![overtilpasning](../../../../../translated_images/no/Overfitting.408ad91cd90b4371.webp)

## Slik forebygger du overtilpasning

Hvis du ser at overtilpasning oppstår, kan du gjøre ett av følgende:

 * Øke mengden treningsdata
 * Redusere modellens kompleksitet
 * Bruke en form for [regulariseringsteknikk](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), for eksempel [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), som vi skal se nærmere på senere.

## Overtilpasning og bias–varians-avveining

Overtilpasning er faktisk et tilfelle av et mer generelt statistisk problem som kalles [bias–varians-avveining](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Hvis vi ser på de mulige feilkildene i modellen vår, finner vi to typer feil:

* **Biasfeil** skyldes at algoritmen vår ikke klarer å fange opp sammenhengen i treningsdataene på riktig måte. Det kan skyldes at modellen vår ikke er kraftig nok (**undertilpasning**).
* **Variansfeil**, skyldes at modellen tilnærmer seg støyen i inndataene i stedet for meningsfulle sammenhenger (**overtilpasning**).

Ut fra bias–varians-perspektivet tilpasser en modell med høy varians seg støyen i treningsdataene. Derfor kan treningsfeilen fortsette å synke samtidig som valideringsfeilen begynner å øke. **Tidlig stopp** betyr at treningen avsluttes når valideringsfeilen slutter å bli bedre. Regularisering er en annen måte å redusere overtilpasning på. Ingen av metodene garanterer at modellen generaliserer godt.

## Konklusjon

I denne leksjonen lærte du om forskjellene mellom de ulike API-ene for de to mest populære AI-rammeverkene, TensorFlow og PyTorch. I tillegg lærte du om et svært viktig tema: overtilpasning.

## 🚀 Utfordring

I de tilhørende notatbøkene finner du «oppgaver» nederst. Gå gjennom notatbøkene og løs oppgavene.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Repetisjon og selvstudium

Undersøk følgende emner:

- TensorFlow
- PyTorch
- Overtilpasning

Still deg selv følgende spørsmål:

- Hva er forskjellen mellom TensorFlow og PyTorch?
- Hva er forskjellen mellom overtilpasning og undertilpasning?

## [Oppgave](lab/README.md)

I denne laboratorieoppgaven skal du løse to klassifiseringsproblemer ved hjelp av fulldens tilkoblede nettverk med ett og flere lag, med PyTorch eller TensorFlow.

* [Instruksjoner](lab/README.md)
* [Notatbok](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->