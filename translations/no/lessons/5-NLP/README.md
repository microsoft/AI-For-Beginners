# Naturlig språkbehandling

![Sammendrag av NLP-oppgaver i en skisse](../../../../translated_images/no/ai-nlp.b22dcb8ca4707cea.webp)

I denne delen skal vi fokusere på å bruke nevrale nettverk til å håndtere oppgaver knyttet til **naturlig språkbehandling (NLP)**. Det finnes mange NLP-problemer som vi vil at datamaskiner skal kunne løse:

* **Tekstklassifisering** er en typisk klassifiseringsoppgave knyttet til tekstsekvenser. Eksempler er å klassifisere e-postmeldinger som søppelpost eller ikke-søppelpost, eller å kategorisere artikler som sport, næringsliv, politikk osv. Når vi utvikler chatroboter, må vi ofte også forstå hva en bruker ønsket å si – i dette tilfellet arbeider vi med **intensjonsklassifisering**. Ofte må vi håndtere mange kategorier i intensjonsklassifisering.
* **Sentimentanalyse** identifiserer sentimentet i en tekst. Det kan være en klassifiseringsoppgave (for eksempel positivt eller negativt) eller en regresjonsoppgave (der vi predikerer en kontinuerlig skår). I **aspektbasert sentimentanalyse** (ABSA)tilordner vi sentiment til ulike aspekter, for eksempel: *På denne restauranten likte jeg maten, men atmosfæren var forferdelig*.
* **Gjenkjenning av navngitte entiteter** (NER) viser til oppgaven med å trekke ut bestemte entiteter fra tekst. For eksempel kan vi måtte forstå at ordet i uttrykket *Jeg må fly til Paris i morgen* ordet *i morgen* viser til DATO, og at *Paris* er en LOKASJON.  
* **Nøkkelordsekstraksjon** ligner på NER, men vi må automatisk trekke ut ord som er viktige for setningens betydning, uten forhåndstrening for bestemte entitetstyper.
* **Tekstklynging** kan være nyttig når vi vil gruppere lignende setninger, for eksempel lignende forespørsler i samtaler med teknisk støtte.
* **Spørsmål og svar** viser til modellens evne til å besvare et bestemt spørsmål. Modellen får et tekstutdrag og et spørsmål som inndata, og må oppgi hvor i teksten svaret på spørsmålet finnes (eller noen ganger generere selve svaret).
* **Tekstgenerering** er modellens evne til å generere ny tekst. Det kan betraktes som en klassifiseringsoppgave som predikerer neste bokstav/eller ord basert på en *tekstprompt*. Avanserte tekstgenereringsmodeller, kjent som store språkmodeller (GPT-familien er et eksempel; se [leksjon 20](./20-LangModels/README.md)), kan løse andre NLP-oppgaver, som klassifisering, ved hjelp av en teknikk kalt [promptprogrammering](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) eller [prompt engineering](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Tekstsammendrag** er en teknikk vi bruker når vi vil at en datamaskin skal «lese» en lang tekst og oppsummere den i noen få setninger.
* **Maskinoversettelse** kan betraktes som en kombinasjon av tekstforståelse på ett språk og tekstgenerering på et annet språk.

Til å begynne med ble de fleste NLP-oppgaver løst ved hjelp av tradisjonelle metoder, som grammatikker. I maskinoversettelse brukte man for eksempel parsere til å gjøre om den opprinnelige setningen til et syntakstre. Deretter hentet man ut strukturer på høyere semantisk nivå for å representere setningens betydning, og resultatet ble generert ut fra denne betydningen og grammatikken i målspråket. I dag løses mange NLP-oppgaver mer effektivt ved hjelp av nevrale nettverk.

> Mange klassiske NLP-metoder er implementert i [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Python-biblioteket. Det finnes en flott [NLTK Book](https://www.nltk.org/book/) tilgjengelig på nettet, som forklarer hvordan ulike NLP-oppgaver kan løses med NLTK.

I kurset vårt skal vi hovedsakelig fokusere på å bruke nevrale nettverk til NLP, og vi bruker NLTK ved behov.

Vi har allerede lært om bruk av nevrale nettverk til å håndtere tabelldata og bilder. Hovedforskjellen mellom disse datatypene og tekst er at tekst er en sekvens med variabel lengde, mens inndatastørrelsen for bilder er kjent på forhånd. Konvolusjonsnettverk kan trekke ut mønstre fra inndata, men mønstrene i tekst er mer komplekse. For eksempel kan en negasjon være skilt fra subjektet av et vilkårlig antall ord (f.eks. *Jeg liker ikke appelsiner*, mot *Jeg liker ikke de store, fargerike, smakfulle appelsinene*), og det bør fortsatt tolkes som ett mønster. For å håndtere språk må vi derfor introdusere nye typer nevrale nettverk, som *rekurrente nettverk* og *transformere*.

## Installer biblioteker

PyTorch-kravene (`requirements-pytorch.txt`) og TensorFlow-kravene (`requirements-tf.txt`) ble oppdatert for de gjeldende notatbøkene. Nærmere bestemt:

* PyTorch-notatbøkene bruker ikke lenger `torchtext`, som har fått [utviklingen stanset](https://docs.pytorch.org/text/stable/). De laster inn data og bygger vokabularer med den lille `nlpdata.py` hjelperen i hver leksjonsmappe, og GloVe-vektorene i innebyggingsnotatboken kommer fra `gensim.downloader`.
* TensorFlow-notatbøkene bruker Keras 3 med versjonene som er låst i [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Filen viser ikke til Hugging Face Transformers: [Transformers v5 fjerner TensorFlow-bakenden](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), så TensorFlow-notatboken om transformere bygger sin egen transformerblokk og finjusterer ikke Hugging Face BERT-modeller; bruk PyTorch-notatboken til dette.
* `tensorflow_text` har ingen Windows-binærpakker, så den installeres bare på Linux og macOS. Ingen av TensorFlow-notatbøkene trenger den.
* `tensorflow-datasets` importerer `importlib_resources` men oppgir den bare for Python-versjoner eldre enn 3.9, så både denne filen og kurskravene inkluderer den. De låser også PyArrow til 25.0.0 for å bevare kompatibiliteten med kursets NumPy 1.26-miljø. Rotkravene bruker nå samme TensorFlow 2.21-serie; eldre TensorFlow 2.17-miljøer kan få en protobuf-konflikt (se [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow-notatboken for gjenkjenning av navngitte entiteter trenger `ner_dataset.csv` filen fra [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), som du må laste ned til notatbokmappen.

Bruk et isolert miljø, og kontroller avhengighetene for notatboken du velger. De to rammeverkene har separate krav.

**FULLSTENDIG KJØRING:** De gjeldende TensorFlow-kravene ble installert sammen med kravene for kurset og Binder i Linux Docker med Python 3.11.18 og 3.12.16, NumPy 1.26.4 og SciPy 1.13.1. Fra rotmappen til repositoriet `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` bestod alle de åtte frakoblede kontrollene, inkludert klargjøring av datasett, tokenisering, trening og lagring av modeller.

**RØYKKJØRING:** Tidligere versjoner av disse kravene ble installert med Python 3.13, der de seks TensorFlow Datasets-notatbøkene og de sju PyTorch-notatbøkene ble kjørt gjennom de seks første kodecellene.

**IKKE KJØRT:** NLP-notatbøkene ble ikke kjørt på nytt i sin helhet med den oppdaterte programvarestakken. Noen laster ned datasett eller forhåndstrente modeller (notatboken for innebygginger laster ned omtrent 1,7 GB), noe som kan kreve mye diskplass og nettverkstilgang.

> Du kan prøve NLP med TensorFlow på [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Merknader om PyTorch-hjelperkoden

PyTorch-hjelperne reserverer indeks 0 til utfylling og indeks 1 til ukjente ord i datasettets vokabular. Når du bruker et eksternt vokabular uten `<unk>`, oppgir du en `unk` indeks for `encode` og sørger for at modellen har en tilhørende rad i innebyggingsmatrisen. Rapportert epokketap er det utvalgsvektede gjennomsnittet av skalare batchtap; tap som summeres, deles på antallet eksempler.

## GPU-advarsel

I denne delen trener vi ganske store modeller i noen av eksemplene.
* **Bruk en datamaskin med GPU**: Det anbefales å kjøre notatbøkene på en datamaskin med GPU for å redusere ventetiden når du arbeider med store modeller.
* **Begrensninger for GPU-minne**: Når du kjører på en GPU, kan du gå tom for GPU-minne, særlig når du trener store modeller.
* **GPU-minnebruk**: Hvor mye GPU-minne som brukes under trening, avhenger av flere faktorer, blant annet minibatchstørrelsen.
* **Reduser minibatchstørrelsen**: Hvis du får problemer med GPU-minnet, kan du prøve å redusere minibatchstørrelsen i koden.
* **Frigjøring av GPU-minne i TensorFlow**: Eldre versjoner av TensorFlow frigjør kanskje ikke GPU-minnet riktig når flere modeller trenes i samme Python-kjerne. For å håndtere GPU-minnebruken effektivt kan du konfigurere TensorFlow slik at det bare tildeler GPU-minne ved behov.
* **Inkludering av kode**: Hvis du vil konfigurere TensorFlow slik at det bare øker GPU-minnetildelingen ved behov, inkluderer du følgende kode i notatbøkene:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Hvis du vil lære om NLP fra et klassisk ML-perspektiv, kan du besøke [denne samlingen av leksjoner](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## I denne delen
I denne delen skal vi lære om:

* [Å representere tekst som tensorer](13-TextRep/README.md)
* [Ordinnbygginger](14-Embeddings/README.md)
* [Språkmodellering](15-LanguageModeling/README.md)
* [Rekurrente nevrale nettverk](16-RNN/README.md)
* [Generative nettverk](17-GenerativeNetworks/README.md)
* [Transformere](18-Transformers/README.md)
* [Gjenkjenning av navngitte entiteter](19-NER/README.md)
* [Forhåndstrente store språkmodeller](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->