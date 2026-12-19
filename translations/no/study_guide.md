# Studieguide

Denne guiden hjelper deg med å planlegge hvordan du går gjennom kurset AI for Beginners. Den viser hvor du bør begynne, hva du skal gjøre i hver leksjon, hvor mye tid du bør sette av, og hvordan du vet at du er klar for neste trinn. Den erstatter ikke leksjonene. Siden for hver leksjon og hver notatbok er den autoritative kilden.

Lenkekontroll: Lenkene i denne guiden ble kontrollert 11. desember 2026.

Relaterte sider: [kursens README](./README.md), [feilsøkingsveiledningen](./troubleshoot.md)og [oppsettveiledningen](./lessons/0-course-setup/setup.md).

## Innhold

- [Velg læringsløp](#choose-your-path)
- [Før du begynner](#before-you-begin)
- [Læringsløp](#learning-path)
- [Studietips](#study-tips)
- [Fortsett læringen](#keep-learning)
- [Vanlige problemer](#common-problems)

## Velg læringsløp

Velg raden som passer best for deg. Du kan bytte læringsløp når som helst.

| Hvis du er ... | Begynn her | Deretter |
| -- | -- | -- |
| Ny innen KI | [Leksjon 1](./lessons/1-Intro/README.md), og følg deretter [læringsløpet](#learning-path) i rekkefølge | Ta én leksjon om gangen. Ta quizene og gjør én notatbok per leksjon. |
| Har lite tid | Den [hurtige læringsløypen](#fast-track) nedenfor | Kom tilbake senere til leksjonene du hoppet over. |
| Har allerede god kjennskap til maskinlæring | [Kan du allerede ML?](#already-know-ml) nedenfor | Skum gjennom leksjonene du kjenner. Stopp og gjør notatbøkene som er nye for deg. |
| Har verken GPU eller skykonto | [Verken GPU eller skykonto](#no-gpu-no-cloud-account) nedenfor | Begynn lokalt. Du trenger ingen konto for å komme i gang. |
| Velg mellom TensorFlow og PyTorch | [TensorFlow eller PyTorch?](#tensorflow-or-pytorch) nedenfor | Velg én og hold deg til den. |
| Er nysgjerrig på språkmodeller som driftes eksternt | [Lokale eller eksternt driftede modeller](#local-or-hosted-ai-models) nedenfor | Fullfør kjerneleksjonene først. Modeller som driftes eksternt, er valgfrie. |

### Ny innen KI

1. Les delen [Før du begynner](#before-you-begin) i denne guiden.
2. Valgfri oppvarming: de [nybegynnervennlige eksemplene](./examples/README.md) er korte, selvstendige programmer. Se på den siden hvilken Python-versjon den krever. Kursnotatbøkene trenger Python 3.11 eller 3.12.
3. Følg [læringsløpet](#learning-path) fra leksjon 1. Kurset er planlagt som 12 uker med omtrent to leksjoner i uken, men du kan ta det saktere.

### Hurtigløype

Denne rekkefølgen holder en rød tråd gjennom kurset: grunnleggende nevrale nettverk, datasyn, tekst, språkmodeller og etikk. Den hopper over leksjonen om symbolsk KI, leksjonen om å lage sitt eget rammeverk og de senere leksjonene om datasyn.

| Rekkefølge | Leksjon | Hvorfor den er med i hurtigløypen |
| -- | -- | -- |
| 1 | [Leksjon 1: Introduksjon til og historikk om KI](./lessons/1-Intro/README.md) | Gir begrepene du trenger til alt det andre. |
| 2 | [Leksjon 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Din første trenbare modell. |
| 3 | [Leksjon 5: Introduksjon til rammeverk og overtilpasning](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Introduserer det valgte rammeverket ditt og overtilpasning. |
| 4 | [Leksjon 7: Konvolusjonelle nevrale nettverk](./lessons/4-ComputerVision/07-ConvNets/README.md) | Kjerneideen bak moderne bildemodeller. |
| 5 | [Leksjon 8: Forhåndstrente nettverk og overføringslæring](./lessons/4-ComputerVision/08-TransferLearning/README.md) | De fleste prosjekter begynner med å gjenbruke eksisterende modeller. |
| 6 | [Leksjon 13: Tekstrepresentasjon](./lessons/5-NLP/13-TextRep/README.md) | Hvordan tekst blir til tall. |
| 7 | [Leksjon 14: Embeddings](./lessons/5-NLP/14-Embeddings/README.md) | Ord som vektorer. |
| 8 | [Leksjon 16: Rekurrente nevrale nettverk](./lessons/5-NLP/16-RNN/README.md) | Modeller for sekvenser. |
| 9 | [Leksjon 18: Transformere](./lessons/5-NLP/18-Transformers/README.md) | Arkitekturen bak dagens språkmodeller. |
| 10 | [Leksjon 20: Forhåndstrente store språkmodeller](./lessons/5-NLP/20-LangModels/README.md) | Bruke en forhåndstrent språkmodell. |
| 11 | [Leksjon 24: KI-etikk og ansvarlig KI](./lessons/7-Ethics/README.md) | Ikke hopp over denne. |

Anslått tid for hele læringsløypen: omtrent 12 til 21 timer, uten laboratorieøvelser. Anslagene forklares i [Før du begynner](#before-you-begin).

### Kan du allerede ML?

Du kan begynne midt i kurset. Leksjonene bygger på ideene i del III (nevrale nettverk), så skum først gjennom leksjon 3 til 5. Leksjon 5 viser notatbøkene for rammeverkene, slik at du raskt kan sette deg inn i kursets TensorFlow- eller PyTorch-stil.

| Målet ditt | Begynn med | Merknader |
| -- | -- | -- |
| Datasyn | [Leksjon 7: Konvolusjonelle nevrale nettverk](./lessons/4-ComputerVision/07-ConvNets/README.md) | Leksjon 6 handler om bildebehandling med OpenCV. Ta den hvis du ikke har brukt OpenCV før. |
| Behandling av naturlig språk | [Leksjon 13: Tekstrepresentasjon](./lessons/5-NLP/13-TextRep/README.md) | Les først [NLP-seksjonens README](./lessons/5-NLP/README.md) . Der står det om forbehold knyttet til bibliotekene. |
| Språkmodeller | [Leksjon 18: Transformere](./lessons/5-NLP/18-Transformers/README.md), deretter [leksjon 20](./lessons/5-NLP/20-LangModels/README.md) | Leksjon 14 og leksjon 16 gir nyttig bakgrunn. |
| Forsterkende læring, genetiske algoritmer eller agenter | [Del VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Disse leksjonene er i stor grad uavhengige av de andre. |

### Verken GPU eller skykonto

Du kan ta hele kurset på din egen datamaskin. Siden [Slik kjører du koden](./lessons/0-course-setup/how-to-run.md) sier at du kan følge kurset uten Azure-konto, abonnement eller modell-API-nøkkel.

- Begynn med de tidlige leksjonene. De bruker små eksempler.
- I de senere leksjonene om datasyn og NLP trenes større modeller. I leksjonsteksten står det at enkelte oppgaver «ikke enkelt kan løses på CPU (i leksjon 8), og README-filen for NLP-seksjonen anbefaler en GPU for store modeller. Når treningen går sakte, kan du bruke et mindre alternativ (se [studietips](#study-tips)) eller lese notatbokens lagrede resultat i stedet for å kjøre den på nytt.
- På opprinnelig Windows støtter ikke TensorFlow 2.11 og nyere CUDA-GPU-er. Veiledningen for hvordan du kjører koden, foreslår WSL2, Linux eller kjøring på CPU.
- Binder blokkerer noe nettilgang, så notatbøker som laster ned datasett eller modeller, kan mislykkes der.
- Det finnes gratis GPU-alternativer, som Google Colab, men du trenger dem ikke for å komme i gang.

### TensorFlow eller PyTorch?

De fleste leksjonene har begge versjonene av en notatbok. I leksjon 5 står det at du kan velge rammeverket du foretrekker og bare gå gjennom notatbøkene som passer til det. Les likevel minst én versjon i sin helhet, fordi notatbøkene også inneholder teori.

| Leksjon | Tilgjengelig innhold |
| -- | -- |
| 2, 3, 4, 6, 21 | Ingen inndeling mellom PyTorch og TensorFlow. Disse notatbøkene importerer ikke noen av rammeverkene. |
| 5 | PyTorch, TensorFlow med Keras (lavnivå)og Keras på (høynivå). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | En PyTorch-notatbok og en TensorFlow-notatbok. |
| 8 | Overføringslæring med PyTorch og TensorFlow. Notatboken «Adversarial Cat» finnes bare for TensorFlow. |
| 11 | To notatbøker som lærer bort ulike ting. TensorFlow-notatboken dekker en naiv flismetode og regresjon av avgrensende bokser i Keras. PyTorch-notatboken bygger IoU, ikke-maksimal undertrykking og gjennomsnittlig presisjon, og kjører en forhåndstrent detektor. Les begge. |
| 19 | Bare TensorFlow. |
| 20 | Bare PyTorch. |
| 23, 24 | Ingen rammeverk. Leksjon 23 bruker NetLogo. Leksjon 24 består av lesestoff. |

Sjekk leksjonssiden før du installerer noe. NLP-leksjonene har for eksempel én requirements-fil for PyTorch-notatbøkene og en annen for TensorFlow-notatbøkene. Notatboken for navngjenkjenning av entiteter i TensorFlow krever dessuten et datasett som du først må laste ned fra Kaggle.

### Lokale eller eksternt driftede KI-modeller

Dette samsvarer med delen «Velg læringsløp» i [kursens README](./README.md).

| | Lokalt læringsløp (begynn her) | Eksternt driftet læringsløp (valgfritt) |
| -- | -- | -- |
| Hvor modellen kjører | På datamaskinen din | I ditt eget Microsoft Foundry-prosjekt |
| Hva du trenger | Ingen Azure-konto, abonnement eller API-nøkkel | Et Azure-abonnement og innlogging med Microsoft Entra ID |
| Kostnad | Din egen maskinvare | Bruk kan koste penger |
| Hvem som administrerer modellen | Du | Tjenesten. Den avvikler modeller etter en offentliggjort tidsplan. |

Kjerneleksjonene krever ikke det eksternt driftede læringsløpet. Eksempelnotatboken i leksjon 20 kjører en modell lokalt. Leksjonene om eksternt driftede modeller er valgfrie: [laboratorieøvelsen med MAI-bildemodellen](./lessons/4-ComputerVision/X1-MAIVision/README.md) krever en Azure-konto, koster penger per bilde og er ikke testet mot en aktiv tjeneste. Hvis du prøver en eksternt driftet modell, må du først sjekke [avviklingsplanen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) og se i leksjonen hvilken modell som er gjeldende.

## Før du begynner

### Dette bør du kunne

- **Grunnleggende Python.** Du bør kunne lese korte skript med variabler, løkker, funksjoner og lister. Du trenger ikke å være ekspert.
- **Matematikk på skole­nivå.** Gjennomsnitt, enkel sannsynlighetsregning og forståelse av grafer er nok til å begynne. Leksjonene forklarer resten underveis, blant annet gradientnedstigning.
- **Nysgjerrighet.** Du kommer til å endre kode og se hva som skjer.

Kurset lærer ikke bort avansert matematikk. README-filen viser til en lærebok for dette.

### Sett opp datamaskinen din

1. Les [Komme i gang med dette læreplanverket](./lessons/0-course-setup/setup.md).
2. Følg [Slik kjører du koden](./lessons/0-course-setup/how-to-run.md). Det lokale læringsløpet bruker miniconda og et miljø som heter `ai4beg`.
3. Bruk Python 3.11 eller 3.12. [Feilsøkingsveiledningen](./troubleshoot.md) sier at de fastlåste versjonene av Keras, TensorFlow og Gensim ikke kan installeres med eldre eller nyere Python-utgaver.
4. Hold avhengigheter fra leksjoner som ikke er kompatible, i separate miljøer, slik veiledningen for hvordan du kjører koden, anbefaler.

Hvis du foretrekker å ikke installere noe ennå, kan du lese leksjonene på GitHub og se på de lagrede resultatene i notatbøkene.

### Hva nivåene i denne guiden betyr

Leksjonene angir ikke selv nivå. Denne guiden bruker tre merkelapper som hjelp til planlegging:

| Merkelapp | Betydning |
| -- | -- |
| Nybegynner | Stort sett lesing og små kodeendringer. Kjøres raskt på en bærbar datamaskin. |
| Middels | Du trener en modell eller arbeider med et større datasett. Beregn ventetid. |
| Avansert | Ekstra biblioteker, store nedlastinger eller en GPU er til stor hjelp. |

### Om tidsanslagene

Alle tidsangivelsene i denne guiden er anslag for planlegging, ikke garantier. De er intervaller basert på hvor mye lesestoff og hvor mange notatbøker en leksjon har. De forutsetter:

- 20 til 40 minutter til å lese en leksjonsside og ta quizene.
- 45 til 90 minutter til å arbeide seg gjennom én notatbok.
- Legg til 1 til 3 timer for laboratorieøvelser.

De omfatter ikke oppsett, nedlasting av datasett og modeller eller lange treningskjøringer. Tidsbruken avhenger av maskinvaren din.

### Quizer

Hver leksjon har en quiz før forelesningen og en etter forelesningen. De teller lite. Den første quizen forbereder deg på emnet, og den andre hjelper deg med å huske det. Alle quizene finnes i [quizappen på nett](https://ff-quizzes.netlify.app/), og hver leksjon har en lenke til sin egen quiz. Du kan også kjøre quizappen lokalt fra `etc/quiz-app` mappen, slik [kursens README](./README.md#quizzes) forklarer.

### Dette kan koste penger

- Kjernekurset krever ingen betalt tjeneste når du kjører det på din egen datamaskin.
- Læringsløp med eksternt driftede modeller er valgfrie og kan belaste Azure-abonnementet ditt. MAI-bildelaboratoriet koster penger per bilde.
- Skymaskiner med GPU (for eksempel virtuelle Azure-maskiner) kan også koste penger. Sjekk prisene, og slå av maskinen når du er ferdig.

## Læringsløp

Læringsløpet følger kursdelene. I hver tabell viser «Gjør dette» aktivitetene fra leksjonsmappen. Elementer merket **Valgfritt** eller **Ekstra** kan hoppes over.

For hver leksjon fungerer fremgangsmåten i [trinnene for selvstudium](./lessons/0-course-setup/setup.md) godt:

1. Ta quizen før forelesningen.
2. Les leksjonssiden.
3. Kjør en notatbok, og prøv utfordringen i den.
4. Ta quizen etter forelesningen.
5. Gjør laboratorieoppgaven eller innleveringen, hvis det finnes en.

### Trinn 1: Grunnlag (Leksjon 1 og 2)

**Mål:** Forstå hva AI er, hvordan det har utviklet seg, og hvordan symbolsk AI representerer kunnskap.

**Forutsetninger:** Du trenger ikke å sette opp noe for å lese leksjon 1. Leksjon 2 inneholder notatbøker, så fullfør [oppsettet](#set-up-your-computer) først.

| Rekkefølge | Leksjon | Gjør dette | Rammeverk | Estimert tid |
| -- | -- | -- | -- | -- |
| 1 | [Introduksjon til og historien om AI](./lessons/1-Intro/README.md) | Quizer, lesing, utfordring. Innlevering (valgfri): [Game Jam](./lessons/1-Intro/assignment.md), et kort essay. | Ingen | 20 til 40 min, pluss omtrent 1 t til essayet |
| 2 | [Kunnskapsrepresentasjon og ekspertsystemer](./lessons/2-Symbolic/README.md) | Quizer, lesing. Notatbøker: [Dyr](./lessons/2-Symbolic/Animals.ipynb) (ekspertsystem), [Familieontologi](./lessons/2-Symbolic/FamilyOntology.ipynb), [Begrepsgraf](./lessons/2-Symbolic/MSConceptGraph.ipynb). Innlevering (valgfri): [Bygg en ontologi](./lessons/2-Symbolic/assignment.md). | Ingen | 2 til 4 t for alle tre notatbøkene |

**Kontrollpunkt.** Du er klar til å gå videre når du kan:

- Forklare forskjellen mellom svak AI og sterk AI, og beskrive Turing-testen.
- Skille den ovenfra-og-ned-tilnærmingen fra nedenfra-og-opp-tilnærmingen til AI.
- Forklare forskjellen mellom fremover- og bakoverinferens i et ekspertsystem.
- Beskrive hva en ontologi er og gi et lite eksempel.

### Trinn 2: Nevrale nettverk (Leksjon 3 til 5)

**Mål:** Bygg et nevralt nettverk for hånd, og se deretter hvordan rammeverk gjør det enklere. Lær å oppdage overtilpasning.

**Forutsetninger:** Python og Jupyter må fungere på datamaskinen din. Velg TensorFlow eller PyTorch nå.

| Rekkefølge | Leksjon | Gjør dette | Rammeverk | Estimert tid |
| -- | -- | -- | -- | -- |
| 3 | [Perseptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quizer, lesing, [Perseptron-notatbok](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorieoppgave: [flerklasseklassifisering](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Én notatbok | 1 til 2 t, laboratorieoppgave +1 til 3 t |
| 4 | [Flerlagsperseptron og bygging av vårt eget rammeverk](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quizer, lesing, [OwnFramework-notatbok](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorieoppgave: [MNIST med ditt eget rammeverk](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Én notatbok | 1 til 2 t, laboratorieoppgave +1 til 3 t |
| 5 | [Introduksjon til rammeverk og overtilpasning](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quizer, lesing. Ett av følgende: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow med Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), eller [Keras (på høyt nivå)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorieoppgave: [klassifisering med PyTorch eller TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 til 3 t, laboratorieoppgave +1 til 3 t |

Den [oversikten over delen](./lessons/3-NeuralNetworks/README.md) introduserer modellen av et nevron. Hvis du vil gå raskt fram, sier leksjon 5 at du kan hoppe over notatbøkene på lavt nivå og gå rett til den på høyt nivå.

**Kontrollpunkt.** Du er klar til å gå videre når du kan:

- Beskrive et kunstig nevron som innganger, vekter og en aktiveringsfunksjon.
- Forklare med egne ord hva gradient descent og backpropagation gjør.
- Trene en modell på MNIST-sifre og oppgi nøyaktigheten.
- Si hvordan du kan oppdage overtilpasning og nevne én måte å redusere den på.

### Trinn 3: Datasyn (Leksjon 6 til 12, pluss ekstramateriale)

**Mål:** Arbeide med bilder: behandle dem, klassifisere dem, generere dem, finne objekter i dem og merke piksler.

**Forutsetninger:** Vær trygg på at du behersker kontrollpunktet for trinn 2. Flere notatbøker her laster ned datasett eller forhåndstrente modeller.

| Rekkefølge | Leksjon | Gjør dette | Rammeverk | Estimert tid |
| -- | -- | -- | -- | -- |
| 6 | [Introduksjon til datasyn. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV-notatbok](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorieoppgave: [oppdag bevegelse med optisk flyt](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 til 2 t, laboratorieoppgave +1 til 3 t |
| 7 | [Konvolusjonelle nevrale nettverk](./lessons/4-ComputerVision/07-ConvNets/README.md) | Én notatbok: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Lesestoff: [CNN-arkitekturer](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorieoppgave: [kjæledyransikter](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 til 2 t, laboratorieoppgave +1 til 3 t |
| 8 | [Forhåndstrente nettverk og overføringslæring](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Én notatbok: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Lesestoff: [Treningstriks](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Ekstra: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorieoppgave: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 til 3 t, laboratorieoppgave +1 til 3 t |
| 9 | [Autokodere og VAE-er](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Én notatbok: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Innleveringen er oppgaven på slutten av TensorFlow-notatboken. | PyTorch, TensorFlow | 1 til 2 t |
| 10 | [Generative adversarial-nettverk og stiloverføring](./lessons/4-ComputerVision/10-GANs/README.md) | Én notatbok: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Valgfritt: [Stiloverføring](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 til 3 t |
| 11 | [Objektdeteksjon](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Begge notatbøkene lærer bort forskjellige ting: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) og [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorieoppgave: [hodedeteksjon](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 til 2 t per notatbok, laboratorieoppgave +1 til 3 t |
| 12 | [Semantisk segmentering. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Én notatbok: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) eller [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorieoppgave: [kroppssegmentering](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), som krever manuell nedlasting av et datasett fra Kaggle. | PyTorch, TensorFlow | 1 til 2 t, laboratorieoppgave +1 til 3 t |
| Valgfritt | [Generer og rediger bilder med en MAI-bildemodell](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI-notatbok](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Kjøres som en nettjeneste, krever en Azure-konto, koster penger per bilde og er ikke validert fortløpende. Se leksjonen for den gjeldende modellen. | Nettbasert modell | 1 til 2 t, pluss oppsett av Azure |
| Ekstra | [Multimodale nettverk, CLIP og VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP-notatbok](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Se leksjonen | 1 til 2 t |

Merknader for dette trinnet:

- Leksjon 15 tilbyr også [trening av Word2Vec og FastText med Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Den trener dine egne vektorer og sammenligner dem i en nyhetsklassifikator. Bruk de [separate avhengighetene](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) med Python 3.11 eller 3.12.
- README-filen for [leksjon 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) sier at VAE-delen i TensorFlow-notatboken bruker eldre API-er som Keras 3 ikke støtter, og viser i stedet til et Keras-eksempel.
- README-filen for [leksjon 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) merker YOLO-artiklene som historisk materiale. Les dem for å lære ideene.
- MAI-laboratorieoppgaven lager og redigerer bilder. Den klassifiserer eller oppdager ikke, så den erstatter ikke leksjon 7 til 12.

**Kontrollpunkt.** Du er klar til å gå videre når du kan:

- Laste inn et bilde med OpenCV og bruke et enkelt filter eller en enkel operasjon.
- Forklare hva filtrene i et konvolusjonelt nettverk gjør, og hva en pyramidearkitektur er.
- Beskrive overføringslæring og bruke et forhåndstrent nettverk som en funksjonsuttrekker.
- Forklare hvordan en generator og en diskriminator trenes mot hverandre.
- Definere IoU og ikke-maksimal undertrykking, og si hva segmentering tilfører objektdeteksjon.

### Trinn 4: Naturlig språkbehandling (Leksjon 13 til 20)

**Mål:** Gjør tekst om til tall, lær ordinnleiringer, og gå deretter fra tilbakevendende nettverk til transformere og språkmodeller.

**Forutsetninger:** Les [README-filen for NLP-delen](./lessons/5-NLP/README.md) før du installerer noe. Den forklarer forbehold knyttet til biblioteker og tips om GPU-minne. Den sier at kravfilene for leksjonene er utdaterte og ikke bør installeres uendret.

| Rekkefølge | Leksjon | Gjør dette | Rammeverk | Estimert tid |
| -- | -- | -- | -- | -- |
| 13 | [Tekstrepresentasjon. BoW og TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Én notatbok: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Innlevering: [notatbøker](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 til 2 t |
| 14 | [Innleiringer. Word2Vec og GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Én notatbok: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Innlevering: [notatbøker](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 til 2 t |
| 15 | [Språkmodellering](./lessons/5-NLP/15-LanguageModeling/README.md) | Én CBoW-notatbok: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorieoppgave: [tren en skip-gram-modell](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 til 2 t, laboratorieoppgave +1 til 3 t |
| 16 | [Tilbakevendende nevrale nettverk](./lessons/5-NLP/16-RNN/README.md) | Én notatbok: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Innlevering: [notatbøker](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 til 2 t |
| 17 | [Generative tilbakevendende nettverk](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Én notatbok: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorieoppgave: [tekstgenerering på ordnivå](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 til 2 t, laboratorieoppgave +1 til 3 t |
| 18 | [Transformere og BERT](./lessons/5-NLP/18-Transformers/README.md) | Én notatbok: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) eller [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Innlevering: [se leksjonen](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 til 2 t |
| 19 | [Gjenkjenning av navngitte entiteter](./lessons/5-NLP/19-NER/README.md) | [NER-notatbok](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorieoppgave: [medisinske entiteter](./lessons/5-NLP/19-NER/lab/README.md), som krever et datasett du laster ned etter registrering. | Bare TensorFlow | 1 til 2 t, laboratorieoppgave +1 til 3 t |
| 20 | [Forhåndstrente store språkmodeller](./lessons/5-NLP/20-LangModels/README.md) | [GPT-notatbok](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Den kjører en modell lokalt. Den nettbaserte løsningen i leksjonen er valgfri. | Bare PyTorch | 1 til 2 t |

Merknader for dette trinnet:

- Leksjon 20 omtaler flere modeller som historie. De viser hvordan fagfeltet har utviklet seg. Se leksjonen og tidsplanen for avvikling som den lenker til, for en aktuell nettbasert modell.
- README-filen for NLP-delen anbefaler en GPU for store modeller og gir tips om problemer med GPU-minne.

**Kontrollpunkt.** Klar til å gå videre når du kan:

- Gjøre en setning om til en bag-of-words- eller TF-IDF-vektor og forklare hvorfor TF-IDF gir vanlige ord lavere vekt.
- Forklare hva en ordinnbygging er og bruke forhåndstrente ordinnbygginger.
- Beskrive hvordan en rekurrent celle og en LSTM husker tidligere ord.
- Forklare selvoppmerksomhet på et overordnet nivå og si hvordan BERT skiller seg fra et rekurrent nettverk.
- Si hva perplexity måler, og forklare forskjellen mellom en lokal modell og en modell som driftes eksternt.

### Trinn 5: Andre teknikker (Leksjon 21 til 23)

**Mål:** Se på tilnærminger utenfor hovedstrømmen innen nevrale nettverk: evolusjon, belønningslæring og grupper av agenter.

**Forkunnskaper:** Leksjon 21 og 23 krever lite fra tidligere trinn. Leksjon 22 bygger på leksjonene om nevrale nettverk.

| Rekkefølge | Leksjon | Gjør dette | Rammeverk | Anslått tid |
| -- | -- | -- | -- | -- |
| 21 | [Genetiske algoritmer](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notatbok om genetiske algoritmer](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Oppgave: [Diophantiske ligninger](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Én notatbok | 1 til 2 t |
| 22 | [Dyp forsterkningslæring](./lessons/6-Other/22-DeepRL/README.md) | Én CartPole-notatbok: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) eller [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratorium: [tren en Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 til 3 t, laboratorium +1 til 3 t |
| 23 | [Fleragentsystemer](./lessons/6-Other/23-MultiagentSystems/README.md) | Lesestoff og NetLogo-modeller. Oppgave: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Ingen | 1 til 2 t |

Leksjon 22 bruker Gymnasium. Etter å ha prøvd en policy-gradient- eller actor-critic-notatbok kan du sammenligne den med [Deep Q-Networks i PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), som lærer verdien av hver handling. Beregn ekstra tid til de 400 treningsepisodene. Det kreves ekstra biblioteker og en skjerm for å tegne miljøet på skjermen. Resultater fra én kjøring med et fast seed viser ikke at metoden er pålitelig på tvers av flere kjøringer.

**Kontrollpunkt.** Klar til å gå videre når du kan:

- Beskrive trinnene i en genetisk algoritme: populasjon, utvalg, overkrysning og mutasjon.
- Forklare med egne ord hva en policy og en belønning er innen forsterkningslæring.
- Kjøre et Gymnasium-miljø og beskrive hva agenten observerer og gjør.
- Beskrive hva en NetLogo-modell simulerer, og hvilke begrensninger den har.

### Trinn 6: Etikk (Leksjon 24)

**Mål:** Lære prinsippene for ansvarlig KI og hvorfor de er viktige for det du bygger.

**Forkunnskaper:** Leksjonsteksten sier at du nesten er ferdig med kurset på dette tidspunktet, så den egner seg best som siste leksjon. Du kan lese den tidligere hvis du vil.

| Rekkefølge | Leksjon | Gjør dette | Rammeverk | Anslått tid |
| -- | -- | -- | -- | -- |
| 24 | [KI-etikk og ansvarlig KI](./lessons/7-Ethics/README.md) | Quiz, lesestoff og den tilknyttede Microsoft Learn-læringsbanen for selvstudium. | Ingen | 20 til 40 min |

**Kontrollpunkt.** Klar til å fullføre kurset når du kan:

- Nevne de seks prinsippene for ansvarlig KI i leksjonen og gi et eksempel på hvert av dem.
- Forklare hvorfor balansering av data alene ikke garanterer rettferdighet.
- Nevne to verktøy fra Responsible AI Toolbox.

## Studietips

1. **Start på nytt og kjør alle cellene.** Før du stoler på en notatbok, starter du kjernen på nytt og kjører alle cellene fra toppen. Slik anbefales det på siden med instruksjoner for kjøring, fordi gamle resultater ikke viser om den nåværende koden fungerer.
2. **Endre én ting om gangen.** Mange notatbøker har utfordringer der du blir bedt om å justere koden. Endre én innstilling, kjør koden, og skriv ned hva som endret seg.
3. **Før en læringslogg.** Etter hver leksjon skriver du tre linjer: hva du lærte, hva du syntes var forvirrende, og hva du vil prøve videre.
4. **Ta quizene.** Den første quizen forteller deg hva du bør se etter. Den andre viser hva du har fått med deg.
5. **Velg ett rammeverk.** I leksjonene står det at du kan følge ett rammeverk. Det blir vanskelig å sammenligne hvis du bytter underveis.
6. **Bruk et mindre alternativ hvis treningen går sakte.** Feilsøkingsveiledningen foreslår at du bruker eksempeldata, og README-filen for NLP foreslår en mindre minibatch-størrelse når minnet tar slutt. Les de lagrede resultatene i notatboken hvis du ikke kan vente.
7. **Les før du kjører.** Gå gjennom koden før du kjører den, og ikke last inn notatbøker eller modellfiler fra kilder du ikke stoler på.
8. **Hold miljøene atskilt.** Hvis en leksjon krever en annen biblioteksversjon, lager du et nytt miljø. Ikke oppgrader alt i kursmiljøet ditt.

## Fortsett å lære

### Microsoft Learn

README-filen for kurset lenker til disse modulene og samlingene:

- [Microsoft Learn-samling for dette kurset](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introduksjon til datasyn med TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introduksjon til naturlig språkbehandling med TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Ta i bruk prinsipper og praksis for ansvarlig KI](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Kom i gang med KI-applikasjoner og agenter på Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Utvikle generative KI-apper i Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Andre læreplaner

README-filen for kurset lister opp relaterte kurs fra det samme teamet. Dette er gode neste steg:

| Hvis du vil lære om ... | Prøv |
| -- | -- |
| Klassisk maskinlæring | [ML for Beginners](https://aka.ms/ml-beginners) |
| Arbeid med data | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Generative KI-applikasjoner | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agenter | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Se delen «Other Curricula» i [README-filen for kurset](./README.md) for hele listen.

### Fellesskap

- Bli med i [Microsoft Foundry Discord-serveren](https://discord.gg/nTYy5BXMWG) for å møte andre som lærer.
- Still spørsmål om produkter i [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum).
- Bli med i [kursdiskusjonene](https://github.com/microsoft/AI-For-Beginners/discussions) eller [opprett en sak](https://github.com/microsoft/AI-For-Beginners/issues) hvis du finner en feil.

## Vanlige problemer

Disse oppføringene finnes i [feilsøkingsveiledningen](./troubleshoot.md). Start der for å finne fremgangsmåten.

| Hvis du ser ... | Les |
| -- | -- |
| `ModuleNotFoundError` eller importfeil, eller feil Python-versjon | Problemer med Python-miljøet (punkt 2) |
| `jupyter: command not found` | Jupyter er ikke installert (punkt 3) |
| Versjonskonflikter eller advarsler om inkompatible pakker | Konflikter mellom avhengighetsversjoner (punkt 4) |
| En manglende konfigurasjon eller `KeyError` for en innstilling | Miljøvariabler er ikke angitt (punkt 5) |
| En notatbok som ikke vil åpnes | Notatboken vil ikke åpnes eller kjøres (punkt 6) |
| Kjernen avsluttes eller starter på nytt, eller du går tom for minne | Kjernen krasjer eller fryser (punkt 7) |
| Treg kjøring av notatbøker | Notatbøker kjører sakte (punkt 8) |
| Kloningen mislykkes | Problemer med å klone repositoriet (punkt 1) |

Står du fortsatt fast? Søk først blant [eksisterende saker](https://github.com/microsoft/AI-For-Beginners/issues) og opprett deretter en ny sak med navnet på leksjonen og hele feilmeldingen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->