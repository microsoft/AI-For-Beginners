# Aandachtsmechanismen en Transformers

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Een van de belangrijkste problemen binnen het NLP-domein is **machinevertaling**, een essentiële taak die ten grondslag ligt aan hulpmiddelen zoals Google Translate. In dit onderdeel richten we ons op machinevertaling, of, meer in het algemeen, op elke *sequence-to-sequence* taak (die ook wel **zinstransductie**).

Met RNN's wordt sequence-to-sequence geïmplementeerd met twee recurrente netwerken, waarbij het ene netwerk, de **encoder**, een invoerreeks samenvoegt tot een verborgen toestand, terwijl een ander netwerk, de **decoder**, deze verborgen toestand uitrolt tot een vertaald resultaat. Deze aanpak kent een aantal problemen:

* De eindtoestand van het encodernetwerk heeft moeite om het begin van een zin te onthouden, wat leidt tot een slechte modelkwaliteit bij lange zinnen
* Alle woorden in een reeks hebben dezelfde invloed op het resultaat. In werkelijkheid hebben bepaalde woorden in de invoerreeks echter vaak meer invloed op opeenvolgende uitvoerwaarden dan andere.

**Aandachtsmechanismen** bieden een manier om de contextuele invloed van elke invoervector op elke uitvoervoorspelling van het RNN te wegen. Dit wordt geïmplementeerd door verbindingen te maken tussen tussenliggende toestanden van het invoer-RNN en het uitvoer-RNN. Op deze manier houden we bij het genereren van het uitvoersymbool y<sub>t</sub>, rekening met alle verborgen invoertoestanden h<sub>i</sub>, met verschillende weegcoëfficiënten &alpha;<sub>t,i</sub>.

![Afbeelding van een encoder/decodermodel met een additieve aandachtslaag](../../../../../translated_images/nl/encoder-decoder-attention.7a726296894fb567.webp)

