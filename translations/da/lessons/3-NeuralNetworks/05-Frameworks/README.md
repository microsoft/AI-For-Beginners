# Rammeværker til neurale netværk

Som vi allerede har lært, skal vi gøre to ting for at kunne træne neurale netværk effektivt:

* Udføre operationer på tensorer, f.eks. multiplicere, addere og beregne funktioner som sigmoid eller softmax
* Beregne gradienter for alle udtryk for at udføre optimering med gradientnedstigning

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Selvom `numpy` biblioteket kan klare den første del, har vi brug for en mekanisme til at beregne gradienter. I [vores rammeværk](../04-OwnFramework/OwnFramework.ipynb) som vi udviklede i det foregående afsnit, var vi nødt til manuelt at programmere alle afledte funktioner i `backward` metoden, som udfører backpropagation. Ideelt set bør et rammeværk give os mulighed for at beregne gradienter for *et hvilket som helst udtryk* som vi kan definere.

En anden vigtig ting er at kunne udføre beregninger på en GPU eller andre specialiserede beregningsenheder, såsom [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Træning af dybe neurale netværk kræver *mange* beregninger, og det er meget vigtigt at kunne parallelisere dem på GPU'er.

> ✅ At **parallelisere** en beregning betyder at udføre uafhængige dele på samme tid, f.eks. på mange behandlingsenheder i en GPU eller på tværs af flere enheder.

To udbredte rammeværker til neurale netværk er [TensorFlow](https://www.tensorflow.org/) og [PyTorch](https://pytorch.org/). Begge tilbyder tensoroperationer og automatisk differentiation. [Keras](https://keras.io/keras_3/) tilbyder API'er på højere niveau til modelopbygning og træning; Keras 3 kan bruge TensorFlow, PyTorch eller JAX som backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) tilbyder træningsværktøjer på højere niveau til PyTorch.

API på lavt niveau | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API på højt niveau| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 kan også køre med PyTorch eller JAX, så tabellen viser den sædvanlige kombination, ikke den eneste mulighed.

**API'er på lavt niveau** i begge rammeværker giver dig mulighed for at opbygge såkaldte **beregningsgrafer**. Denne graf definerer, hvordan outputtet beregnes (som regel tabsfunktionen) ud fra de angivne inputparametre, og kan sendes til beregning på en GPU, hvis en sådan er tilgængelig. Der findes funktioner til at differentiere denne beregningsgraf og beregne gradienter, som derefter kan bruges til at optimere modelparametrene.

**API'er på højt niveau** gør det nemmere at opbygge og træne neurale netværk. En simpel model kan være en sekvens af lag, mens mere komplekse modeller kan have forgreninger eller delte lag. Keras tilbyder en `fit` metode; andre biblioteker kan organisere deres træningsgrænseflader anderledes.

API'en på højt niveau giver dig mulighed for meget hurtigt at opbygge typiske neurale netværk uden at bekymre dig om en masse detaljer. Samtidig giver API'en på lavt niveau meget mere kontrol over træningsprocessen, og derfor bruges den ofte i forskning, når man arbejder med nye arkitekturer for neurale netværk.

Det er også vigtigt at forstå, at du kan bruge begge API'er sammen. Du kan f.eks. udvikle din egen arkitektur til netværkslag ved hjælp af API'en på lavt niveau og derefter bruge den i et større netværk, der er opbygget og trænet med API'en på højt niveau. Eller du kan definere et netværk som en sekvens af lag med API'en på højt niveau og derefter bruge din egen træningsløkke på lavt niveau til at udføre optimeringen. Begge API'er bruger de samme grundlæggende begreber og er designet til at fungere godt sammen.

## Læring

På dette kursus tilbyder vi det meste af indholdet både til PyTorch og TensorFlow. Du kan vælge dit foretrukne rammeværk og kun gennemgå de tilhørende notesbøger. Hvis du er i tvivl om, hvilket rammeværk du skal vælge, kan du læse nogle diskussioner på internettet om **PyTorch kontra TensorFlow**. Du kan også kigge på begge rammeværker for at få en bedre forståelse.

Hvor det er muligt, bruger vi API'er på højt niveau for at gøre tingene enklere. Vi mener dog, at det er vigtigt at forstå, hvordan neurale netværk fungerer fra bunden, så i begyndelsen arbejder vi med API'er på lavt niveau og tensorer. Hvis du gerne vil hurtigt i gang og ikke vil bruge meget tid på at lære disse detaljer, kan du dog springe dem over og gå direkte til notesbøgerne med API'er på højt niveau.

## ✍️ Øvelser: Rammeværker

Fortsæt din læring i følgende notesbøger:

API på lavt niveau | [TensorFlow+Keras-notesbog](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API på højt niveau| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Når du har fået styr på rammeværkerne, lad os genopfriske begrebet overtilpasning.

# Overtilpasning

Overtilpasning er et yderst vigtigt begreb inden for maskinlæring, og det er meget vigtigt at forstå det korrekt!

Se på følgende problem, hvor fem punkter skal tilnærmes (repræsenteret af `x` i graferne nedenfor):

![lineær](../../../../../translated_images/da/overfit1.f24b71c6f652e59e.webp) | ![overtilpasset](../../../../../translated_images/da/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineær model, 2 parametre** | **Ikke-lineær model, 7 parametre**
Træningsfejl = 5,3 | Træningsfejl = 0
Valideringsfejl = 5,1 | Valideringsfejl = 20

* Til venstre ser vi en god tilnærmelse med en ret linje. Fordi antallet af parametre er passende, opfanger modellen korrekt mønstret i punkternes fordeling.
* Til højre er modellen for kompleks. Da vi kun har 5 punkter, og modellen har 7 parametre, kan den tilpasse sig, så den går gennem alle punkterne, hvilket giver en træningsfejl på 0. Det forhindrer dog modellen i at forstå det korrekte mønster i dataene, så valideringsfejlen bliver meget høj.

Det er meget vigtigt at finde den rette balance mellem modellens kompleksitet (antal parametre) og antallet af træningseksempler.

## Hvorfor overtilpasning opstår

  * For få træningsdata
  * For kompleks model
  * For meget støj i inputdataene

## Sådan opdager du overtilpasning

Som du kan se på grafen ovenfor, kan overtilpasning opdages ved en meget lav træningsfejl og en høj valideringsfejl. Normalt begynder både træningsfejlen og valideringsfejlen at falde under træningen, hvorefter valideringsfejlen på et tidspunkt kan holde op med at falde og begynde at stige. Det er et tegn på overtilpasning og en indikation af, at vi sandsynligvis bør stoppe træningen på dette tidspunkt (eller i det mindste gemme et øjebliksbillede af modellen).

![overtilpasning](../../../../../translated_images/da/Overfitting.408ad91cd90b4371.webp)

## Sådan forebygger du overtilpasning

Hvis du kan se, at der opstår overtilpasning, kan du gøre et af følgende:

 * Øg mængden af træningsdata
 * Reducer modellens kompleksitet
 * Brug en [regulariseringsteknik](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), såsom [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), som vi ser nærmere på senere.

## Overtilpasning og bias-varians-afvejningen

Overtilpasning er faktisk et tilfælde af et mere generelt statistisk problem kaldet [bias-varians-afvejningen](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Hvis vi ser på de mulige fejlkilder i vores model, kan vi identificere to typer fejl:

* **Biasfejl** skyldes, at vores algoritme ikke er i stand til at indfange sammenhængen i træningsdataene korrekt. Det kan skyldes, at vores model ikke er kompleks nok (**undertilpasning**).
* **Variansfejl**, opstår, når modellen tilnærmer støj i inputdataene i stedet for meningsfulde sammenhænge (**overtilpasning**).

Set i forhold til bias og varians tilpasser en model med høj varians sig støjen i træningsdataene. Derfor kan træningsfejlen blive ved med at falde, mens valideringsfejlen begynder at stige. **Tidlig standsning** betyder, at træningen afsluttes, når valideringsfejlen holder op med at blive bedre. Regularisering er en anden måde at reducere overtilpasning på. Ingen af delene garanterer, at en model generaliserer godt.

## Konklusion

I denne lektion lærte du om forskellene mellem de forskellige API'er til de to mest populære AI-rammeværker, TensorFlow og PyTorch. Derudover lærte du om et meget vigtigt emne: overtilpasning.

## 🚀 Udfordring

I de tilhørende notesbøger finder du 'opgaver' nederst; arbejd dig gennem notesbøgerne, og løs opgaverne.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Gennemgang og selvstudium

Undersøg følgende emner:

- TensorFlow
- PyTorch
- Overtilpasning

Stil dig selv følgende spørgsmål:

- Hvad er forskellen mellem TensorFlow og PyTorch?
- Hvad er forskellen mellem overtilpasning og undertilpasning?

## [Opgave](lab/README.md)

I denne øvelse skal du løse to klassifikationsproblemer ved hjælp af fuldt forbundne netværk med ét og flere lag i PyTorch eller TensorFlow.

* [Vejledning](lab/README.md)
* [Notesbog](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->