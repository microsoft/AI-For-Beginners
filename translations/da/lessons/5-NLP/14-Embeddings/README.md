# Indlejringer

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Når vi trænede klassifikatorer baseret på BoW eller TF/IDF, arbejdede vi med højdimensionelle bag-of-words-vektorer med længden `vocab_size`, og vi konverterede eksplicit fra lavdimensionelle positionsrepræsentationsvektorer til sparsomme one-hot-repræsentationer. Denne one-hot-repræsentation er dog ikke hukommelseseffektiv. Desuden behandles hvert ord uafhængigt af de andre, dvs. one-hot-kodede vektorer udtrykker ikke nogen semantisk lighed mellem ord.

Idéen med **indlejring** er at repræsentere ord med tætte vektorer med lavere dimension, som på en eller anden måde afspejler et ords semantiske betydning. Senere vil vi diskutere, hvordan man opbygger meningsfulde ordindlejringer, men indtil videre kan vi betragte indlejringer som en måde at reducere dimensionstallet for en ordvektor på.

Indlejringslaget tager altså et ord som input og producerer en outputvektor med en angivet `embedding_size`. På en måde minder det meget om et `Linear` lag, men i stedet for at tage en one-hot-kodet vektor som input kan det tage et ordnummer, så vi undgår at oprette store one-hot-kodede vektorer.

Ved at bruge et indlejringslag som det første lag i vores klassifikatornetværk kan vi skifte fra en bag-of-words-model til en **embedding bag-** model, hvor vi først konverterer hvert ord i teksten til den tilsvarende indlejring og derefter beregner en samlet funktion over alle disse indlejringer, såsom `sum`, `average` eller `max`.  

![Billede, der viser en indlejringsklassifikator for fem sekvensord.](../../../../../translated_images/da/embedding-classifier-example.b77f021a7ee67eee.webp)

> Billede af forfatteren

## ✍️ Øvelser: Indlejringer

Fortsæt din læring i følgende notesbøger:
* [Indlejringer med PyTorch](EmbeddingsPyTorch.ipynb)
* [TensorFlow-indlejringer](EmbeddingsTF.ipynb)

## Semantiske indlejringer: Word2Vec

Selvom indlejringslaget lærte at mappe ord til vektorrepræsentationer, havde denne repræsentation ikke nødvendigvis nogen særlig semantisk betydning. Det ville være godt at lære en vektorrepræsentation, hvor lignende ord eller synonymer svarer til vektorer, der ligger tæt på hinanden målt med en vektormetrik (f.eks. den euklidiske afstand).

For at gøre det skal vi fortræne vores indlejringsmodel på en stor tekstsamling på en bestemt måde. En måde at træne semantiske indlejringer på kaldes [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Den bygger på to hovedarkitekturer, der bruges til at skabe en distribueret repræsentation af ord:

 - **Kontinuerlig bag-of-words** (CBoW) — i denne arkitektur træner vi modellen til at forudsige et ord ud fra den omgivende kontekst. Givet n-grammet $(W_{-2},W_{-1},W_0,W_1,W_2)$, er modellens mål at forudsige $W_0$ ud fra $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** vender CBoW-opgaven om: den bruger det aktuelle ord til at forudsige ord i den omgivende kontekst.

CBoW er hurtigere, mens skip-gram er langsommere, men bedre til at repræsentere sjældne ord.

![Billede, der viser både CBoW- og Skip-Gram-algoritmer til at konvertere ord til vektorer.](../../../../../translated_images/da/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Billede fra [denne artikel](https://arxiv.org/pdf/1301.3781.pdf)

Fortrænede Word2Vec-indlejringer (samt andre lignende modeller, såsom GloVe,) kan også bruges i stedet for indlejringslaget i neurale netværk. Vi skal dog håndtere ordforrådene, fordi ordforrådet, der blev brugt til at fortræne Word2Vec,/GloVe sandsynligvis adskiller sig fra ordforrådet i vores tekstkorpus. Se i ovenstående notesbøger, hvordan dette problem kan løses.

## Kontekstuelle indlejringer

En vigtig begrænsning ved traditionelle fortrænede indlejringsrepræsentationer som Word2Vec er problemet med at skelne mellem forskellige betydninger af et ord. Selvom fortrænede indlejringer kan indfange noget af ordenes betydning i kontekst, kodes alle mulige betydninger af et ord i den samme indlejring. Det kan give problemer i efterfølgende modeller, eftersom mange ord, såsom ordet 'play', har forskellige betydninger afhængigt af den kontekst, de bruges i.

Ordet 'play' har for eksempel en helt anden betydning i disse to sætninger:

- Jeg tog til et **teaterstykke** på teatret.
- John vil gerne **lege** med sine venner.

De fortrænede indlejringer ovenfor repræsenterer begge disse betydninger af ordet 'play' med den samme indlejring. For at overvinde denne begrænsning skal vi opbygge indlejringer baseret på en **sprogmodel**, der er trænet på et stort tekstkorpus, og som *ved* hvordan ord kan sættes sammen i forskellige kontekster. En diskussion af kontekstuelle indlejringer ligger uden for denne vejlednings rammer, men vi vender tilbage til dem, når vi senere på kurset taler om sprogmodeller.

## Konklusion

I denne lektion lærte du, hvordan man opbygger og bruger indlejringslag i TensorFlow og Pytorch for bedre at afspejle ordenes semantiske betydning.

## 🚀 Udfordring

Word2Vec er blevet brugt til nogle interessante anvendelser, herunder generering af sangtekster og poesi. Se [denne artikel](https://www.politetype.com/blog/word2vec-color-poems) der gennemgår, hvordan forfatteren brugte Word2Vec til at generere poesi. Se også [denne video af Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) for at få en anden forklaring på teknikken. Prøv derefter at anvende disse teknikker på dit eget tekstkorpus, måske hentet fra Kaggle.

## Valgfrit ekstra: Sammenlign indlejringer på din egen computer

Hvis du vil se en moderne indlejringsmodel sammen med en almindelig bag-of-words-model, kan du prøve det valgfrie [Sammenlign indlejringer med en lokal model](../../X-Extras/X4-Embeddings/README.md) laboratorium. Det kører en lille model med Foundry Local på din egen computer, kræver ingen konto eller nøgle og downloader cirka 495 MB, men kun hvis du giver samtykke. Intet andet på kurset afhænger af det.

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Gennemgang og selvstudium

Læs denne artikel om Word2Vec: [Effektiv estimering af ordrepræsentationer i vektorrum](https://arxiv.org/pdf/1301.3781.pdf)

## [Opgave: Notesbøger](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->