# Studiehandledning

Den här guiden hjälper dig att planera hur du tar dig igenom kursen AI for Beginners. Den visar var du ska börja, vad du ska göra i varje lektion, hur mycket tid du bör räkna med och hur du vet att du är redo för nästa steg. Den ersätter inte lektionerna. Varje lektionssida och anteckningsbok är fortfarande den främsta källan.

Länkkontroll: länkarna i den här guiden kontrollerades den 11 december 2026.

Relaterade sidor: [kursens README](./README.md), [felsökningsguiden](./troubleshoot.md)och [installationsguiden](./lessons/0-course-setup/setup.md).

## Innehåll

- [Välj din väg](#choose-your-path)
- [Innan du börjar](#before-you-begin)
- [Studieväg](#learning-path)
- [Studietips](#study-tips)
- [Fortsätt lära dig](#keep-learning)
- [Vanliga problem](#common-problems)

## Välj din väg

Välj den rad som passar bäst in på dig. Du kan byta väg när som helst.

| Om du är... | Börja här | Sedan |
| -- | -- | -- |
| Ny inom AI | [Lektion 1](./lessons/1-Intro/README.md), följ sedan [studievägen](#learning-path) i ordning | Gör en lektion i taget. Gör frågesporterna och en anteckningsbok per lektion. |
| Har ont om tid | Det [snabba spåret](#fast-track) nedan | Återkom senare till lektionerna du hoppade över. |
| Redan bekväm med maskininlärning | [Kan du redan ML?](#already-know-ml) nedan | Skumma igenom lektionerna du kan. Stanna upp och gör anteckningsböckerna med sådant som är nytt för dig. |
| Utan GPU eller molnkonto | [Ingen GPU, inget molnkonto](#no-gpu-no-cloud-account) nedan | Börja lokalt. Du behöver inget konto för att komma igång. |
| Välja mellan TensorFlow och PyTorch | [TensorFlow eller PyTorch?](#tensorflow-or-pytorch) nedan | Välj ett och håll dig till det. |
| Nyfiken på språkmodeller som körs som värdtjänst | [Lokala eller värdtjänstbaserade modeller](#local-or-hosted-ai-models) nedan | Gör klart grundlektionerna först. Värdtjänstbaserade modeller är valfria. |

### Ny inom AI

1. Läs avsnittet [Innan du börjar](#before-you-begin) i den här guiden.
2. Valfri uppvärmning: de [nybörjarvänliga exemplen](./examples/README.md) är korta, fristående program. Kontrollera på den sidan vilken Python-version de kräver. Kursens anteckningsböcker behöver Python 3.11 eller 3.12.
3. Följ [studievägen](#learning-path) från lektion 1. Kursen är planerad för 12 veckor med ungefär två lektioner i veckan, men du kan ta det långsammare.

### Snabbspår

Den här följden håller en röd tråd genom kursen: grunderna i neurala nätverk, datorseende, text, språkmodeller och etik. Den hoppar över den symboliska lektionen, lektionen om att skapa ett eget ramverk och de senare lektionerna om datorseende.

| Ordning | Lektion | Varför den ingår i snabbspåret |
| -- | -- | -- |
| 1 | [Lektion 1: Introduktion till AI och dess historia](./lessons/1-Intro/README.md) | Ger dig de begrepp du behöver för allt annat. |
| 2 | [Lektion 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Din första träningsbara modell. |
| 3 | [Lektion 5: Introduktion till ramverk och överanpassning](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Introducerar ditt valda ramverk och överanpassning. |
| 4 | [Lektion 7: Konvolutionella neurala nätverk](./lessons/4-ComputerVision/07-ConvNets/README.md) | Grundidén bakom moderna bildmodeller. |
| 5 | [Lektion 8: Förtränade nätverk och överföringsinlärning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | De flesta projekt börjar med att återanvända befintliga modeller. |
| 6 | [Lektion 13: Textrepresentation](./lessons/5-NLP/13-TextRep/README.md) | Hur text blir till tal. |
| 7 | [Lektion 14: Inbäddningar](./lessons/5-NLP/14-Embeddings/README.md) | Ord som vektorer. |
| 8 | [Lektion 16: Rekurrenta neurala nätverk](./lessons/5-NLP/16-RNN/README.md) | Modeller för sekvenser. |
| 9 | [Lektion 18: Transformatorer](./lessons/5-NLP/18-Transformers/README.md) | Arkitekturen bakom dagens språkmodeller. |
| 10 | [Lektion 20: Förtränade stora språkmodeller](./lessons/5-NLP/20-LangModels/README.md) | Att använda en förtränad språkmodell. |
| 11 | [Lektion 24: AI-etik och ansvarsfull AI](./lessons/7-Ethics/README.md) | Hoppa inte över den här. |

Uppskattad tid för hela följden: cirka 12 till 21 timmar, utan laborationer. Uppskattningarna förklaras i [Innan du börjar](#before-you-begin).

### Kan du redan ML?

Du kan börja mitt i kursen. Lektionerna bygger på idéerna i avsnitt III (neurala nätverk), så skumma först igenom lektionerna 3 till 5. I lektion 5 visas ramverksanteckningsböckerna, så att du snabbt kan komma igång med kursens TensorFlow- eller PyTorch-stil.

| Ditt mål | Börja vid | Anteckningar |
| -- | -- | -- |
| Datorseende | [Lektion 7: Konvolutionella neurala nätverk](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lektion 6 handlar om bildbehandling med OpenCV. Gör den om du inte har använt OpenCV. |
| Naturlig språkbehandling | [Lektion 13: Textrepresentation](./lessons/5-NLP/13-TextRep/README.md) | Läs [README-filen för NLP-avsnittet](./lessons/5-NLP/README.md) först. Där listas förbehåll kring biblioteken. |
| Språkmodeller | [Lektion 18: Transformatorer](./lessons/5-NLP/18-Transformers/README.md), sedan [lektion 20](./lessons/5-NLP/20-LangModels/README.md) | Lektion 14 och lektion 16 ger användbar bakgrund. |
| Förstärkningsinlärning, genetiska algoritmer eller agenter | [Avsnitt VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | De här lektionerna är till stor del fristående från de andra. |

### Ingen GPU, inget molnkonto

Du kan gå igenom hela kursen på din egen dator. Sidan [Så här kör du koden](./lessons/0-course-setup/how-to-run.md) säger att du kan följa den utan ett Azure-konto, en prenumeration eller en API-nyckel för modeller.

- Börja med de tidiga lektionerna. De använder små exempel.
- I senare lektioner om datorseende och NLP tränas större modeller. I lektionstexten står det att vissa uppgifter "inte enkelt kan lösas på CPU:n" (lektion 8), och README-filen för NLP-avsnittet rekommenderar en GPU för stora modeller. Om träningen går långsamt kan du använda ett mindre alternativ (se [studietips](#study-tips)) eller läsa anteckningsbokens sparade utdata i stället för att köra den igen.
- I Windows utan WSL stöder TensorFlow 2.11 och senare inte CUDA-GPU:er. Instruktionerna för att köra koden föreslår WSL2, Linux eller körning på CPU.
- Binder blockerar viss webbåtkomst, så anteckningsböcker som hämtar datauppsättningar eller modeller kan misslyckas där.
- Det finns kostnadsfria GPU-alternativ, till exempel Google Colab, men du behöver inte använda dem för att komma igång.

### TensorFlow eller PyTorch?

De flesta lektioner har två versioner av en anteckningsbok. I lektion 5 står det att du kan välja det ramverk du föredrar och bara gå igenom de matchande anteckningsböckerna. Läs dock minst en version i sin helhet, eftersom anteckningsböckerna också innehåller teori.

| Lektion | Vad finns |
| -- | -- |
| 2, 3, 4, 6, 21 | Ingen uppdelning mellan PyTorch och TensorFlow. De här anteckningsböckerna importerar ingetdera ramverket. |
| 5 | PyTorch, TensorFlow med Keras (på låg nivå)samt Keras (på hög nivå). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | En PyTorch-anteckningsbok och en TensorFlow-anteckningsbok. |
| 8 | Överföringsinlärning med PyTorch och TensorFlow. Anteckningsboken "Adversarial Cat" finns endast för TensorFlow. |
| 11 | Två anteckningsböcker som lär ut olika saker. TensorFlow-versionen behandlar en naiv kakelmetod och regression med begränsningsrutor i Keras. PyTorch-versionen bygger upp IoU, icke-maximal undertryckning och genomsnittlig precision samt kör en förtränad detektor. Läs båda. |
| 19 | Endast TensorFlow. |
| 20 | Endast PyTorch. |
| 23, 24 | Inget ramverk. Lektion 23 använder NetLogo. Lektion 24 består av läsning. |

Kontrollera lektionssidan innan du installerar något. NLP-lektionerna har till exempel en kravfil för PyTorch-anteckningsböckerna och en annan för TensorFlow-anteckningsböckerna, och TensorFlow-anteckningsboken för namngivna entiteter behöver en datauppsättning som du först hämtar från Kaggle.

### Lokala eller värdtjänstbaserade AI-modeller

Det här motsvarar avsnittet "Välj din väg" i [kursens README](./README.md).

| | Lokal väg (börja här) | Värdtjänstbaserad väg (valfritt) |
| -- | -- | -- |
| Var modellen körs | På din dator | I ditt eget Microsoft Foundry-projekt |
| Vad du behöver | Inget Azure-konto, ingen prenumeration och ingen API-nyckel | En Azure-prenumeration och inloggning med Microsoft Entra ID |
| Kostnad | Din egen maskinvara | Användningen kan kosta pengar |
| Vem som hanterar modellen | Du | Tjänsten. Modeller tas ur bruk enligt ett publicerat schema. |

Grundlektionerna kräver inte den värdtjänstbaserade vägen. Exempelanteckningsboken i lektion 20 kör en modell lokalt. Lektionerna om värdtjänstbaserade modeller är valfria: [laboration med MAI-bildmodellen](./lessons/4-ComputerVision/X1-MAIVision/README.md) kräver ett Azure-konto, kostar pengar per bild och har inte testats mot en aktiv tjänst. Om du provar en värdtjänstbaserad modell bör du först kontrollera [schemat för när modeller tas ur bruk](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) och läsa lektionen för att se vilken modell som används för närvarande.

## Innan du börjar

### Vad du behöver kunna

- **Grundläggande Python.** Du bör kunna läsa korta skript: variabler, loopar, funktioner och listor. Du behöver inte vara expert.
- **Matematik på skolnivå.** Medelvärden, enkel sannolikhetslära och grundläggande förståelse för grafer räcker för att komma igång. Lektionerna förklarar resten efter hand, inklusive gradientnedstigning.
- **Nyfikenhet.** Du kommer att ändra kod och se vad som händer.

Kursen lär inte ut avancerad matematik. README-filen hänvisar till en lärobok för det.

### Konfigurera datorn

1. Läs [Kom igång med den här kursplanen](./lessons/0-course-setup/setup.md).
2. Följ [Så här kör du koden](./lessons/0-course-setup/how-to-run.md). Den lokala vägen använder miniconda och en miljö med namnet `ai4beg`.
3. Använd Python 3.11 eller 3.12. I [felsökningsguiden](./troubleshoot.md) står det att de låsta versionerna av Keras, TensorFlow och Gensim inte går att installera med äldre eller nyare Python-versioner.
4. Håll inkompatibla lektionsberoenden i separata miljöer, som instruktionerna för att köra koden rekommenderar.

Om du föredrar att inte installera något ännu kan du läsa lektionerna på GitHub och titta på de sparade utdataresultaten i anteckningsböckerna.

### Vad nivåerna i den här guiden betyder

Lektionerna har inga egna nivåbeteckningar. Den här guiden använder tre beteckningar som hjälp vid planeringen:

| Beteckning | Betydelse |
| -- | -- |
| Nybörjare | Mestadels läsning och små kodändringar. Körs snabbt på en bärbar dator. |
| Medel | Du tränar en modell eller arbetar med en större datauppsättning. Räkna med väntetid. |
| Avancerad | Extra bibliotek, stora nedladdningar eller en GPU är till stor hjälp. |

### Om tidsuppskattningarna

Alla tider i den här guiden är uppskattningar för planering, inte löften. De är intervall som baseras på hur mycket läsning och hur många anteckningsböcker en lektion innehåller. De förutsätter att du:

- läser lektionssidan och gör frågesporterna: 20 till 40 minuter.
- arbetar igenom en anteckningsbok: 45 till 90 minuter.
- lägger till 1 till 3 timmar för laborationer.

De inkluderar inte konfigurering, nedladdning av datauppsättningar och modeller eller långa träningskörningar. Tidsåtgången beror på din maskinvara.

### Frågesporter

Varje lektion har ett frågeprov före föreläsningen och ett efter. De är inte höginsatsprov. Det första frågeprovet förbereder dig för ämnet och det andra hjälper dig att komma ihåg det. Alla frågeprov finns i [den digitala frågeprovappen](https://ff-quizzes.netlify.app/), och varje lektion länkar till sitt eget. Du kan också köra frågeprovappen lokalt från `etc/quiz-app` mappen, enligt vad [kursens README](./README.md#quizzes) förklarar.

### Vad som kan kosta pengar

- Grundkursen kräver ingen betaltjänst när du kör den på din egen dator.
- Alternativ med värdtjänstbaserade modeller är valfria och kan medföra kostnader på din Azure-prenumeration. MAI-bildlaborationen kostar pengar per bild.
- Moln-GPU-maskiner (till exempel virtuella Azure-datorer) kan också medföra kostnader. Kontrollera priserna och stäng av maskinen när du är klar.

## Studieväg

Vägen följer kursens avsnitt. I varje tabell listar "Gör detta" aktiviteterna från lektionsmappen. Aktiviteter märkta **Valfritt** eller **Extra** kan hoppas över.

För varje lektion fungerar rutinen i [stegen för självstudier](./lessons/0-course-setup/setup.md) bra:

1. Gör quizet före lektionen.
2. Läs lektionssidan.
3. Kör en notebook och prova utmaningen i den.
4. Gör quizet efter lektionen.
5. Gör labben eller uppgiften, om det finns någon.

### Steg 1: Grunderna (Lektion 1 och 2)

**Mål:** Förstå vad AI är, hur området har utvecklats och hur symbolisk AI representerar kunskap.

**Förkunskaper:** Du behöver inte konfigurera något för att läsa lektion 1. Lektion 2 innehåller notebooks, så gör klart [konfigurationen](#set-up-your-computer) först.

| Ordning | Lektion | Gör detta | Ramverk | Beräknad tid |
| -- | -- | -- | -- | -- |
| 1 | [Introduktion till och historik om AI](./lessons/1-Intro/README.md) | Quiz, läsning, utmaning. Uppgift (valfri): [Game Jam](./lessons/1-Intro/assignment.md), en kort uppsats. | Inga | 20 till 40 min, plus cirka 1 h för uppsatsen |
| 2 | [Kunskapsrepresentation och expertsystem](./lessons/2-Symbolic/README.md) | Quiz, läsning. Notebooks: [Djur](./lessons/2-Symbolic/Animals.ipynb) (expertsystem), [Familjeontologi](./lessons/2-Symbolic/FamilyOntology.ipynb), [Begreppsgraf](./lessons/2-Symbolic/MSConceptGraph.ipynb). Uppgift (valfri): [Skapa en ontologi](./lessons/2-Symbolic/assignment.md). | Inga | 2 till 4 h för alla tre notebooks |

**Avstämning.** Du är redo att gå vidare när du kan:

- Förklara skillnaden mellan svag AI och stark AI samt beskriva Turingtestet.
- Skilja det top-down-baserade angreppssättet från det bottom-up-baserade angreppssättet inom AI.
- Förklara skillnaden mellan framåt- och bakåtslutsats i ett expertsystem.
- Beskriva vad en ontologi är och ge ett enkelt exempel.

### Steg 2: Neurala nätverk (Lektion 3 till 5)

**Mål:** Bygga ett neuralt nätverk för hand och sedan se hur ramverk gör det enklare. Lära dig att upptäcka överanpassning.

**Förkunskaper:** Python och Jupyter ska fungera på din dator. Välj TensorFlow eller PyTorch nu.

| Ordning | Lektion | Gör detta | Ramverk | Beräknad tid |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quiz, läsning, [Perceptron-notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Labb: [klassificering med flera klasser](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | En notebook | 1 till 2 h, labb +1 till 3 h |
| 4 | [Flerskiktsperceptron och att skapa vårt eget ramverk](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quiz, läsning, [OwnFramework-notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Labb: [MNIST med ditt eget ramverk](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | En notebook | 1 till 2 h, labb +1 till 3 h |
| 5 | [Introduktion till ramverk och överanpassning](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quiz, läsning. Ett av: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow med Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), eller [Keras (högnivå)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Labb: [klassificering med PyTorch eller TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 till 3 h, labb +1 till 3 h |

Avsnittsöversikten [introducerar](./lessons/3-NeuralNetworks/README.md) neuronen som modell. Om du vill gå snabbt fram står det i lektion 5 att du kan hoppa över notebooksen på låg nivå och gå direkt till den på hög nivå.

**Avstämning.** Du är redo att gå vidare när du kan:

- Beskriva en artificiell neuron som indata, vikter och en aktiveringsfunktion.
- Förklara med egna ord vad gradientnedstigning och backpropagation gör.
- Träna en modell på MNIST-siffror och redovisa dess träffsäkerhet.
- Berätta hur du kan upptäcka överanpassning och nämna ett sätt att minska den.

### Steg 3: Datorseende (Lektion 6 till 12 samt extramaterial)

**Mål:** Arbeta med bilder: bearbeta dem, klassificera dem, generera dem, hitta objekt i dem och märka ut pixlar.

**Förkunskaper:** Känn dig bekväm med avstämningen för steg 2. Flera notebooks här hämtar datauppsättningar eller förtränade modeller.

| Ordning | Lektion | Gör detta | Ramverk | Beräknad tid |
| -- | -- | -- | -- | -- |
| 6 | [Introduktion till datorseende. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV-notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Labb: [upptäck rörelse med optiskt flöde](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 till 2 h, labb +1 till 3 h |
| 7 | [Konvolutionella neurala nätverk](./lessons/4-ComputerVision/07-ConvNets/README.md) | En notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Läsning: [CNN-arkitekturer](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Labb: [husdjursansikten](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 till 2 h, labb +1 till 3 h |
| 8 | [Förtränade nätverk och överföringsinlärning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | En notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Läsning: [Träningstips](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Extra: [Motsträvig katt](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Labb: [Oxford Pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 till 3 h, labb +1 till 3 h |
| 9 | [Autoenkodare och VAE:er](./lessons/4-ComputerVision/09-Autoencoders/README.md) | En notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Uppgiften finns i slutet av TensorFlow-notebooken. | PyTorch, TensorFlow | 1 till 2 h |
| 10 | [Generativa adversariella nätverk och stilöverföring](./lessons/4-ComputerVision/10-GANs/README.md) | En notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Valfritt: [Stilöverföring](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 till 3 h |
| 11 | [Objektdetektering](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Båda notebooksen lär ut olika saker: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) och [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Labb: [detektering av huvuden](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 till 2 h per notebook, labb +1 till 3 h |
| 12 | [Semantisk segmentering. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | En notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Labb: [segmentering av kroppar](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), vilket kräver att du hämtar en datauppsättning manuellt från Kaggle. | PyTorch, TensorFlow | 1 till 2 h, labb +1 till 3 h |
| Valfritt | [Generera och redigera bilder med en MAI-bildmodell](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI-notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Körs som värdtjänst, kräver ett Azure-konto, kostar pengar per bild och har inte validerats live. Se lektionen för aktuell modell. | Modell som körs som värdtjänst | 1 till 2 h, plus Azure-konfiguration |
| Extra | [Multimodala nätverk, CLIP och VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP-notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Se lektionen | 1 till 2 h |

Anteckningar för det här steget:

- Lektion 15 innehåller också [träning av Word2Vec och FastText med Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Den tränar dina egna vektorer och jämför dem i en nyhetsklassificerare. Använd dess [separata krav](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) med Python 3.11 eller 3.12.
- I [README-filen för lektion 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) står det att VAE-avsnittet i TensorFlow-notebooken använder äldre API:er som Keras 3 inte stöder, och hänvisar i stället till ett Keras-exempel.
- I [README-filen för lektion 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) anges att YOLO-artiklarna är historiska. Läs dem för att ta del av idéerna.
- MAI-labben skapar och redigerar bilder. Den klassificerar eller detekterar inte, så den ersätter inte lektion 7 till 12.

**Avstämning.** Du är redo att gå vidare när du kan:

- Läsa in en bild med OpenCV och tillämpa ett enkelt filter eller en enkel åtgärd.
- Förklara vad filtren i ett konvolutionellt nätverk gör och vad en pyramidarkitektur är.
- Beskriva överföringsinlärning och använda ett förtränat nätverk som en egenskapsextraktor.
- Förklara hur en generator och en diskriminator tränas mot varandra.
- Definiera IoU och icke-maximal undertryckning samt säga vad segmentering tillför utöver detektering.

### Steg 4: Naturlig språkbehandling (Lektion 13 till 20)

**Mål:** Omvandla text till tal, lära dig ordinbäddningar och sedan gå från återkommande nätverk till transformatorer och språkmodeller.

**Förkunskaper:** Läs [README-filen för NLP-avsnittet](./lessons/5-NLP/README.md) innan du installerar något. Där förklaras begränsningar i biblioteken och tips om GPU-minne. Det står att lektionsfilerna med krav är historiska och inte ska installeras oförändrade.

| Ordning | Lektion | Gör detta | Ramverk | Beräknad tid |
| -- | -- | -- | -- | -- |
| 13 | [Textrepresentation. BoW och TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | En notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Uppgift: [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 till 2 h |
| 14 | [Inbäddningar. Word2Vec och GloVe](./lessons/5-NLP/14-Embeddings/README.md) | En notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Uppgift: [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 till 2 h |
| 15 | [Språkmodellering](./lessons/5-NLP/15-LanguageModeling/README.md) | En CBoW-notebook: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Labb: [träna en skip-gram-modell](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 till 2 h, labb +1 till 3 h |
| 16 | [Återkommande neurala nätverk](./lessons/5-NLP/16-RNN/README.md) | En notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Uppgift: [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 till 2 h |
| 17 | [Generativa återkommande nätverk](./lessons/5-NLP/17-GenerativeNetworks/README.md) | En notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Labb: [textgenerering på ordnivå](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 till 2 h, labb +1 till 3 h |
| 18 | [Transformatorer och BERT](./lessons/5-NLP/18-Transformers/README.md) | En notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Uppgift: [se lektionen](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 till 2 h |
| 19 | [Igenkänning av namngivna entiteter](./lessons/5-NLP/19-NER/README.md) | [NER-notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb). Labb: [medicinska entiteter](./lessons/5-NLP/19-NER/lab/README.md), vilket kräver en datauppsättning som du hämtar efter att ha registrerat dig. | Endast TensorFlow | 1 till 2 h, labb +1 till 3 h |
| 20 | [Förtränade stora språkmodeller](./lessons/5-NLP/20-LangModels/README.md) | [GPT-notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Den kör en modell lokalt. Alternativet att använda en värdtjänst i lektionen är valfritt. | Endast PyTorch | 1 till 2 h |

Anteckningar för det här steget:

- Lektion 20 nämner flera modeller som historik. De visar hur området har utvecklats. För en aktuell modell som körs som värdtjänst, se lektionen och schemat för avveckling som den länkar till.
- README-filen för NLP-avsnittet rekommenderar en GPU för stora modeller och ger tips på hur du hanterar problem med GPU-minne.

**Kontrollpunkt.** Du är redo att gå vidare när du kan:

- Omvandla en mening till en bag-of-words- eller TF-IDF-vektor och förklara varför TF-IDF sänker vikten för vanliga ord.
- Förklara vad en ordinbäddning är och använda förtränade inbäddningar.
- Beskriva hur en rekurrent cell och en LSTM kommer ihåg tidigare ord.
- Förklara självuppmärksamhet på en övergripande nivå och säga hur BERT skiljer sig från ett rekurrent nätverk.
- Säga vad perplexitet mäter och vad skillnaden är mellan en lokal och en driftad modell.

### Steg 5: Andra tekniker (Lektionerna 21 till 23)

**Mål:** Se metoder utanför det vanliga inom neurala nätverk: evolution, belöningsinlärning och grupper av agenter.

**Förkunskaper:** Lektion 21 och 23 kräver inte mycket från tidigare steg. Lektion 22 bygger vidare på lektionerna om neurala nätverk.

| Ordning | Lektion | Gör så här | Ramverk | Beräknad tid |
| -- | -- | -- | -- | -- |
| 21 | [Genetiska algoritmer](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Genetisk anteckningsbok](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Uppgift: [Diofantisk ekvation](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | En anteckningsbok | 1 till 2 timmar |
| 22 | [Djup förstärkningsinlärning](./lessons/6-Other/22-DeepRL/README.md) | En CartPole-anteckningsbok: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) eller [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboration: [träna en Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 till 3 timmar, laboration +1 till 3 timmar |
| 23 | [Multiagentsystem](./lessons/6-Other/23-MultiagentSystems/README.md) | Läsning och NetLogo-modeller. Uppgift: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Inget | 1 till 2 timmar |

Lektion 22 använder Gymnasium. När du har testat en anteckningsbok med policygradient eller aktör-kritiker kan du jämföra den med [Deep Q-Networks i PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), som lär sig värdet av varje åtgärd. Räkna med extra tid för dess 400 träningsavsnitt. För att rita upp miljön på skärmen behövs extra bibliotek och en skärm. Resultat från en enda körning med ett startvärde visar inte att metoden är tillförlitlig över flera körningar.

**Kontrollpunkt.** Du är redo att gå vidare när du kan:

- Beskriva stegen i en genetisk algoritm: population, urval, överkorsning och mutation.
- Förklara med egna ord vad en policy och en belöning är inom förstärkningsinlärning.
- Köra en Gymnasium-miljö och beskriva vad agenten observerar och gör.
- Beskriva vad en NetLogo-modell simulerar och vilka begränsningar den har.

### Steg 6: Etik (Lektion 24)

**Mål:** Lära dig principerna för ansvarsfull AI och varför de är viktiga för det du bygger.

**Förkunskaper:** Lektionstexten säger att du nästan har gått klart kursen vid det här laget, så den fungerar bäst som den sista lektionen. Du kan läsa den tidigare om du vill.

| Ordning | Lektion | Gör så här | Ramverk | Beräknad tid |
| -- | -- | -- | -- | -- |
| 24 | [AI-etik och ansvarsfull AI](./lessons/7-Ethics/README.md) | Frågesporter, läsning och den länkade Microsoft Learn-sökvägen för självstudier. | Inget | 20 till 40 minuter |

**Kontrollpunkt.** Du är redo att avsluta kursen när du kan:

- Nämna de sex principerna för ansvarsfull AI i lektionen och ge ett exempel på var och en.
- Förklara varför balansering av data i sig inte garanterar rättvisa.
- Nämna två verktyg från Responsible AI Toolbox.

## Studietips

1. **Starta om och kör allt.** Innan du litar på en anteckningsbok startar du om kärnan och kör alla celler uppifrån och ned. Sidan om hur du kör anteckningsboken rekommenderar detta, eftersom gamla utdata inte visar om den aktuella koden fungerar.
2. **Ändra en sak i taget.** Många anteckningsböcker innehåller utmaningar där du ska justera koden. Ändra en inställning, kör den och skriv ned vad som förändrades.
3. **För en inlärningslogg.** Skriv tre rader efter varje lektion: vad du lärde dig, vad som var oklart och vad du vill prova härnäst.
4. **Gör frågesporterna.** Den första frågesporten talar om vad du ska hålla utkik efter. Den andra visar vad du har lärt dig.
5. **Välj ett ramverk.** Lektionerna säger att du kan följa ett ramverk. Det blir svårt att jämföra om du byter mitt i kursen.
6. **Använd ett mindre alternativ om träningen går långsamt.** Felsökningsguiden föreslår att du använder exempeldata, och NLP-README-filen föreslår en mindre minibatchstorlek om minnet tar slut. Läs de sparade utdata i anteckningsboken om du inte kan vänta.
7. **Läs innan du kör.** Granska koden innan du kör den och läs inte in anteckningsböcker eller modellfiler från källor du inte litar på.
8. **Håll miljöerna åtskilda.** Om en lektion kräver en annan biblioteksversion skapar du en ny miljö. Uppgradera inte allt i kursmiljön.

## Fortsätt lära dig

### Microsoft Learn

Kursens README-fil länkar till följande moduler och samlingar:

- [Microsoft Learn-samling för den här kursen](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introduktion till datorseende med TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introduktion till naturlig språkbehandling med TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Anamma principer och metoder för ansvarsfull AI](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Kom igång med AI-program och agenter på Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Utveckla generativa AI-appar i Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Andra kursplaner

Kursens README-fil listar relaterade kurser från samma team. De här är bra nästa steg:

| Om du vill lära dig ... | Prova |
| -- | -- |
| Klassisk maskininlärning | [ML for Beginners](https://aka.ms/ml-beginners) |
| Arbeta med data | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Generativa AI-appar | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agenter | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Se avsnittet "Other Curricula" i [kursens README-fil](./README.md) för hela listan.

### Gemenskap

- Gå med i [Microsoft Foundry Discord-servern](https://discord.gg/nTYy5BXMWG) för att träffa andra som lär sig.
- Ställ produktfrågor i [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum).
- Gå med i [kursdiskussionerna](https://github.com/microsoft/AI-For-Beginners/discussions) eller [skapa ett ärende](https://github.com/microsoft/AI-For-Beginners/issues) om du hittar ett fel.

## Vanliga problem

De här posterna finns i [felsökningsguiden](./troubleshoot.md). Börja där och följ stegen.

| Om du ser ... | Läs |
| -- | -- |
| `ModuleNotFoundError` eller importfel, eller fel Python-version | Problem med Python-miljön (punkt 2) |
| `jupyter: command not found` | Jupyter är inte installerat (punkt 3) |
| Versionskonflikter eller varningar om inkompatibla paket | Versionskonflikter för beroenden (punkt 4) |
| En konfiguration som saknas eller `KeyError` för en inställning | Miljövariabler är inte angivna (punkt 5) |
| En anteckningsbok som inte går att öppna | Anteckningsboken går inte att öppna eller köra (punkt 6) |
| Kärnan kraschar eller startar om, eller så tar minnet slut | Kärnan kraschar eller låser sig (punkt 7) |
| Långsamma anteckningsböcker | Anteckningsböcker körs långsamt (punkt 8) |
| Kloningen misslyckas | Det går inte att klona databasen korrekt (punkt 1) |

Har du fortfarande problem? Sök först bland [befintliga ärenden](https://github.com/microsoft/AI-For-Beginners/issues) och skapa sedan ett nytt ärende med lektionsnamnet och hela felmeddelandet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->