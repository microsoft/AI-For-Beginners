# Neurale-netwerkframeworks

Zoals we al hebben geleerd, moeten we twee dingen doen om neurale netwerken efficiënt te kunnen trainen:

* Bewerkingen uitvoeren op tensors, zoals vermenigvuldigen, optellen en functies als sigmoid of softmax berekenen
* De gradiënten van alle expressies berekenen om gradient-descentoptimalisatie uit te voeren

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Hoewel de `numpy` bibliotheek het eerste deel kan uitvoeren, hebben we een mechanisme nodig om gradiënten te berekenen. In [ons framework](../04-OwnFramework/OwnFramework.ipynb) dat we in het vorige gedeelte hebben ontwikkeld, moesten we alle afgeleide functies handmatig programmeren in de `backward` methode, die backpropagation uitvoert. Idealiter biedt een framework ons de mogelijkheid om gradiënten te berekenen van *elke expressie* die we kunnen definiëren.

Een ander belangrijk punt is dat we berekeningen moeten kunnen uitvoeren op een GPU of andere gespecialiseerde rekeneenheden, zoals een [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Voor het trainen van diepe neurale netwerken zijn *veel* berekeningen nodig, en het is erg belangrijk dat we die berekeningen op GPU's kunnen parallelliseren.

> ✅ Een **berekening parallelliseren** betekent dat je onafhankelijke onderdelen tegelijkertijd uitvoert, bijvoorbeeld op veel verwerkingseenheden binnen een GPU of op meerdere apparaten.

Twee veelgebruikte frameworks voor neurale netwerken zijn [TensorFlow](https://www.tensorflow.org/) en [PyTorch](https://pytorch.org/). Beide bieden tensorbewerkingen en automatische differentiatie. [Keras](https://keras.io/keras_3/) biedt API's op een hoger niveau voor het bouwen en trainen van modellen; Keras 3 kan TensorFlow, PyTorch of JAX als backend gebruiken. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) biedt trainingstools op een hoger niveau voor PyTorch.

API op laag niveau | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API op hoog niveau| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 kan ook met PyTorch of JAX worden uitgevoerd; deze tabel toont dus de gebruikelijke combinatie, niet de enige mogelijkheid.

**API's op laag niveau** in beide frameworks laten je zogenaamde **computationele grafen**. Deze graaf bepaalt hoe de uitvoer wordt berekend (meestal de verliesfunctie) op basis van de gegeven invoerparameters. De berekening kan op een GPU worden uitgevoerd, als die beschikbaar is. Er zijn functies om deze computationele graaf te differentiëren en gradiënten te berekenen, die vervolgens kunnen worden gebruikt om modelparameters te optimaliseren.

**API's op hoog niveau** maken het eenvoudiger om neurale netwerken samen te stellen en te trainen. Een eenvoudig model kan bestaan uit een reeks lagen, terwijl complexere modellen vertakkingen of gedeelde lagen kunnen bevatten. Keras biedt een `fit` methode; andere bibliotheken kunnen hun trainingsinterfaces anders organiseren.

Met de API op hoog niveau kun je snel typische neurale netwerken samenstellen zonder je zorgen te maken over allerlei details. Tegelijkertijd biedt de API op laag niveau veel meer controle over het trainingsproces. Daarom wordt die veel gebruikt in onderzoek, wanneer je met nieuwe architecturen voor neurale netwerken werkt.

Het is ook belangrijk om te begrijpen dat je beide API's samen kunt gebruiken. Je kunt bijvoorbeeld je eigen architectuur voor netwerklaagen ontwikkelen met de API op laag niveau en die vervolgens gebruiken in een groter netwerk dat met de API op hoog niveau is samengesteld en getraind. Of je kunt een netwerk definiëren als een reeks lagen met de API op hoog niveau en vervolgens je eigen trainingslus op laag niveau gebruiken voor de optimalisatie. Beide API's gebruiken dezelfde fundamentele concepten en zijn ontworpen om goed samen te werken.

## Leren

In deze cursus bieden we het meeste lesmateriaal zowel voor PyTorch als voor TensorFlow aan. Je kunt het framework van je voorkeur kiezen en alleen de bijbehorende notebooks doorlopen. Als je niet zeker weet welk framework je moet kiezen, lees dan online discussies over **PyTorch versus TensorFlow**. Je kunt ook beide frameworks bekijken om een beter inzicht te krijgen.

Waar mogelijk gebruiken we API's op hoog niveau om het eenvoudig te houden. We vinden het echter belangrijk om te begrijpen hoe neurale netwerken van de grond af aan werken. Daarom beginnen we met API's op laag niveau en tensors. Wil je snel aan de slag en niet veel tijd besteden aan het leren van deze details, dan kun je die onderdelen overslaan en meteen doorgaan naar de notebooks over API's op hoog niveau.

## ✍️ Oefeningen: frameworks

Ga verder met leren in de volgende notebooks:

API op laag niveau | [TensorFlow+Keras-notebook](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API op hoog niveau| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Nu je de frameworks onder de knie hebt, vatten we het begrip overfitting nog eens samen.

# Overfitting

Overfitting is een uiterst belangrijk begrip in machine learning, en het is erg belangrijk om het goed te begrijpen!

Bekijk het volgende probleem: benader 5 punten (die worden weergegeven door `x` in de onderstaande grafieken):

![lineair](../../../../../translated_images/nl/overfit1.f24b71c6f652e59e.webp) | ![overfit](../../../../../translated_images/nl/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineair model, 2 parameters** | **Niet-lineair model, 7 parameters**
Trainingsfout = 5,3 | Trainingsfout = 0
Validatiefout = 5,1 | Validatiefout = 20

* Links zien we een goede benadering met een rechte lijn. Omdat het aantal parameters passend is, begrijpt het model de verdeling van de punten goed.
* Rechts is het model te krachtig. Omdat we maar 5 punten hebben en het model 7 parameters heeft, kan het zich zo aanpassen dat het door alle punten gaat, waardoor de trainingsfout 0 wordt. Hierdoor leert het model echter niet het juiste patroon in de gegevens, waardoor de validatiefout erg hoog is.

Het is erg belangrijk om de juiste balans te vinden tussen de complexiteit van het model (het aantal parameters) en het aantal trainingsvoorbeelden.

## Waarom overfitting optreedt

  * Onvoldoende trainingsgegevens
  * Te krachtig model
  * Te veel ruis in de invoergegevens

## Overfitting herkennen

Zoals je in de bovenstaande grafiek kunt zien, herken je overfitting aan een zeer lage trainingsfout en een hoge validatiefout. Tijdens de training zien we meestal dat zowel de trainingsfout als de validatiefout beginnen af te nemen. Op een gegeven moment kan de validatiefout stoppen met dalen en weer gaan stijgen. Dat is een teken van overfitting en een aanwijzing dat we de training waarschijnlijk op dat moment moeten stoppen (of op zijn minst een momentopname van het model moeten maken).

![overfitting](../../../../../translated_images/nl/Overfitting.408ad91cd90b4371.webp)

## Overfitting voorkomen

Als je ziet dat er overfitting optreedt, kun je een van de volgende dingen doen:

 * De hoeveelheid trainingsgegevens vergroten
 * De complexiteit van het model verminderen
 * Een [regularisatietechniek](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md)gebruiken, zoals [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), die we later zullen bespreken.

## Overfitting en de bias-variantieafweging

Overfitting is eigenlijk een geval van een algemener statistisch probleem dat [bias-variantieafweging](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff)heet. Als we de mogelijke bronnen van fouten in ons model bekijken, zien we twee soorten fouten:

* **Biasfouten** ontstaan doordat ons algoritme de relatie tussen de trainingsgegevens niet goed kan vastleggen. Dit kan komen doordat ons model niet krachtig genoeg is (**underfitting**).
* **Variantiefouten**, ontstaan doordat het model ruis in de invoergegevens benadert in plaats van betekenisvolle relaties (**overfitting**).

In termen van bias en variantie past een model met een hoge variantie zich aan de ruis in de trainingsgegevens aan. Daardoor kan de trainingsfout blijven dalen terwijl de validatiefout begint te stijgen. **Vroegtijdig stoppen** betekent dat je de training beëindigt wanneer de validatiefout niet meer verbetert. Regularisatie is een andere manier om overfitting te verminderen. Geen van beide garandeert dat een model goed generaliseert.

## Conclusie

In deze les heb je geleerd wat de verschillen zijn tussen de verschillende API's van de twee populairste AI-frameworks, TensorFlow en PyTorch. Daarnaast heb je geleerd over een heel belangrijk onderwerp: overfitting.

## 🚀 Uitdaging

Onderaan de bijbehorende notebooks vind je opdrachten. Doorloop de notebooks en voer de opdrachten uit.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Herhaling en zelfstudie

Verdiep je in de volgende onderwerpen:

- TensorFlow
- PyTorch
- Overfitting

Stel jezelf de volgende vragen:

- Wat is het verschil tussen TensorFlow en PyTorch?
- Wat is het verschil tussen overfitting en underfitting?

## [Opdracht](lab/README.md)

In dit practicum los je twee classificatieproblemen op met volledig verbonden netwerken met één of meerdere lagen, met behulp van PyTorch of TensorFlow.

* [Instructies](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->