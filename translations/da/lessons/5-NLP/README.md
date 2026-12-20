# Behandling af naturligt sprog

![Oversigt over NLP-opgaver i en krusedulle](../../../../translated_images/da/ai-nlp.b22dcb8ca4707cea.webp)

I dette afsnit fokuserer vi på at bruge neurale netværk til at håndtere opgaver inden for **behandling af naturligt sprog (NLP)**. Der er mange NLP-problemer, som vi gerne vil have computere til at kunne løse:

* **Tekstklassifikation** er et typisk klassifikationsproblem, der vedrører tekstsekvenser. Eksempler omfatter klassificering af e-mails som spam eller ikke-spam eller kategorisering af artikler som sport, erhvervsliv, politik osv. Når vi udvikler chatbots, er vi også ofte nødt til at forstå, hvad en bruger ville sige – i dette tilfælde arbejder vi med **intentklassifikation**. Ofte skal vi håndtere mange kategorier inden for intentklassifikation.
* **Sentimentanalyse** identificerer følelsen i en tekst. Det kan være en klassifikationsopgave (for eksempel positiv eller negativ) eller en regressionsopgave (hvor der forudsiges en kontinuert score). I **aspektbaseret sentimentanalyse** (ABSA)tilskriver vi forskellige aspekter en følelse, for eksempel: *På denne restaurant kunne jeg godt lide køkkenet, men stemningen var forfærdelig*.
* **Genkendelse af navngivne entiteter** (NER) handler om at udtrække bestemte entiteter fra tekst. For eksempel skal vi måske forstå, at ordet i sætningen *Jeg skal flyve til Paris i morgen* ordet *i morgen* henviser til DATE, og at *Paris* er en LOCATION.  
* **Udtrækning af nøgleord** ligner NER, men her skal vi automatisk udtrække ord, der er vigtige for sætningens betydning, uden forudgående træning for bestemte entitetstyper.
* **Tekstklyngedannelse** kan være nyttig, når vi vil gruppere lignende sætninger, for eksempel lignende henvendelser i tekniske supportdialoger.
* **Spørgsmålsbesvarelse** handler om en models evne til at besvare et bestemt spørgsmål. Modellen modtager et tekstafsnit og et spørgsmål som input, og den skal angive det sted i teksten, hvor svaret på spørgsmålet findes (eller nogle gange generere selve svaret).
* **Tekstgenerering** er en models evne til at generere ny tekst. Det kan betragtes som en klassifikationsopgave, der forudsiger det næste bogstav/eller ord baseret på en *tekstprompt*. Avancerede tekstgenereringsmodeller, kendt som store sprogmodeller (GPT-familien er et eksempel; se [lektion 20](./20-LangModels/README.md)), kan løse andre NLP-opgaver såsom klassifikation ved hjælp af en teknik, der kaldes [promptprogrammering](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) eller [promptteknik](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Tekstopsummering** er en teknik, hvor vi vil have en computer til at "læse" en lang tekst og opsummere den i nogle få sætninger.
* **Maskinoversættelse** kan betragtes som en kombination af tekstforståelse på ét sprog og tekstgenerering på et andet.

I begyndelsen blev de fleste NLP-opgaver løst ved hjælp af traditionelle metoder såsom grammatikker. I maskinoversættelse brugte man for eksempel parsere til at omdanne den oprindelige sætning til et syntakstræ. Derefter udtrak man strukturer på et højere semantisk niveau for at repræsentere sætningens betydning, og ud fra denne betydning og målsprogets grammatik genererede man resultatet. I dag løses mange NLP-opgaver mere effektivt ved hjælp af neurale netværk.

> Mange klassiske NLP-metoder er implementeret i [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Python-biblioteket. Der findes en fremragende [NLTK Book](https://www.nltk.org/book/) online, som beskriver, hvordan forskellige NLP-opgaver kan løses ved hjælp af NLTK.

På vores kursus fokuserer vi primært på at bruge neurale netværk til NLP, og vi bruger NLTK efter behov.

Vi har allerede lært om at bruge neurale netværk til at håndtere tabeldata og billeder. Den væsentligste forskel mellem disse datatyper og tekst er, at tekst er en sekvens med variabel længde, mens inputstørrelsen for billeder er kendt på forhånd. Konvolutionsnetværk kan udtrække mønstre fra inputdata, men mønstre i tekst er mere komplekse. For eksempel kan en negation være adskilt fra subjektet af et vilkårligt antal ord (f.eks. *Jeg kan ikke lide appelsiner*, sammenlignet med *Jeg kan ikke lide de store, farverige, lækre appelsiner*), og det skal stadig fortolkes som ét mønster. Derfor skal vi introducere nye typer neurale netværk for at håndtere sprog, såsom *rekurrente netværk* og *transformere*.

## Installer biblioteker

PyTorch-kravene (`requirements-pytorch.txt`) og TensorFlow-kravene (`requirements-tf.txt`) blev opdateret til de aktuelle notesbøger. Især gælder følgende:

* PyTorch-notesbøgerne bruger ikke længere `torchtext`, hvis [udvikling er stoppet](https://docs.pytorch.org/text/stable/). De indlæser data og opbygger ordforråd ved hjælp af den lille `nlpdata.py` hjælpefunktion i hver lektionsmappe, og GloVe-vektorerne i embeddings-notesbogen kommer fra `gensim.downloader`.
* TensorFlow-notesbøgerne bruger Keras 3 med de versioner, der er fastlåst i [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Filen angiver ikke Hugging Face Transformers: [Transformers v5 fjerner TensorFlow-backenden](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), så TensorFlow-notesbogen om transformere bygger sin egen transformerblok og finjusterer ikke Hugging Face BERT-modeller; brug PyTorch-notesbogen til det.
* `tensorflow_text` har ikke Windows-hjul, så det installeres kun på Linux og macOS. Ingen af TensorFlow-notesbøgerne har brug for det.
* `tensorflow-datasets` importerer `importlib_resources` men angiver den kun for Python-versioner under 3.9, så både denne fil og kursets requirements-liste indeholder den. De fastlåser også PyArrow 25.0.0 for at bevare kompatibiliteten med kursets NumPy 1.26-miljø. Rodmappens requirements bruger nu samme TensorFlow 2.21-serie; ældre TensorFlow 2.17-miljøer kan få en protobuf-konflikt (se [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow-notesbogen om genkendelse af navngivne entiteter kræver `ner_dataset.csv` filen fra [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), som du skal downloade til notesbogens mappe.

Brug et isoleret miljø, og kontrollér afhængighederne for den notesbog, du vælger. De to frameworks har separate krav.

**EXECUTED-FULL:** De aktuelle TensorFlow-krav blev installeret sammen med kursets og Binders krav i Linux Docker på Python 3.11.18 og 3.12.16 med NumPy 1.26.4 og SciPy 1.13.1. Fra rodmappen i repositoriet `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` bestod alle otte offlinekontroller, herunder klargøring af datasæt, tokenisering, træning og lagring af modeller.

**EXECUTED-SMOKE:** Tidligere versioner af disse krav blev installeret på Python 3.13, hvor de seks TensorFlow Datasets-notesbøger og syv PyTorch-notesbøger blev kørt gennem deres første seks kodeceller.

**NOT RUN:** NLP-notesbøgerne blev ikke kørt helt igennem igen med den opdaterede teknologistak. Nogle downloader datasæt eller forudtrænede modeller (embeddings-notesbogen downloader cirka 1,7 GB), hvilket kan kræve betydelig diskplads og netværksadgang.

> Du kan prøve NLP med TensorFlow på [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Bemærkninger om PyTorch-hjælpekoden

PyTorch-hjælpefunktionerne reserverer indeks 0 til udfyldning og indeks 1 til ukendte ord i datasættets ordforråd. Når du bruger et eksternt ordforråd uden `<unk>`, skal du angive et `unk` indeks til `encode` og sikre, at modellen har en tilsvarende embeddingrække. Den rapporterede epoch loss er det prøvevægtede gennemsnit af de enkelte batchtab; tab beregnet med sum-reduktion divideres med antallet af eksempler.

## GPU-advarsel

I dette afsnit træner vi nogle steder ret store modeller i eksemplerne.
* **Brug en computer med GPU**: Det anbefales at køre notesbøgerne på en computer med GPU for at reducere ventetiden, når du arbejder med store modeller.
* **Begrænsninger i GPU-hukommelsen**: Kørsel på en GPU kan føre til, at GPU-hukommelsen slipper op, især når der trænes store modeller.
* **GPU-hukommelsesforbrug**: GPU-hukommelsesforbruget under træning afhænger af forskellige faktorer, herunder minibatchstørrelsen.
* **Minimér minibatchstørrelsen**: Hvis du får problemer med GPU-hukommelsen, kan du overveje at reducere minibatchstørrelsen i koden som en mulig løsning.
* **Frigivelse af GPU-hukommelse i TensorFlow**: Ældre versioner af TensorFlow frigiver muligvis ikke GPU-hukommelsen korrekt, når flere modeller trænes i én Python-kerne. Du kan styre GPU-hukommelsesforbruget effektivt ved at konfigurere TensorFlow til kun at allokere GPU-hukommelse efter behov.
* **Inkludering af kode**: Hvis TensorFlow kun skal øge GPU-hukommelsesallokeringen efter behov, skal du inkludere følgende kode i dine notesbøger:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Hvis du vil lære om NLP fra et klassisk ML-perspektiv, kan du besøge [denne serie af lektioner](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## I dette afsnit
I dette afsnit lærer vi om:

* [At repræsentere tekst som tensorer](13-TextRep/README.md)
* [Ordindlejringer](14-Embeddings/README.md)
* [Sprogmodellering](15-LanguageModeling/README.md)
* [Rekurrente neurale netværk](16-RNN/README.md)
* [Generative netværk](17-GenerativeNetworks/README.md)
* [Transformere](18-Transformers/README.md)
* [Genkendelse af navngivne entiteter](19-NER/README.md)
* [Forudtrænede store sprogmodeller](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->