# Studiegids

Deze gids helpt je bij het plannen van je leertraject door de cursus AI for Beginners. Je ziet waar je kunt beginnen, wat je in elke les kunt doen, hoeveel tijd je ervoor moet uittrekken en hoe je weet dat je klaar bent voor de volgende fase. De gids vervangt de lessen niet. De pagina van elke les en het bijbehorende notebook blijven de gezaghebbende bronnen.

Linkcontrole: de links in deze gids zijn gecontroleerd op 11 december 2026.

Gerelateerde pagina's: de [README van de cursus](./README.md), de [gids voor probleemoplossing](./troubleshoot.md)en de [installatiegids](./lessons/0-course-setup/setup.md).

## Inhoudsopgave

- [Kies je leertraject](#choose-your-path)
- [Voordat je begint](#before-you-begin)
- [Leertraject](#learning-path)
- [Studietips](#study-tips)
- [Blijf leren](#keep-learning)
- [Veelvoorkomende problemen](#common-problems)

## Kies je leertraject

Kies de rij die het beste bij je past. Je kunt op elk moment van leertraject veranderen.

| Als je... | Begin hier | Daarna |
| -- | -- | -- |
| Nog geen ervaring met AI hebt | [Les 1](./lessons/1-Intro/README.md), volg daarna het [leertraject](#learning-path) op volgorde | Doe één les tegelijk. Maak de quizzen en werk per les één notebook door. |
| Weinig tijd hebt | Volg de [versnelde route](#fast-track) hieronder | Kom later terug voor de lessen die je hebt overgeslagen. |
| Al vertrouwd bent met machine learning | [Ken je ML al?](#already-know-ml) hieronder | Neem de lessen die je kent vluchtig door. Neem de tijd voor de notebooks die nieuw voor je zijn. |
| Geen GPU of cloudaccount hebt | [Geen GPU, geen cloudaccount](#no-gpu-no-cloud-account) hieronder | Begin lokaal. Je hebt geen account nodig om aan de slag te gaan. |
| Twijfelt tussen TensorFlow en PyTorch | [TensorFlow of PyTorch?](#tensorflow-or-pytorch) hieronder | Kies er één en blijf erbij. |
| Nieuwsgierig bent naar gehoste taalmodellen | [Lokale of gehoste modellen](#local-or-hosted-ai-models) hieronder | Rond eerst de kernlessen af. Gehoste modellen zijn optioneel. |

### Nog geen ervaring met AI

1. Lees het onderdeel [Voordat je begint](#before-you-begin) van deze gids.
2. Optionele opwarmer: de [voor beginners geschikte voorbeelden](./examples/README.md) zijn korte, zelfstandige programma's. Kijk op die pagina welke Python-versie ervoor nodig is. Voor de notebooks van de cursus heb je Python 3.11 of 3.12 nodig.
3. Volg het [leertraject](#learning-path) vanaf les 1. De cursus is opgezet als een traject van 12 weken met ongeveer twee lessen per week, maar je kunt het rustiger aan doen.

### Versnelde route

Deze volgorde houdt één rode draad door de cursus aan: de basis van neurale netwerken, beeldherkenning, tekst, taalmodellen en ethiek. De symbolische les, de les over het maken van je eigen framework en de latere lessen over beeldherkenning zijn overgeslagen.

| Volgorde | Les | Waarom deze les in de versnelde route zit |
| -- | -- | -- |
| 1 | [Les 1: Introductie en geschiedenis van AI](./lessons/1-Intro/README.md) | Leert je de woordenschat die je voor de rest nodig hebt. |
| 2 | [Les 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Je eerste trainbare model. |
| 3 | [Les 5: Introductie tot frameworks en overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Introduceert het framework dat je kiest en overfitting. |
| 4 | [Les 7: Convolutionele neurale netwerken](./lessons/4-ComputerVision/07-ConvNets/README.md) | Het kernidee achter moderne beeldmodellen. |
| 5 | [Les 8: Voorgetrainde netwerken en transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | De meeste projecten beginnen met het hergebruiken van bestaande modellen. |
| 6 | [Les 13: Tekstrepresentatie](./lessons/5-NLP/13-TextRep/README.md) | Hoe tekst wordt omgezet in getallen. |
| 7 | [Les 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Woorden als vectoren. |
| 8 | [Les 16: Recurrente neurale netwerken](./lessons/5-NLP/16-RNN/README.md) | Modellen voor reeksen. |
| 9 | [Les 18: Transformers](./lessons/5-NLP/18-Transformers/README.md) | De architectuur achter de huidige taalmodellen. |
| 10 | [Les 20: Voorgetrainde grote taalmodellen](./lessons/5-NLP/20-LangModels/README.md) | Een voorgetraind taalmodel gebruiken. |
| 11 | [Les 24: AI-ethiek en verantwoorde AI](./lessons/7-Ethics/README.md) | Sla deze les niet over. |

Geschatte tijd voor het hele traject: ongeveer 12 tot 21 uur, exclusief labs. De schattingen worden toegelicht in [Voordat je begint](#before-you-begin).

### Ken je ML al?

Je kunt halverwege de cursus instappen. De lessen bouwen voort op de ideeën uit sectie III (neurale netwerken), dus neem eerst les 3 tot en met 5 vluchtig door. Les 5 laat de notebooks voor de frameworks zien, zodat je snel de TensorFlow- of PyTorch-aanpak van de cursus kunt oppakken.

| Je doel | Begin bij | Opmerkingen |
| -- | -- | -- |
| Computer vision | [Les 7: Convolutionele neurale netwerken](./lessons/4-ComputerVision/07-ConvNets/README.md) | Les 6 behandelt beeldverwerking met OpenCV. Doe die les als je OpenCV nog niet hebt gebruikt. |
| Natuurlijke taalverwerking | [Les 13: Tekstrepresentatie](./lessons/5-NLP/13-TextRep/README.md) | Lees eerst de [README van de NLP-sectie](./lessons/5-NLP/README.md) . Daarin staan aandachtspunten voor bibliotheken. |
| Taalmodellen | [Les 18: Transformers](./lessons/5-NLP/18-Transformers/README.md), en daarna [les 20](./lessons/5-NLP/20-LangModels/README.md) | Les 14 en les 16 bieden nuttige achtergrondinformatie. |
| Reinforcement learning, genetische algoritmen of agents | [Sectie VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Deze lessen staan grotendeels los van de andere. |

### Geen GPU, geen cloudaccount

Je kunt de hele cursus op je eigen computer volgen. Op de pagina [De code uitvoeren](./lessons/0-course-setup/how-to-run.md) staat dat je de cursus kunt volgen zonder Azure-account, abonnement of modelsleutel.

- Begin met de eerste lessen. Die gebruiken kleine voorbeelden.
- In latere lessen over beeldherkenning en NLP worden grotere modellen getraind. In de lestekst staat dat sommige taken "niet eenvoudig op de CPU kunnen worden opgelost" (Les 8), en in de README van de NLP-sectie wordt voor grote modellen een GPU aanbevolen. Als het trainen langzaam gaat, gebruik dan een kleinere optie (zie [Studietips](#study-tips)) of lees de opgeslagen uitvoer van het notebook in plaats van het opnieuw uit te voeren.
- Op een native Windows-installatie biedt TensorFlow 2.11 en hoger geen ondersteuning voor CUDA-GPU's. De pagina over het uitvoeren van de code raadt WSL2, Linux of uitvoering op de CPU aan.
- Binder blokkeert een deel van de webtoegang, waardoor notebooks die datasets of modellen downloaden daar mogelijk niet werken.
- Er zijn gratis GPU-opties, zoals Google Colab, maar je hebt die niet nodig om te beginnen.

### TensorFlow of PyTorch?

Bij de meeste lessen zijn er versies van het notebook voor beide frameworks. In les 5 staat dat je het framework van je voorkeur kunt kiezen en alleen de bijbehorende notebooks hoeft te doorlopen. Lees wel minstens één versie helemaal door, want de notebooks bevatten ook theorie.

| Les | Wat is beschikbaar |
| -- | -- |
| 2, 3, 4, 6, 21 | Geen aparte versies voor PyTorch en TensorFlow. Deze notebooks importeren geen van beide frameworks. |
| 5 | PyTorch, TensorFlow met Keras (op laag niveau)en Keras (op hoog niveau). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Een PyTorch-notebook en een TensorFlow-notebook. |
| 8 | Transfer learning met PyTorch en TensorFlow. Het notebook "Adversarial Cat" is alleen beschikbaar voor TensorFlow. |
| 11 | Twee notebooks die verschillende dingen leren. Het TensorFlow-notebook behandelt een eenvoudige tegelmethode en regressie van begrenzingskaders in Keras. Het PyTorch-notebook bouwt IoU, non-maximum suppression en Average Precision op en voert een vooraf getrainde detector uit. Lees beide notebooks. |
| 19 | Alleen TensorFlow. |
| 20 | Alleen PyTorch. |
| 23, 24 | Geen framework. Les 23 gebruikt NetLogo. Les 24 bestaat uit leesmateriaal. |

Controleer de lespagina voordat je iets installeert. De NLP-lessen hebben bijvoorbeeld één requirements-bestand voor de PyTorch-notebooks en een ander voor de TensorFlow-notebooks. Voor het TensorFlow-notebook over named entity recognition moet je eerst een dataset downloaden van Kaggle.

### Lokale of gehoste AI-modellen

Dit komt overeen met het onderdeel 'Kies je route' in de [README van de cursus](./README.md).

| | Lokale route (begin hier) | Gehoste route (optioneel) |
| -- | -- | -- |
| Waar het model draait | Op je computer | In je eigen Microsoft Foundry-project |
| Wat je nodig hebt | Geen Azure-account, abonnement of API-sleutel | Een Azure-abonnement en aanmelding met Microsoft Entra ID |
| Kosten | Je eigen hardware | Gebruik kan geld kosten |
| Wie het model beheert | Jij | De service. Modellen worden volgens een gepubliceerd schema uitgefaseerd. |

Voor de kernlessen heb je de gehoste route niet nodig. Het voorbeeldnotebook van les 20 voert lokaal een model uit. De lessen over gehoste modellen zijn optioneel: [het lab met het MAI-beeldmodel](./lessons/4-ComputerVision/X1-MAIVision/README.md) vereist een Azure-account, kost geld per afbeelding en is niet getest met een live service. Controleer voordat je een gehost model probeert het [uitfaseringsschema](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) en raadpleeg de les voor het actuele model.

## Voordat je begint

### Wat je moet weten

- **Basiskennis van Python.** Je moet korte scripts kunnen lezen: variabelen, lussen, functies en lijsten. Je hoeft geen expert te zijn.
- **Wiskunde op middelbareschoolniveau.** Gemiddelden, eenvoudige waarschijnlijkheid en het idee van een grafiek zijn voldoende om te beginnen. De lessen leggen de rest onderweg uit, inclusief gradiëntafdaling.
- **Nieuwsgierigheid.** Je gaat code aanpassen en kijken wat er gebeurt.

De cursus behandelt geen diepgaande wiskunde. De README verwijst daarvoor naar een studieboek.

### Je computer instellen

1. Lees [Aan de slag met dit lesprogramma](./lessons/0-course-setup/setup.md).
2. Volg [De code uitvoeren](./lessons/0-course-setup/how-to-run.md). De lokale route gebruikt miniconda en een omgeving met de naam `ai4beg`.
3. Gebruik Python 3.11 of 3.12. In de [gids voor probleemoplossing](./troubleshoot.md) staat dat de vastgelegde versies van Keras, TensorFlow en Gensim niet kunnen worden geïnstalleerd met oudere of nieuwere Python-versies.
4. Houd incompatibele afhankelijkheden van lessen in aparte omgevingen, zoals de pagina over het uitvoeren van de code aanbeveelt.

Als je liever nog niets installeert, kun je de lessen op GitHub lezen en de opgeslagen uitvoer in de notebooks bekijken.

### Wat de niveaus in deze gids betekenen

De lessen hebben zelf geen niveauaanduiding. Deze gids gebruikt drie labels als hulpmiddel bij het plannen:

| Label | Betekenis |
| -- | -- |
| Beginner | Vooral leeswerk en kleine codeaanpassingen. Draait snel op een laptop. |
| Gemiddeld | Je traint een model of werkt met een grotere dataset. Houd rekening met wachttijd. |
| Gevorderd | Extra bibliotheken, grote downloads of een GPU zijn zeer nuttig. |

### Over de tijdsinschattingen

Alle tijden in deze gids zijn planningsschattingen, geen beloftes. Het zijn schattingen op basis van de hoeveelheid leeswerk en het aantal notebooks per les. Ze gaan uit van:

- Een lespagina lezen en de quizzen maken: 20 tot 40 minuten.
- Eén notebook doorwerken: 45 tot 90 minuten.
- Labs: tel daar 1 tot 3 uur bij op.

Installaties, het downloaden van datasets en modellen en langdurige trainingsruns zijn niet meegerekend. De benodigde tijd hangt af van je hardware.

### Quizzen

Elke les heeft een quiz voorafgaand aan en een quiz na afloop van het college. Ze tellen niet zwaar mee. De eerste quiz bereidt je voor op het onderwerp en de tweede helpt je de stof te onthouden. Alle quizzen staan in de [online quizapp](https://ff-quizzes.netlify.app/), en elke les bevat een link naar de eigen quiz. Je kunt de quizapp ook lokaal uitvoeren vanuit de `etc/quiz-app` map, zoals de [README van de cursus](./README.md#quizzes) uitlegt.

### Wat geld kan kosten

- Voor de kerncursus op je eigen computer heb je geen betaalde service nodig.
- Voor gehoste modelroutes is deelname optioneel; het gebruik kan kosten in rekening brengen op je Azure-abonnement. Het MAI-afbeeldingenlab kost geld per afbeelding.
- GPU-machines in de cloud (bijvoorbeeld virtuele Azure-machines) kunnen ook kosten met zich meebrengen. Controleer de prijzen en stop de machine wanneer je klaar bent.

## Leertraject

Het leertraject volgt de secties van de cursus. In elke tabel staan onder 'Doe dit' de activiteiten uit de lesmap. Onderdelen met de aanduiding **Optioneel** of **Extra** kun je overslaan.

Voor elke les is de werkwijze in de [stappen voor zelfstudie](./lessons/0-course-setup/setup.md) een goede aanpak:

1. Maak de quiz vóór de les.
2. Lees de lespagina.
3. Voer een notebook uit en probeer de uitdaging erin.
4. Maak de quiz na de les.
5. Doe het practicum of de opdracht, als die er is.

### Fase 1: Basisbeginselen (Lessen 1 en 2)

**Doel:** Begrijp wat AI is, hoe het zich heeft ontwikkeld en hoe symbolische AI kennis weergeeft.

**Vereisten:** Je hoeft niets in te stellen om Les 1 te lezen. Les 2 bevat notebooks, dus rond eerst de [installatie](#set-up-your-computer) af.

| Volgorde | Les | Activiteit | Frameworks | Geschatte tijd |
| -- | -- | -- | -- | -- |
| 1 | [Inleiding en geschiedenis van AI](./lessons/1-Intro/README.md) | Quizzen, lezen, uitdaging. Opdracht (optioneel): [Game Jam](./lessons/1-Intro/assignment.md), een kort essay. | Geen | 20 tot 40 min, plus ongeveer 1 uur voor het essay |
| 2 | [Kennisrepresentatie en expertsystemen](./lessons/2-Symbolic/README.md) | Quizzen, lezen. Notebooks: [Dieren](./lessons/2-Symbolic/Animals.ipynb) (expertsysteem), [Familie-ontologie](./lessons/2-Symbolic/FamilyOntology.ipynb), [Conceptgrafiek](./lessons/2-Symbolic/MSConceptGraph.ipynb). Opdracht (optioneel): [Een ontologie bouwen](./lessons/2-Symbolic/assignment.md). | Geen | 2 tot 4 uur voor alle drie de notebooks |

**Tussenstop.** Je bent klaar om verder te gaan wanneer je het volgende kunt:

- Het verschil tussen zwakke en sterke AI uitleggen en de Turingtest beschrijven.
- De top-downbenadering onderscheiden van de bottom-upbenadering van AI.
- Het verschil tussen voorwaartse en achterwaartse gevolgtrekking in een expertsysteem uitleggen.
- Beschrijven wat een ontologie is en een klein voorbeeld geven.

### Fase 2: Neurale netwerken (Lessen 3 tot en met 5)

**Doel:** Zelf een neuraal netwerk bouwen en daarna zien hoe frameworks dat makkelijker maken. Leren overfitting te herkennen.

**Vereisten:** Python en Jupyter werken op je computer. Kies nu TensorFlow of PyTorch.

| Volgorde | Les | Activiteit | Frameworks | Geschatte tijd |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quizzen, lezen, [Perceptron-notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Practicum: [classificatie met meerdere klassen](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Eén notebook | 1 tot 2 uur, practicum +1 tot 3 uur |
| 4 | [Meerlagig perceptron en ons eigen framework maken](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quizzen, lezen, [OwnFramework-notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Practicum: [MNIST met je eigen framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Eén notebook | 1 tot 2 uur, practicum +1 tot 3 uur |
| 5 | [Inleiding tot frameworks en overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quizzen, lezen. Een van deze: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow met Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), of [Keras (hoog niveau)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Practicum: [classificatie met PyTorch of TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 tot 3 uur, practicum +1 tot 3 uur |

Het [overzicht van de sectie](./lessons/3-NeuralNetworks/README.md) introduceert het model van een neuron. Als je snel verder wilt, kun je volgens Les 5 de notebooks op laag niveau overslaan en direct doorgaan naar die op hoog niveau.

**Tussenstop.** Je bent klaar om verder te gaan wanneer je het volgende kunt:

- Een kunstmatig neuron beschrijven als invoerwaarden, gewichten en een activatiefunctie.
- In je eigen woorden uitleggen wat gradiëntafdaling en backpropagation doen.
- Een model trainen met MNIST-cijfers en de nauwkeurigheid ervan rapporteren.
- Vertellen hoe je overfitting kunt herkennen en één manier noemen om die te verminderen.

### Fase 3: Computer vision (Lessen 6 tot en met 12, plus extra's)

**Doel:** Met afbeeldingen werken: ze verwerken, classificeren en genereren, er objecten in vinden en pixels labelen.

**Vereisten:** Je beheerst de vaardigheden uit de tussenstop van Fase 2. Verschillende notebooks downloaden datasets of vooraf getrainde modellen.

| Volgorde | Les | Activiteit | Frameworks | Geschatte tijd |
| -- | -- | -- | -- | -- |
| 6 | [Inleiding tot computer vision. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV-notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Practicum: [beweging detecteren met optische stroming](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 tot 2 uur, practicum +1 tot 3 uur |
| 7 | [Convolutionele neurale netwerken](./lessons/4-ComputerVision/07-ConvNets/README.md) | Eén notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) of [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Leesmateriaal: [CNN-architecturen](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Practicum: [huisdiergezichten](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 tot 2 uur, practicum +1 tot 3 uur |
| 8 | [Vooraf getrainde netwerken en transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Eén notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) of [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Leesmateriaal: [Trainingstrucs](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Extra: [Tegenstrijdige kat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Practicum: [Oxford-huisdieren](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 tot 3 uur, practicum +1 tot 3 uur |
| 9 | [Auto-encoders en VAE's](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Eén notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) of [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). De opdracht is de taak aan het einde van het TensorFlow-notebook. | PyTorch, TensorFlow | 1 tot 2 uur |
| 10 | [Generatieve adversariële netwerken en stijloverdracht](./lessons/4-ComputerVision/10-GANs/README.md) | Eén notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) of [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Optioneel: [Stijloverdracht](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 tot 3 uur |
| 11 | [Objectdetectie](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Beide notebooks leren je verschillende dingen: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) en [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Practicum: [hoofddetectie](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 tot 2 uur per notebook, practicum +1 tot 3 uur |
| 12 | [Semantische segmentatie. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Eén notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) of [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Practicum: [lichaamssegmentatie](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), waarvoor je handmatig een dataset van Kaggle moet downloaden. | PyTorch, TensorFlow | 1 tot 2 uur, practicum +1 tot 3 uur |
| Optioneel | [Afbeeldingen genereren en bewerken met een MAI-afbeeldingsmodel](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI-notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Gehost, vereist een Azure-account, kost geld per afbeelding en is niet live gevalideerd. Bekijk de les voor het huidige model. | Gehost model | 1 tot 2 uur, plus de installatie van Azure |
| Extra | [Multimodale netwerken, CLIP en VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP-notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Zie de les | 1 tot 2 uur |

Opmerkingen bij deze fase:

- Les 15 biedt ook [het trainen van Word2Vec en FastText met Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Je traint je eigen vectoren en vergelijkt ze in een nieuwsclassificator. Gebruik de [afzonderlijke vereisten](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) met Python 3.11 of 3.12.
- De [README van Les 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) vermeldt dat het VAE-gedeelte van het TensorFlow-notebook verouderde API's gebruikt die niet worden ondersteund door Keras 3, en verwijst in plaats daarvan naar een Keras-voorbeeld.
- De [README van Les 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) merkt de YOLO-artikelen aan als historisch. Lees ze voor de ideeën.
- In het MAI-practicum maak en bewerk je afbeeldingen. Het classificeert of detecteert niet en vervangt dus niet Lessen 7 tot en met 12.

**Tussenstop.** Je bent klaar om verder te gaan wanneer je het volgende kunt:

- Een afbeelding laden met OpenCV en een eenvoudig filter of een eenvoudige bewerking toepassen.
- Uitleggen wat de filters van een convolutioneel netwerk doen en wat een piramidearchitectuur is.
- Transfer learning beschrijven en een vooraf getraind netwerk als kenmerkextractor gebruiken.
- Uitleggen hoe een generator en een discriminator tegen elkaar in worden getraind.
- IoU en non-maximum suppression definiëren en uitleggen wat segmentatie toevoegt aan detectie.

### Fase 4: Natuurlijke taalverwerking (Lessen 13 tot en met 20)

**Doel:** Tekst omzetten in getallen, woordembeddings leren en vervolgens overstappen van recurrente netwerken naar transformers en taalmodellen.

**Vereisten:** Lees het [README-bestand van de NLP-sectie](./lessons/5-NLP/README.md) voordat je iets installeert. Het legt aandachtspunten bij bibliotheken en tips voor GPU-geheugen uit. Volgens het bestand zijn de vereistenbestanden van de lessen verouderd en moet je ze niet ongewijzigd installeren.

| Volgorde | Les | Activiteit | Frameworks | Geschatte tijd |
| -- | -- | -- | -- | -- |
| 13 | [Tekstrepresentatie. BoW en TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Eén notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) of [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Opdracht: [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 tot 2 uur |
| 14 | [Embeddings. Word2Vec en GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Eén notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) of [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Opdracht: [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 tot 2 uur |
| 15 | [Taalmodellering](./lessons/5-NLP/15-LanguageModeling/README.md) | Eén CBoW-notebook: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) of [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Practicum: [een skip-grammodel trainen](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 tot 2 uur, practicum +1 tot 3 uur |
| 16 | [Recurrente neurale netwerken](./lessons/5-NLP/16-RNN/README.md) | Eén notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) of [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Opdracht: [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 tot 2 uur |
| 17 | [Generatieve recurrente netwerken](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Eén notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) of [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Practicum: [tekstgeneratie op woordniveau](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 tot 2 uur, practicum +1 tot 3 uur |
| 18 | [Transformers en BERT](./lessons/5-NLP/18-Transformers/README.md) | Eén notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) of [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Opdracht: [zie de les](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 tot 2 uur |
| 19 | [Named entity recognition](./lessons/5-NLP/19-NER/README.md) | [NER-notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb). Practicum: [medische entiteiten](./lessons/5-NLP/19-NER/lab/README.md), waarvoor je je na registratie een dataset moet downloaden. | Alleen TensorFlow | 1 tot 2 uur, practicum +1 tot 3 uur |
| 20 | [Vooraf getrainde grote taalmodellen](./lessons/5-NLP/20-LangModels/README.md) | [GPT-notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Het voert lokaal een model uit. De gehoste optie in de les is optioneel. | Alleen PyTorch | 1 tot 2 uur |

Opmerkingen bij deze fase:

- Les 20 noemt verschillende modellen als geschiedenis. Ze laten zien hoe het vakgebied zich heeft ontwikkeld. Bekijk voor een actueel gehost model de les en het daarin gelinkte uitfaseringsschema.
- De README van de NLP-sectie raadt een GPU aan voor grote modellen en geeft tips voor problemen met GPU-geheugen.

**Controlepunt.** Je bent klaar om verder te gaan wanneer je:

- Een zin omzet in een bag-of-words- of TF-IDF-vector en kunt uitleggen waarom TF-IDF het gewicht van veelvoorkomende woorden verlaagt.
- Kunt uitleggen wat een woordembedding is en vooraf getrainde embeddings kunt gebruiken.
- Kunt beschrijven hoe een recurrente cel en een LSTM eerdere woorden onthouden.
- Self-attention op hoofdlijnen kunt uitleggen en kunt vertellen hoe BERT verschilt van een recurrent netwerk.
- Kunt vertellen wat perplexiteit meet en wat het verschil is tussen een lokaal en een gehost model.

### Fase 5: Andere technieken (Lessen 21 tot en met 23)

**Doel:** Maak kennis met benaderingen buiten de gangbare neurale netwerken: evolutie, leren met beloningen en groepen agenten.

**Instapniveau:** Voor lessen 21 en 23 is weinig kennis uit eerdere fasen nodig. Les 22 bouwt voort op de lessen over neurale netwerken.

| Volgorde | Les | Doe dit | Frameworks | Geschatte tijd |
| -- | -- | -- | -- | -- |
| 21 | [Genetische algoritmen](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook over genetische algoritmen](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Opdracht: [Diophantische vergelijking](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Eén notebook | 1 tot 2 uur |
| 22 | [Deep reinforcement learning](./lessons/6-Other/22-DeepRL/README.md) | Eén CartPole-notebook: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) of [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Praktijkopdracht: [train een Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 tot 3 uur, praktijkopdracht +1 tot 3 uur |
| 23 | [Multi-agentsystemen](./lessons/6-Other/23-MultiagentSystems/README.md) | Lezen en NetLogo-modellen. Opdracht: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Geen | 1 tot 2 uur |

In les 22 wordt Gymnasium gebruikt. Probeer een notebook met policy gradients of actor-critic uit en vergelijk het daarna met [Deep Q-netwerken in PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), dat de waarde van elke actie leert. Reken extra tijd voor de 400 trainingsafleveringen. De omgeving op het scherm weergeven vereist extra bibliotheken en een beeldscherm. Resultaten van één run met een vaste seed bewijzen niet dat de uitkomsten bij meerdere runs betrouwbaar zijn.

**Controlepunt.** Je bent klaar om verder te gaan wanneer je:

- De stappen van een genetisch algoritme kunt beschrijven: populatie, selectie, kruising en mutatie.
- In je eigen woorden kunt uitleggen wat een policy en een beloning zijn bij reinforcement learning.
- Een Gymnasium-omgeving kunt uitvoeren en kunt beschrijven wat de agent waarneemt en doet.
- Kunt beschrijven wat een NetLogo-model simuleert en wat de beperkingen ervan zijn.

### Fase 6: Ethiek (Les 24)

**Doel:** De principes van verantwoorde AI leren kennen en begrijpen waarom ze belangrijk zijn voor wat je bouwt.

**Instapniveau:** In de lestekst staat dat je de cursus op dit punt bijna hebt afgerond. Daarom kun je deze les het beste als laatste volgen. Je kunt hem desgewenst eerder lezen.

| Volgorde | Les | Doe dit | Frameworks | Geschatte tijd |
| -- | -- | -- | -- | -- |
| 24 | [AI-ethiek en verantwoorde AI](./lessons/7-Ethics/README.md) | Quizzen, lezen en het gekoppelde Microsoft Learn-leertraject voor zelfstudie. | Geen | 20 tot 40 min |

**Controlepunt.** Je bent klaar om de cursus af te ronden wanneer je:

- De zes principes van verantwoorde AI uit de les kunt noemen en van elk een voorbeeld kunt geven.
- Kunt uitleggen waarom alleen de gegevens in balans brengen geen eerlijkheid garandeert.
- Twee tools uit de Responsible AI Toolbox kunt noemen.

## Studietips

1. **Opnieuw opstarten en alles uitvoeren.** Voordat je een notebook vertrouwt, start je de kernel opnieuw op en voer je alle cellen vanaf het begin uit. De pagina over het uitvoeren van de cursus raadt dit aan, omdat oude uitvoer niet laat zien of de huidige code werkt.
2. **Verander één ding tegelijk.** In veel notebooks staan opdrachten waarin je wordt gevraagd de code aan te passen. Verander één instelling, voer de code uit en noteer wat er is veranderd.
3. **Houd een leerlogboek bij.** Schrijf na elke les drie regels: wat je hebt geleerd, wat je niet duidelijk was en wat je hierna wilt proberen.
4. **Maak de quizzen.** De eerste quiz vertelt waar je op moet letten. De tweede laat zien wat je hebt onthouden.
5. **Kies één framework.** Volgens de lessen kun je één framework volgen. Halverwege overstappen maakt vergelijken lastig.
6. **Kies een kleinere optie als trainen langzaam gaat.** In de gids voor probleemoplossing wordt aangeraden voorbeeldgegevens te gebruiken. De NLP-README raadt aan een kleinere minibatchgrootte te gebruiken als het geheugen vol raakt. Bekijk de opgeslagen uitvoer in het notebook als je niet kunt wachten.
7. **Lees voordat je uitvoert.** Controleer code voordat je die uitvoert en laad geen notebooks of modelbestanden van bronnen die je niet vertrouwt.
8. **Houd omgevingen gescheiden.** Als een les een andere bibliotheekversie nodig heeft, maak dan een nieuwe omgeving. Upgrade niet alles in je cursusomgeving.

## Blijf leren

### Microsoft Learn

De README van de cursus bevat links naar deze modules en verzamelingen:

- [Microsoft Learn-verzameling voor deze cursus](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Inleiding tot computer vision met TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Inleiding tot natuurlijke taalverwerking met TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Verantwoordelijke AI-principes en -praktijken omarmen](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Aan de slag met AI-toepassingen en agents in Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Generatieve AI-apps ontwikkelen in Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Andere lesprogramma's

De README van de cursus bevat een lijst met gerelateerde cursussen van hetzelfde team. Dit zijn goede vervolgstappen:

| Als je wilt leren over... | Probeer |
| -- | -- |
| Klassieke machine learning | [ML voor beginners](https://aka.ms/ml-beginners) |
| Werken met gegevens | [Datawetenschap voor beginners](https://aka.ms/datascience-beginners) |
| Toepassingen van generatieve AI | [Generatieve AI voor beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agents | [AI-agents voor beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Het Model Context Protocol | [MCP voor beginners](https://github.com/microsoft/mcp-for-beginners) |

Zie het gedeelte ‘Andere lesprogramma's’ in de [README van de cursus](./README.md) voor de volledige lijst.

### Community

- Word lid van de [Microsoft Foundry Discord-server](https://discord.gg/nTYy5BXMWG) om andere cursisten te ontmoeten.
- Stel productvragen op het [Microsoft Foundry-ontwikkelaarsforum](https://aka.ms/foundry/forum).
- Doe mee aan de [discussies over de cursus](https://github.com/microsoft/AI-For-Beginners/discussions) of [meld een probleem](https://github.com/microsoft/AI-For-Beginners/issues) als je een fout vindt.

## Veelvoorkomende problemen

Deze vermeldingen staan in de [gids voor probleemoplossing](./troubleshoot.md). Begin daar voor de stappen.

| Als je dit ziet... | Lees |
| -- | -- |
| `ModuleNotFoundError` of importfouten, of de verkeerde Python-versie | Problemen met de Python-omgeving (item 2) |
| `jupyter: command not found` | Jupyter is niet geïnstalleerd (item 3) |
| Versieconflicten of waarschuwingen over incompatibele pakketten | Conflicten tussen afhankelijkheidsversies (item 4) |
| Een ontbrekende configuratie of `KeyError` voor een instelling | Omgevingsvariabelen zijn niet ingesteld (item 5) |
| Een notebook dat niet wil openen | Notebook wil niet openen of uitvoeren (item 6) |
| De kernel loopt vast of start opnieuw op, of je hebt onvoldoende geheugen | Kernel loopt vast of reageert niet meer (item 7) |
| Trage notebooks | Notebooks voeren langzaam uit (item 8) |
| Klonen mislukt | De repository wordt niet goed gekloond (item 1) |

Loop je nog steeds vast? Zoek eerst in de [bestaande issues](https://github.com/microsoft/AI-For-Beginners/issues) en open daarna een nieuw issue met de naam van de les en de volledige foutmelding.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->