> Het encoder-decodermodel met een additief aandachtsmechanisme uit [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), overgenomen uit [dit blogbericht](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

De aandachtsmatrix {&alpha;<sub>i,j</sub>} geeft weer in welke mate bepaalde invoerwoorden een rol spelen bij het genereren van een bepaald woord in de uitvoerreeks. Hieronder staat een voorbeeld van zo'n matrix:

![Afbeelding van een voorbeelduitlijning gevonden door RNNsearch-50, afkomstig van Bahdanau - arviz.org](../../../../../translated_images/nl/bahdanau-fig3.09ba2d37f202a6af.webp)

> Afbeelding uit [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig.3)

Aandachtsmechanismen zijn verantwoordelijk voor een groot deel van de huidige, of bijna huidige, state-of-the-art in NLP. Aandacht toevoegen verhoogt echter het aantal modelparameters aanzienlijk, wat bij RNN's tot schaalbaarheidsproblemen leidde. Een belangrijke beperking bij het schalen van RNN's is dat de recurrente aard van de modellen het lastig maakt om de training in batches uit te voeren en te paralleliseren. In een RNN moet elk element van een reeks in volgorde worden verwerkt, waardoor het niet eenvoudig kan worden geparalleliseerd.

![Een encoder leest Chinese tekens terwijl een decoder de Engelse uitdrukking "Knowledge is power" produceert.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Afbeelding uit [de blog van Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

De combinatie van aandachtsmechanismen met deze beperking leidde tot de ontwikkeling van de Transformer-modellen die we vandaag kennen en gebruiken, van BERT (2018) tot de GPT-familie van grote taalmodellen.

## Transformer-modellen

Een van de belangrijkste ideeën achter transformers is om de sequentiële aard van RNN's te vermijden en een model te maken dat tijdens de training parallel kan worden uitgevoerd. Dit wordt bereikt door twee ideeën toe te passen:

* positionele codering
* het zelfaandachtsmechanisme gebruiken om patronen vast te leggen in plaats van RNN's (of CNN's) (daarom heet het artikel waarin transformers worden geïntroduceerd *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Positionele codering/Embedding

Het idee achter positionele codering is als volgt. 
1. Bij het gebruik van RNN's wordt de relatieve positie van de tokens weergegeven door het aantal stappen en hoeft deze dus niet expliciet te worden weergegeven. 
2. Zodra we echter overstappen op aandacht, moeten we de relatieve posities van tokens binnen een reeks kennen. 
3. Voor positionele codering voegen we aan onze reeks tokens een reeks tokenposities binnen de reeks toe (dat wil zeggen een reeks getallen 0, 1, 2, ...; in de onderstaande afbeelding begint het tellen bij 1, wat op dezelfde manier werkt).
4. Vervolgens combineren we de tokenpositie met een tokenembeddingvector. Om de positie (geheel getal) om te zetten in een vector, kunnen we verschillende benaderingen gebruiken:

* Trainbare embedding, vergelijkbaar met tokenembedding. Dit is de aanpak die we hier gebruiken. We passen embeddinglagen toe op zowel de tokens als hun posities, wat embeddingvectoren met dezelfde dimensies oplevert. Deze tellen we vervolgens bij elkaar op.
* Een vaste positionele coderingsfunctie, zoals voorgesteld in het oorspronkelijke artikel.

<img src="../../../../../translated_images/nl/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Afbeelding van de auteur

Het resultaat van positionele embeddings bevat zowel het oorspronkelijke token als de positie ervan binnen een reeks.

### Multi-head zelfaandacht

Vervolgens moeten we patronen binnen onze reeks vastleggen. Daarvoor gebruiken transformers een **zelfaandachts** mechanisme, wat in wezen aandacht is die wordt toegepast op dezelfde reeks als invoer en uitvoer. Dankzij zelfaandacht kunnen we rekening houden met **context** binnen de zin en zien welke woorden met elkaar verband houden. Zo kunnen we bijvoorbeeld zien naar welke woorden verwijzingen zoals *het*, verwijzen en ook rekening houden met de context:

![In "The animal didn't cross the street because it was too tired" is de aandacht van "it" het sterkst gericht op "animal". Wanneer "tired" wordt vervangen door "wide", is de aandacht het sterkst gericht op "street".](../../../../../translated_images/nl/CoreferenceResolution.861924d6d384a7d6.webp)

> Afbeelding uit de [blog van Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

In transformers gebruiken we **multi-head-aandacht** om het netwerk verschillende soorten afhankelijkheden te laten vastleggen, bijvoorbeeld relaties tussen woorden op lange en korte afstand, coreferentie of iets anders, enzovoort.

[TensorFlow-notebook](TransformersTF.ipynb) bevat meer informatie over de implementatie van transformerlagen.

### Encoder-decoder-aandacht

In transformers wordt aandacht op twee plaatsen gebruikt:

* Om patronen in de invoertekst vast te leggen met zelfaandacht
* Om sequenties te vertalen: dit is de aandachtslaag tussen de encoder en de decoder.

Encoder-decoder-aandacht lijkt sterk op het aandachtsmechanisme dat in RNN's wordt gebruikt, zoals aan het begin van dit onderdeel beschreven. Deze geanimeerde afbeelding legt de rol van encoder-decoder-aandacht uit.

![Geanimeerde GIF die laat zien hoe de evaluaties in transformer-modellen worden uitgevoerd.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Omdat elke invoerpositie onafhankelijk aan elke uitvoerpositie wordt gekoppeld, kunnen transformers beter parallel werken dan RNN's. Hierdoor zijn veel grotere en expressievere taalmodellen mogelijk. Elke aandachthead kan worden gebruikt om verschillende relaties tussen woorden te leren, wat NLP-taken verderop in de keten verbetert.

## BERT

**BERT** (Bidirectional Encoder Representations from Transformers) is een zeer groot meerlagig transformernetwerk met 12 lagen voor *BERT-base*, en 24 voor *BERT-large*. Het model wordt eerst vooraf getraind op een groot tekstcorpus (WikiPedia + boeken) met ongesuperviseerde training (waarbij gemaskeerde woorden in een zin worden voorspeld). Tijdens de voortraining neemt het model een aanzienlijke hoeveelheid taalkennis op, die vervolgens met andere datasets kan worden benut via fine-tuning. Dit proces heet **transfer learning**.

![BERT krijgt een zin met een gemaskeerd woord en voorspelt het woord op basis van de uitvoer op de gemaskeerde positie.](../../../../../translated_images/nl/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Afbeeldings [bron](http://jalammar.github.io/illustrated-bert/)

## ✍️ Oefeningen: Transformers

Ga verder met leren in de volgende notebooks:

* [Transformers in PyTorch](TransformersPyTorch.ipynb)
* [Transformers in TensorFlow](TransformersTF.ipynb)

## Conclusie

In deze les heb je kennisgemaakt met Transformers en aandachtsmechanismen, essentiële hulpmiddelen in de NLP-gereedschapskist. Er bestaan veel varianten van Transformer-architecturen, waaronder BERT, DistilBERT, BigBird, GPT en meer, die fijn kunnen worden afgestemd. Het [HuggingFace-pakket](https://github.com/huggingface/) biedt een repository voor het trainen van veel van deze architecturen met PyTorch. Transformers v5 biedt geen ondersteuning meer voor TensorFlow, dus het [TensorFlow-notebook](TransformersTF.ipynb) implementeert een transformerblok met Keras en gebruikt geen Hugging Face-modellen.

## 🚀 Uitdaging

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Herhalen en zelfstudie

* [Blogbericht](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), waarin het klassieke artikel [Attention is all you need](https://arxiv.org/abs/1706.03762) over transformers wordt uitgelegd.
* [Een reeks blogberichten](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) over transformers, waarin de architectuur in detail wordt uitgelegd.

## [Opdracht](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->