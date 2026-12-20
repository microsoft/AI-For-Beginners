# Studievejledning

Denne vejledning hjælper dig med at planlægge dit forløb gennem kurset AI for Beginners. Den viser, hvor du skal begynde, hvad du skal lave i hver lektion, hvor lang tid du bør afsætte, og hvordan du kan se, at du er klar til næste trin. Den erstatter ikke lektionerne. Siden for hver lektion og dens notesbog er altid den autoritative kilde.

Linkkontrol: Linkene i denne vejledning blev kontrolleret den 11. december 2026.

Relaterede sider: [kursets README](./README.md), [fejlfindingsvejledningen](./troubleshoot.md)og [installationsvejledningen](./lessons/0-course-setup/setup.md).

## Indhold

- [Vælg dit forløb](#choose-your-path)
- [Før du begynder](#before-you-begin)
- [Læringsforløb](#learning-path)
- [Studietips](#study-tips)
- [Fortsæt med at lære](#keep-learning)
- [Almindelige problemer](#common-problems)

## Vælg dit forløb

Vælg den række, der passer bedst på dig. Du kan til enhver tid skifte forløb.

| Hvis du er... | Begynd her | Derefter |
| -- | -- | -- |
| Ny inden for AI | [Lektion 1](./lessons/1-Intro/README.md), og følg derefter [Læringsforløbet](#learning-path) i rækkefølge | Tag én lektion ad gangen. Tag quizzerne, og gennemgå én notesbog pr. lektion. |
| Har ikke meget tid | Det [hurtige forløb](#fast-track) nedenfor | Vend senere tilbage til de lektioner, du sprang over. |
| Har allerede et godt kendskab til maskinlæring | [Kender du allerede til ML?](#already-know-ml) nedenfor | Skim de lektioner, du kender. Stop op og gennemgå notesbøgerne om emner, du ikke kender. |
| Uden en GPU eller en cloudkonto | [Ingen GPU, ingen cloudkonto](#no-gpu-no-cloud-account) nedenfor | Begynd lokalt. Du behøver ikke en konto for at komme i gang. |
| Valg mellem TensorFlow og PyTorch | [TensorFlow eller PyTorch?](#tensorflow-or-pytorch) nedenfor | Vælg én, og hold dig til den. |
| Nysgerrig på hostede sprogmodeller | [Lokale eller hostede modeller](#local-or-hosted-ai-models) nedenfor | Gennemfør først kernedelen af lektionerne. Hostede modeller er valgfrie. |

### Ny inden for AI

1. Læs afsnittet [Før du begynder](#before-you-begin) i denne vejledning.
2. Valgfri opvarmning: de [begyndervenlige eksempler](./examples/README.md) er korte, selvstændige programmer. Se på siden, hvilken version af Python den kræver. Kursets notesbøger kræver Python 3.11 eller 3.12.
3. Følg [Læringsforløbet](#learning-path) fra lektion 1. Kurset er planlagt til 12 uger med cirka to lektioner om ugen, men du kan tage det langsommere.

### Hurtigt forløb

Denne rækkefølge holder en rød tråd gennem kurset: grundlæggende neurale netværk, syn, tekst, sprogmodeller og etik. Den springer den symbolske lektion, lektionen om at bygge sit eget framework og de senere synslektioner over.

| Rækkefølge | Lektion | Hvorfor den er med i det hurtige forløb |
| -- | -- | -- |
| 1 | [Lektion 1: Introduktion til og historien om AI](./lessons/1-Intro/README.md) | Giver dig det ordforråd, du skal bruge til alt det øvrige. |
| 2 | [Lektion 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Din første model, der kan trænes. |
| 3 | [Lektion 5: Introduktion til frameworks og overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Introducerer dit valgte framework og overfitting. |
| 4 | [Lektion 7: Konvolutionelle neurale netværk](./lessons/4-ComputerVision/07-ConvNets/README.md) | Grundideen bag moderne billedmodeller. |
| 5 | [Lektion 8: Forhåndstrænede netværk og overførselslæring](./lessons/4-ComputerVision/08-TransferLearning/README.md) | De fleste projekter begynder med at genbruge eksisterende modeller. |
| 6 | [Lektion 13: Tekstrepræsentation](./lessons/5-NLP/13-TextRep/README.md) | Sådan bliver tekst til tal. |
| 7 | [Lektion 14: Indlejringer](./lessons/5-NLP/14-Embeddings/README.md) | Ord som vektorer. |
| 8 | [Lektion 16: Tilbagevendende neurale netværk](./lessons/5-NLP/16-RNN/README.md) | Modeller til sekvenser. |
| 9 | [Lektion 18: Transformers](./lessons/5-NLP/18-Transformers/README.md) | Arkitekturen bag nutidens sprogmodeller. |
| 10 | [Lektion 20: Forhåndstrænede store sprogmodeller](./lessons/5-NLP/20-LangModels/README.md) | Brug af en forhåndstrænet sprogmodel. |
| 11 | [Lektion 24: AI-etik og ansvarlig AI](./lessons/7-Ethics/README.md) | Spring ikke denne over. |

Den anslåede tid for hele forløbet er cirka 12 til 21 timer uden laboratorieøvelser. Anslagene forklares i [Før du begynder](#before-you-begin).

### Kender du allerede til ML?

Du kan begynde midt i kurset. Lektionerne bygger på idéerne i afsnit III (neurale netværk), så skim først lektion 3 til 5. I lektion 5 gennemgås notesbøgerne til de forskellige frameworks, så du hurtigt kan komme ind i kursets TensorFlow- eller PyTorch-stil.

| Dit mål | Begynd ved | Bemærkninger |
| -- | -- | -- |
| Computersyn | [Lektion 7: Konvolutionelle neurale netværk](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lektion 6 handler om billedbehandling med OpenCV. Tag den, hvis du ikke har brugt OpenCV før. |
| Behandling af naturligt sprog | [Lektion 13: Tekstrepræsentation](./lessons/5-NLP/13-TextRep/README.md) | Læs først [README-filen for NLP-afsnittet](./lessons/5-NLP/README.md) . Den beskriver forbehold vedrørende biblioteker. |
| Sprogmodeller | [Lektion 18: Transformers](./lessons/5-NLP/18-Transformers/README.md), derefter [lektion 20](./lessons/5-NLP/20-LangModels/README.md) | Lektion 14 og lektion 16 giver nyttig baggrundsviden. |
| Forstærkningslæring, genetiske algoritmer eller agenter | [Afsnit VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Disse lektioner er stort set uafhængige af de øvrige. |

### Ingen GPU, ingen cloudkonto

Du kan gennemgå hele kurset på din egen computer. Siden [Sådan kører du koden](./lessons/0-course-setup/how-to-run.md) forklarer, at du kan følge kurset uden en Azure-konto, et abonnement eller en model-API-nøgle.

- Begynd med de tidlige lektioner. De bruger små eksempler.
- I de senere lektioner om syn og NLP trænes større modeller. I lektionsteksten står der, at nogle opgaver "ikke er lette at løse på CPU'en" (lektion 8), og README-filen for NLP-afsnittet anbefaler en GPU til store modeller. Hvis træningen går langsomt, kan du bruge en mindre mulighed (se [Studietips](#study-tips)) eller læse notesbogens gemte output i stedet for at køre den igen.
- På oprindelig Windows understøtter TensorFlow 2.11 og nyere ikke CUDA-GPU'er. Vejledningen til at køre koden foreslår WSL2, Linux eller kørsel på CPU.
- Binder begrænser visse former for webadgang, så notesbøger, der henter datasæt eller modeller, kan fejle dér.
- Der findes gratis GPU-muligheder, såsom Google Colab, men du behøver dem ikke for at komme i gang.

### TensorFlow eller PyTorch?

De fleste lektioner har begge versioner af en notesbog. I lektion 5 står der, at du kan vælge dit foretrukne framework og kun gennemgå de tilsvarende notesbøger. Sørg dog for at læse mindst én version grundigt, fordi notesbøgerne også formidler teori.

| Lektion | Hvad findes der |
| -- | -- |
| 2, 3, 4, 6, 21 | Ingen opdeling i PyTorch og TensorFlow. Disse notesbøger importerer ikke nogen af frameworkene. |
| 5 | PyTorch, TensorFlow med Keras (på lavt niveau), og Keras (på højt niveau). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | En PyTorch-notesbog og en TensorFlow-notesbog. |
| 8 | Overførselslæring med PyTorch og TensorFlow. Notesbogen "Adversarial Cat" bruger kun TensorFlow. |
| 11 | To notesbøger, der underviser i forskellige ting. TensorFlow-notesbogen gennemgår en naiv flisetilgang og regression af afgrænsningsbokse i Keras. PyTorch-notesbogen bygger IoU, non-maximum suppression og Average Precision og kører en forhåndstrænet detektor. Læs dem begge. |
| 19 | Kun TensorFlow. |
| 20 | Kun PyTorch. |
| 23, 24 | Intet framework. Lektion 23 bruger NetLogo. Lektion 24 består af læsning. |

Tjek lektionssiden, før du installerer noget. NLP-lektionerne har for eksempel én requirements-fil til PyTorch-notesbøgerne og en anden til TensorFlow-notesbøgerne, og TensorFlow-notesbogen om genkendelse af navngivne entiteter kræver et datasæt, som du først skal hente fra Kaggle.

### Lokale eller hostede AI-modeller

Dette svarer til afsnittet "Vælg din rute" i [kursets README](./README.md).

| | Lokal rute (begynd her) | Hostet rute (valgfri) |
| -- | -- | -- |
| Hvor modellen kører | På din computer | I dit eget Microsoft Foundry-projekt |
| Det skal du bruge | Ingen Azure-konto, abonnement eller API-nøgle | Et Azure-abonnement og et Microsoft Entra ID-login |
| Pris | Din egen hardware | Brug kan koste penge |
| Hvem administrerer modellen | Dig | Tjenesten. Modeller tages ud af drift efter en offentliggjort tidsplan. |

Kernedelen af lektionerne kræver ikke den hostede rute. Eksempelnotesbogen i lektion 20 kører en model lokalt. Lektionerne om hostede modeller er valgfrie: [laboratorieøvelsen med MAI-billedmodellen](./lessons/4-ComputerVision/X1-MAIVision/README.md) kræver en Azure-konto, koster penge pr. billede og er ikke blevet testet mod en aktiv tjeneste. Hvis du prøver en hostet model, skal du først tjekke [tidsplanen for udfasning](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) og se lektionen for at finde den aktuelle model.

## Før du begynder

### Det skal du vide

- **Grundlæggende Python.** Du skal kunne læse korte scripts med variabler, løkker, funktioner og lister. Du behøver ikke være ekspert.
- **Matematik på gymnasieniveau.** Gennemsnit, enkel sandsynlighedsregning og forståelse af grafer er nok til at komme i gang. Lektionerne forklarer resten undervejs, herunder gradient descent.
- **Nysgerrighed.** Du kommer til at ændre kode og se, hvad der sker.

Kurset underviser ikke i avanceret matematik. README-filen henviser til en lærebog om det.

### Konfigurer din computer

1. Læs [Kom godt i gang med dette pensum](./lessons/0-course-setup/setup.md).
2. Følg [Sådan kører du koden](./lessons/0-course-setup/how-to-run.md). Den lokale rute bruger miniconda og et miljø med navnet `ai4beg`.
3. Brug Python 3.11 eller 3.12. I [fejlfindingsvejledningen](./troubleshoot.md) står der, at de fastlåste versioner af Keras, TensorFlow og Gensim ikke kan installeres på ældre eller nyere Python-versioner.
4. Hold afhængigheder fra lektioner, der er indbyrdes inkompatible, i separate miljøer, som vejledningen til at køre koden anbefaler.

Hvis du foretrækker ikke at installere noget endnu, kan du læse lektionerne på GitHub og se de gemte resultater i notesbøgerne.

### Hvad niveauerne i denne vejledning betyder

Lektionerne er ikke mærket med niveauer. Denne vejledning bruger tre betegnelser som hjælp til planlægningen:

| Betegnelse | Betydning |
| -- | -- |
| Begynder | Består hovedsageligt af læsning og mindre kodeændringer. Kører hurtigt på en bærbar computer. |
| Mellemniveau | Du træner en model eller arbejder med et større datasæt. Forvent ventetid. |
| Avanceret | Ekstra biblioteker og store downloads; en GPU er en stor hjælp. |

### Om tidsestimaterne

Alle tider i denne vejledning er planlægningsestimater, ikke løfter. De er intervaller baseret på, hvor meget læsning og hvor mange notesbøger en lektion indeholder. De forudsætter:

- Læsning af lektionssiden og gennemførelse af quizzerne: 20 til 40 minutter.
- Gennemgang af én notesbog: 45 til 90 minutter.
- Laboratorieøvelser: læg 1 til 3 timer til.

De omfatter ikke konfiguration, downloads af datasæt og modeller eller lange træningskørsler. Tidsforbruget afhænger af din hardware.

### Quizzer

Hver lektion har en quiz før forelæsningen og en efter. De er ikke afgørende for din bedømmelse. Den første quiz forbereder dig på emnet, og den anden hjælper dig med at huske det. Alle quizzer findes i [onlinequizappen](https://ff-quizzes.netlify.app/), og hver lektion linker til sin egen quiz. Du kan også køre quizappen lokalt fra `etc/quiz-app` mappen, som [kursets README](./README.md#quizzes) forklarer.

### Hvad kan koste penge

- Kernedelen af kurset på din egen computer kræver ingen betalt tjeneste.
- Ruter med hostede modeller er valgfrie og kan medføre udgifter på dit Azure-abonnement. MAI-billedlaboratoriet koster penge pr. billede.
- GPU-maskiner i skyen (for eksempel virtuelle Azure-maskiner) kan også koste penge. Tjek priserne, og sluk maskinen, når du er færdig.

## Læringsforløb

Forløbet følger kursets afsnit. I hver tabel viser "Gør dette" aktiviteterne fra lektionsmappen. Punkter markeret **Valgfrit** eller **Ekstra** kan springes over.

For hver lektion fungerer fremgangsmåden i [selvstudietrinnene](./lessons/0-course-setup/setup.md) godt:

1. Tag quizzen før forelæsningen.
2. Læs lektionssiden.
3. Kør en notebook, og prøv udfordringen i den.
4. Tag quizzen efter forelæsningen.
5. Lav laboratorieøvelsen eller opgaven, hvis der er en.

### Trin 1: Grundlæggende begreber (Lektion 1 og 2)

**Mål:** Forstå, hvad AI er, hvordan det har udviklet sig, og hvordan symbolsk AI repræsenterer viden.

**Forudsætninger:** Der kræves ingen opsætning for at læse lektion 1. Lektion 2 indeholder notebooks, så gennemfør [opsætningen](#set-up-your-computer) først.

| Rækkefølge | Lektion | Gør dette | Frameworks | Anslået tid |
| -- | -- | -- | -- | -- |
| 1 | [Introduktion til og historien om AI](./lessons/1-Intro/README.md) | Quizzer, læsning, udfordring. Opgave (valgfri): [Game Jam](./lessons/1-Intro/assignment.md), et kort essay. | Ingen | 20 til 40 min. plus ca. 1 time til essayet |
| 2 | [Vidensrepræsentation og ekspertsystemer](./lessons/2-Symbolic/README.md) | Quizzer, læsning. Notebooks: [Dyr](./lessons/2-Symbolic/Animals.ipynb) (ekspertsystem), [Familieontologi](./lessons/2-Symbolic/FamilyOntology.ipynb), [Begrebsgraf](./lessons/2-Symbolic/MSConceptGraph.ipynb). Opgave (valgfri): [Byg en ontologi](./lessons/2-Symbolic/assignment.md). | Ingen | 2 til 4 timer for alle tre notebooks |

**Kontrolpunkt.** Du er klar til at gå videre, når du kan:

- Forklare forskellen mellem svag AI og stærk AI samt beskrive Turingtesten.
- Skelne mellem den top-down-baserede og den bottom-up-baserede tilgang til AI.
- Forklare forskellen mellem fremadrettet og bagudrettet inferens i et ekspertsystem.
- Beskrive, hvad en ontologi er, og give et lille eksempel.

### Trin 2: Neurale netværk (Lektion 3 til 5)

**Mål:** Byg et neuralt netværk i hånden, og se derefter, hvordan frameworks gør det nemmere. Lær at opdage overtilpasning.

**Forudsætninger:** Python og Jupyter skal fungere på din computer. Vælg TensorFlow eller PyTorch nu.

| Rækkefølge | Lektion | Gør dette | Frameworks | Anslået tid |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quizzer, læsning, [Perceptron-notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorieøvelse: [klassifikation af flere klasser](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Én notebook | 1 til 2 timer, laboratorieøvelse +1 til 3 timer |
| 4 | [Flerlagsperceptron og oprettelse af vores eget framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quizzer, læsning, [OwnFramework-notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorieøvelse: [MNIST med dit eget framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Én notebook | 1 til 2 timer, laboratorieøvelse +1 til 3 timer |
| 5 | [Introduktion til frameworks og overtilpasning](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quizzer, læsning. Én af disse: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow med Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), eller [Keras (på højt niveau)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorieøvelse: [klassifikation med PyTorch eller TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 til 3 timer, laboratorieøvelse +1 til 3 timer |

Den [oversigt over afsnittet](./lessons/3-NeuralNetworks/README.md) introducerer en model af en nervecelle. Hvis du vil hurtigt videre, står der i lektion 5, at du kan springe de lavniveau-baserede notebooks over og gå direkte til notebooken på højt niveau.

**Kontrolpunkt.** Du er klar til at gå videre, når du kan:

- Beskrive en kunstig nervecelle som input, vægte og en aktiveringsfunktion.
- Forklare med dine egne ord, hvad gradient descent og backpropagation gør.
- Træne en model på MNIST-cifre og angive dens nøjagtighed.
- Fortælle, hvordan du kan opdage overtilpasning, og nævne én måde at reducere den på.

### Trin 3: Computer vision (Lektion 6 til 12 samt ekstraindhold)

**Mål:** Arbejde med billeder: behandle dem, klassificere dem, generere dem, finde objekter i dem og mærke pixels.

**Forudsætninger:** Du skal være fortrolig med kontrolpunktet for trin 2. Flere notebooks her downloader datasæt eller forudtrænede modeller.

| Rækkefølge | Lektion | Gør dette | Frameworks | Anslået tid |
| -- | -- | -- | -- | -- |
| 6 | [Introduktion til computer vision. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV-notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorieøvelse: [opdag bevægelse med optisk flow](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 til 2 timer, laboratorieøvelse +1 til 3 timer |
| 7 | [Konvolutionelle neurale netværk](./lessons/4-ComputerVision/07-ConvNets/README.md) | Én notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Læsning: [CNN-arkitekturer](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorieøvelse: [kæledyrsansigter](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 til 2 timer, laboratorieøvelse +1 til 3 timer |
| 8 | [Forudtrænede netværk og transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Én notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Læsning: [Træningstricks](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Ekstra: [Modstridende kat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorieøvelse: [Oxford-kæledyr](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 til 3 timer, laboratorieøvelse +1 til 3 timer |
| 9 | [Autoencodere og VAE'er](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Én notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Opgaven er øvelsen til sidst i TensorFlow-notebooken. | PyTorch, TensorFlow | 1 til 2 timer |
| 10 | [Generative adversarial networks og stiloverførsel](./lessons/4-ComputerVision/10-GANs/README.md) | Én notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Valgfrit: [Stiloverførsel](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 til 3 timer |
| 11 | [Objektdetektion](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Begge notebooks lærer dig forskellige ting: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) og [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorieøvelse: [hoveddetektion](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 til 2 timer pr. notebook, laboratorieøvelse +1 til 3 timer |
| 12 | [Semantisk segmentering. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Én notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorieøvelse: [kropssegmentering](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), som kræver manuel download af et datasæt fra Kaggle. | PyTorch, TensorFlow | 1 til 2 timer, laboratorieøvelse +1 til 3 timer |
| Valgfrit | [Generér og redigér billeder med en MAI-billedmodel](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI-notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Hostet, kræver en Azure-konto, koster penge pr. billede og er ikke livevalideret. Se lektionen for den aktuelle model. | Hostet model | 1 til 2 timer plus Azure-opsætning |
| Ekstra | [Multimodale netværk, CLIP og VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP-notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Se lektionen | 1 til 2 timer |

Bemærkninger til dette trin:

- Lektion 15 tilbyder også [træning af Word2Vec og FastText med Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Den træner dine egne vektorer og sammenligner dem i en nyhedsklassifikator. Brug dens [separate krav](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) med Python 3.11 eller 3.12.
- I [README-filen til lektion 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) står der, at VAE-afsnittet i TensorFlow-notebooken bruger ældre API'er, som Keras 3 ikke understøtter, og der henvises i stedet til et Keras-eksempel.
- I [README-filen til lektion 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) markeres YOLO-artiklerne som historiske. Læs dem for at forstå idéerne.
- MAI-laboratorieøvelsen opretter og redigerer billeder. Den klassificerer eller detekterer ikke, så den erstatter ikke lektion 7 til 12.

**Kontrolpunkt.** Du er klar til at gå videre, når du kan:

- Indlæse et billede med OpenCV og anvende et enkelt filter eller en simpel operation.
- Forklare, hvad filtrene i et konvolutionelt netværk gør, og hvad en pyramidearkitektur er.
- Beskrive transfer learning og bruge et forudtrænet netværk som en feature extractor.
- Forklare, hvordan en generator og en diskriminator trænes mod hinanden.
- Definere IoU og non-maximum suppression samt fortælle, hvad segmentering føjer til detektion.

### Trin 4: Naturlig sprogbehandling (Lektion 13 til 20)

**Mål:** Omsæt tekst til tal, lær om ordindlejringer, og gå derefter fra rekurrente netværk til transformere og sprogmodeller.

**Forudsætninger:** Læs [README-filen for NLP-afsnittet](./lessons/5-NLP/README.md) før du installerer noget. Den forklarer forbehold ved biblioteker og tips til GPU-hukommelse. Der står, at kravfilerne til lektionerne er forældede og ikke bør installeres uændret.

| Rækkefølge | Lektion | Gør dette | Frameworks | Anslået tid |
| -- | -- | -- | -- | -- |
| 13 | [Tekstrepræsentation. BoW og TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Én notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Opgave: [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 til 2 timer |
| 14 | [Indlejringer. Word2Vec og GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Én notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Opgave: [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 til 2 timer |
| 15 | [Sprogmodellering](./lessons/5-NLP/15-LanguageModeling/README.md) | Én CBoW-notebook: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorieøvelse: [træn en skip-gram-model](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 til 2 timer, laboratorieøvelse +1 til 3 timer |
| 16 | [Rekurrente neurale netværk](./lessons/5-NLP/16-RNN/README.md) | Én notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Opgave: [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 til 2 timer |
| 17 | [Generative rekurrente netværk](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Én notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorieøvelse: [tekstgenerering på ordniveau](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 til 2 timer, laboratorieøvelse +1 til 3 timer |
| 18 | [Transformere og BERT](./lessons/5-NLP/18-Transformers/README.md) | Én notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Opgave: [se lektionen](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 til 2 timer |
| 19 | [Genkendelse af navngivne entiteter](./lessons/5-NLP/19-NER/README.md) | [NER-notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorieøvelse: [medicinske entiteter](./lessons/5-NLP/19-NER/lab/README.md), som kræver et datasæt, du downloader efter registrering. | Kun TensorFlow | 1 til 2 timer, laboratorieøvelse +1 til 3 timer |
| 20 | [Forudtrænede store sprogmodeller](./lessons/5-NLP/20-LangModels/README.md) | [GPT-notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Den kører en model lokalt. Den hostede løsning, der beskrives i lektionen, er valgfri. | Kun PyTorch | 1 til 2 timer |

Bemærkninger til dette trin:

- Lektion 20 nævner flere modeller som historiske. De viser, hvordan feltet har udviklet sig. Se lektionen og den tidsplan for udfasning, der linkes til, for at finde en aktuel hostet model.
- README-filen til NLP-afsnittet anbefaler en GPU til store modeller og giver tips til problemer med GPU-hukommelse.

**Kontrolpunkt.** Du er klar til at gå videre, når du kan:

- Omdanne en sætning til en bag-of-words- eller TF-IDF-vektor og forklare, hvorfor TF-IDF sænker vægten af almindelige ord.
- Forklare, hvad en ordindlejring er, og bruge forudtrænede indlejringer.
- Beskrive, hvordan en rekurrent celle og en LSTM husker tidligere ord.
- Forklare self-attention på et overordnet niveau og sige, hvordan BERT adskiller sig fra et rekurrent netværk.
- Sige, hvad perplexity måler, og hvad forskellen er på en lokal og en hostet model.

### Trin 5: Andre teknikker (Lektion 21 til 23)

**Mål:** Se på tilgange uden for den gængse brug af neurale netværk: evolution, belønningsbaseret læring og grupper af agenter.

**Forudsætninger:** Lektion 21 og 23 kræver kun lidt fra tidligere trin. Lektion 22 bygger videre på lektionerne om neurale netværk.

| Rækkefølge | Lektion | Gør dette | Frameworks | Anslået tid |
| -- | -- | -- | -- | -- |
| 21 | [Genetiske algoritmer](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Genetisk notesbog](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Opgave: [Diofantisk ligning](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Én notesbog | 1 til 2 timer |
| 22 | [Deep Reinforcement Learning](./lessons/6-Other/22-DeepRL/README.md) | Én CartPole-notesbog: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) eller [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Øvelse: [træn en Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 til 3 timer, øvelse yderligere 1 til 3 timer |
| 23 | [Multiagentsystemer](./lessons/6-Other/23-MultiagentSystems/README.md) | Læsning og NetLogo-modeller. Opgave: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Ingen | 1 til 2 timer |

Lektion 22 bruger Gymnasium. Når du har prøvet en notesbog med policy-gradient eller actor-critic, kan du sammenligne den med [Deep Q-Networks i PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), som lærer værdien af hver handling. Afsæt ekstra tid til de 400 træningsepisoder. Det kræver ekstra biblioteker og en skærm at tegne miljøet på skærmen. Resultater fra én kørsel med et seed fastslår ikke, at metoden er pålidelig på tværs af kørsler.

**Kontrolpunkt.** Du er klar til at gå videre, når du kan:

- Beskrive trinnene i en genetisk algoritme: population, selektion, crossover og mutation.
- Forklare med dine egne ord, hvad en policy og en belønning er inden for reinforcement learning.
- Køre et Gymnasium-miljø og beskrive, hvad agenten observerer og gør.
- Beskrive, hvad en NetLogo-model simulerer, og hvilke begrænsninger den har.

### Trin 6: Etik (Lektion 24)

**Mål:** Lære principperne for ansvarlig AI, og hvorfor de er vigtige for det, du bygger.

**Forudsætninger:** Lektionsteksten siger, at du næsten er færdig med kurset på dette tidspunkt, så den fungerer bedst som den sidste lektion. Du kan læse den tidligere, hvis du vil.

| Rækkefølge | Lektion | Gør dette | Frameworks | Anslået tid |
| -- | -- | -- | -- | -- |
| 24 | [AI-etik og ansvarlig AI](./lessons/7-Ethics/README.md) | Quizzer, læsning og det tilknyttede Microsoft Learn-forløb til selvstudium. | Ingen | 20 til 40 min. |

**Kontrolpunkt.** Du er klar til at afslutte kurset, når du kan:

- Nævne de seks principper for ansvarlig AI fra lektionen og give et eksempel på hvert af dem.
- Forklare, hvorfor balancering af data alene ikke garanterer retfærdighed.
- Nævne to værktøjer fra Responsible AI Toolbox.

## Studietips

1. **Genstart, og kør alt.** Før du stoler på en notesbog, skal du genstarte kernen og køre alle celler fra starten. Siden om, hvordan du kører notesbøger, anbefaler dette, fordi gamle resultater ikke viser, om den aktuelle kode virker.
2. **Ændr én ting ad gangen.** Mange notesbøger indeholder udfordringer, hvor du skal tilpasse koden. Ændr én indstilling, kør koden, og skriv ned, hvad der ændrede sig.
3. **Før en læringslog.** Skriv tre linjer efter hver lektion: hvad du har lært, hvad der forvirrede dig, og hvad du vil prøve næste gang.
4. **Tag quizzerne.** Den første quiz fortæller dig, hvad du skal holde øje med. Den anden viser, hvad du har lært.
5. **Vælg ét framework.** Lektionerne siger, at du kan følge ét framework. Det er svært at sammenligne, hvis du skifter undervejs.
6. **Brug en mindre variant, hvis træningen går langsomt.** Fejlfindingsvejledningen foreslår, at du bruger eksempeldata, og README-filen til NLP foreslår en mindre minibatchstørrelse, hvis du løber tør for hukommelse. Læs de gemte resultater i notesbogen, hvis du ikke kan vente.
7. **Læs, før du kører.** Gennemgå koden, før du kører den, og indlæs ikke notesbøger eller modelfiler fra kilder, du ikke har tillid til.
8. **Hold miljøer adskilt.** Hvis en lektion kræver en anden biblioteksversion, skal du oprette et nyt miljø. Opgrader ikke alt i dit kursusmiljø.

## Bliv ved med at lære

### Microsoft Learn

README-filen til kurset linker til disse moduler og samlinger:

- [Microsoft Learn-samling til dette kursus](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introduktion til computersyn med TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introduktion til behandling af naturligt sprog med TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Anvend principper og praksisser for ansvarlig AI](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Kom i gang med AI-applikationer og agenter på Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Udvikl generative AI-apps i Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Andre læseplaner

README-filen til kurset indeholder relaterede kurser fra det samme team. De er gode næste skridt:

| Hvis du vil lære om... | Prøv |
| -- | -- |
| Klassisk maskinlæring | [ML for Beginners](https://aka.ms/ml-beginners) |
| Arbejde med data | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Generative AI-applikationer | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agenter | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Se afsnittet "Other Curricula" i [README-filen til kurset](./README.md) for at se den fulde liste.

### Fællesskab

- Bliv en del af [Microsoft Foundry Discord-serveren](https://discord.gg/nTYy5BXMWG) for at møde andre, der lærer det samme.
- Stil spørgsmål om produkter i [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum).
- Deltag i [kursusdiskussionerne](https://github.com/microsoft/AI-For-Beginners/discussions) eller [opret et issue](https://github.com/microsoft/AI-For-Beginners/issues) hvis du finder en fejl.

## Almindelige problemer

Disse punkter findes i [fejlfindingsvejledningen](./troubleshoot.md). Start der for at følge trinnene.

| Hvis du ser... | Læs |
| -- | -- |
| `ModuleNotFoundError` eller importfejl, eller hvis Python-versionen er forkert | Problemer med Python-miljøet (punkt 2) |
| `jupyter: command not found` | Jupyter er ikke installeret (punkt 3) |
| Versionskonflikter eller advarsler om inkompatible pakker | Versionskonflikter mellem afhængigheder (punkt 4) |
| En manglende konfiguration eller `KeyError` til en indstilling | Miljøvariabler er ikke angivet (punkt 5) |
| En notesbog, der ikke vil åbne | Notesbogen vil ikke åbne eller køre (punkt 6) |
| Kernen går ned eller genstarter, eller du løber tør for hukommelse | Kernen går ned eller fryser (punkt 7) |
| Langsomme notesbøger | Notesbøger kører langsomt (punkt 8) |
| Kloning mislykkes | Repository kan ikke klones korrekt (punkt 1) |

Sidder du stadig fast? Søg først blandt [eksisterende issues](https://github.com/microsoft/AI-For-Beginners/issues) og opret derefter et nyt issue med lektionens navn og hele fejlmeddelelsen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->