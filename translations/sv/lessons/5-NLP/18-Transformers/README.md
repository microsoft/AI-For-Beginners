# Attentionmekanismer och Transformer-modeller

## [Förkunskapstest](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Ett av de viktigaste problemen inom NLP-området är **maskinöversättning**, , en grundläggande uppgift som ligger till grund för verktyg som Google Translate. I det här avsnittet fokuserar vi på maskinöversättning, eller mer generellt på alla *sekvens-till-sekvens-* uppgifter ((som också kallas **meningstransduktion)**).

Med RNN:er implementeras sekvens-till-sekvens med två rekurrenta nätverk, där det ena nätverket, **kodaren**, komprimerar en indatasekvens till ett dolt tillstånd, medan det andra nätverket, **avkodaren**, vecklar ut detta dolda tillstånd till ett översatt resultat. Det finns ett par problem med det här tillvägagångssättet:

* Det sista tillståndet i kodarnätverket har svårt att komma ihåg början av en mening, vilket leder till sämre modellkvalitet för långa meningar
* Alla ord i en sekvens har samma inverkan på resultatet. I verkligheten har dock vissa ord i indatasekvensen ofta större inverkan på sekvensens utdata än andra.

**Attentionmekanismer** ger ett sätt att vikta varje indatavektors kontextuella inverkan på varje utdataförutsägelse från RNN:et. Det implementeras genom att skapa genvägar mellan indatans RNN:s och utdatanätverkets mellanliggande tillstånd. På så sätt tar vi, när utdatasymbolen y genereras<sub>t</sub>, hänsyn till alla dolda indatatillstånd h<sub>i</sub>, med olika viktkoefficienter &alpha;<sub>t,i</sub>.

![Bild som visar en kodar-/avkodarmodell med ett additivt attentionlager](../../../../../translated_images/sv/encoder-decoder-attention.7a726296894fb567.webp)

> Kodar-avkodarmodellen med additiv attentionmekanism i [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), citerad från [det här blogginlägget](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Attentionmatrisen {&alpha;<sub>i,j</sub>} visar i vilken grad vissa indatord bidrar till genereringen av ett visst ord i utdatasekvensen. Nedan visas ett exempel på en sådan matris:

![Bild som visar en exempeljustering från RNNsearch-50, hämtad från Bahdanau – arviz.org](../../../../../translated_images/sv/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figur från [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig. 3)

Attentionmekanismer ligger bakom en stor del av den nuvarande eller näst intill senaste toppnivån inom NLP. Attention ökar dock antalet modellparametrar avsevärt, vilket ledde till skalningsproblem med RNN:er. Ett viktigt hinder för att skala upp RNN:er är att modellernas rekurrenta natur gör det svårt att gruppera och parallellisera träningen. I ett RNN måste varje element i en sekvens behandlas i ordningsföljd, vilket innebär att det inte enkelt kan parallelliseras.

![En kodare läser kinesiska tecken medan en avkodare producerar den engelska frasen ”Knowledge is power”.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figur från [Googles blogg](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Kombinationen av attentionmekanismer och den här begränsningen ledde till att Transformer-modellerna skapades, de som vi känner till och använder i dag, från BERT (2018) till GPT-familjen av stora språkmodeller.

## Transformer-modeller

En av huvudidéerna bakom transformermodeller är att undvika RNN:ernas sekventiella natur och skapa en modell som kan parallelliseras under träningen. Detta uppnås genom att implementera två idéer:

* positionskodning
* att använda självattention för att fånga mönster i stället för RNN:er (eller CNN:er) (därför heter artikeln som introducerar transformermodeller *[Attention Is All You Need](https://arxiv.org/abs/1706.03762)*

### Positionskodning/Inbäddning

Idén med positionskodning är följande. 
1. När vi använder RNN:er representeras tokenens relativa position av antalet steg och behöver därför inte representeras uttryckligen. 
2. Men när vi går över till attention behöver vi känna till tokenens relativa positioner i en sekvens. 
3. För att få positionskodning kompletterar vi vår sekvens av token med en sekvens av tokenpositioner i sekvensen (det vill säga en sekvens med talen 0, 1, 2, ...; i figuren nedan börjar räkningen på 1, vilket fungerar på samma sätt).
4. Sedan kombinerar vi tokenpositionen med en tokeninbäddningsvektor. För att omvandla positions- (heltalet) till en vektor kan vi använda olika metoder:

* Träningsbar inbäddning, liknande tokeninbäddning. Det är den metod vi använder här. Vi tillämpar inbäddningslager på både token och deras positioner, vilket ger inbäddningsvektorer med samma dimensioner som vi sedan adderar.
* En fast positionskodningsfunktion, som föreslogs i originalartikeln.

<img src="../../../../../translated_images/sv/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Bild av författaren

Resultatet av positionsinbäddningen representerar både den ursprungliga tokenen och dess position i sekvensen.

### Självattention med flera huvuden

Därefter behöver vi fånga mönster i sekvensen. För att göra det använder transformermodeller en **självattention-** mekanism, som i princip innebär att attention tillämpas på samma sekvens som både indata och utdata. Med självattention kan vi ta hänsyn till **kontexten** i meningen och se vilka ord som är relaterade till varandra. Den kan till exempel visa vilka ord som syftar på varandra genom koreferens, som *det*, och samtidigt ta hänsyn till kontexten:

![I ”Djuret korsade inte gatan eftersom det var för trött” är attention från ”det” starkast riktad mot ”djuret”. När ”trött” ändras till ”bred” är den i stället starkast riktad mot ”gatan”.](../../../../../translated_images/sv/CoreferenceResolution.861924d6d384a7d6.webp)

> Bild från [Google Blog](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

I transformermodeller använder vi **attention med flera huvuden** för att ge nätverket förmågan att fånga flera olika typer av beroenden, till exempel relationer mellan ord på lång respektive kort sikt, koreferens respektive andra relationer och så vidare.

[TensorFlow-anteckningsboken](TransformersTF.ipynb) innehåller fler detaljer om implementeringen av transformerlager.

### Kodare-avkodar-attention

I transformermodeller används attention på två ställen:

* För att fånga mönster i indatatexten med hjälp av självattention
* För att översätta sekvenser – det är attentionlagret mellan kodaren och avkodaren.

Kodare-avkodar-attention liknar mycket den attentionmekanism som används i RNN:er och beskrevs i början av det här avsnittet. Den här animerade bilden förklarar vilken roll kodare-avkodar-attention spelar.

![Animerad GIF som visar hur beräkningarna utförs i transformermodeller.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Eftersom varje indataposition mappas oberoende till varje utdataposition kan transformermodeller parallellisera bättre än RNN:er, vilket möjliggör mycket större och mer uttrycksfulla språkmodeller. Varje attentionhuvud kan användas för att lära sig olika relationer mellan ord, vilket förbättrar nedströmsuppgifter inom naturlig språkbehandling.

## BERT

**BERT** (Bidirectional Encoder Representations from Transformers) är ett mycket stort transformernätverk med flera lager, med 12 lager för *BERT-base*, och 24 för *BERT-large*. Modellen förtränas först på en stor textkorpus (Wikipedia + böcker) med oövervakad träning genom att (förutsäga maskerade ord i en mening). Under förträningen tillägnar sig modellen en omfattande språkförståelse, som sedan kan utnyttjas med andra datauppsättningar genom finjustering. Den här processen kallas **transfer learning**.

![BERT får en mening med ett maskerat ord och förutsäger ordet utifrån utdata på den maskerade positionen.](../../../../../translated_images/sv/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Bild [källa](http://jalammar.github.io/illustrated-bert/)

## ✍️ Övningar: Transformer-modeller

Fortsätt lära dig i följande anteckningsböcker:

* [Transformer-modeller i PyTorch](TransformersPyTorch.ipynb)
* [Transformer-modeller i TensorFlow](TransformersTF.ipynb)

## Slutsats

I den här lektionen har du lärt dig om Transformer-modeller och attentionmekanismer, som alla är viktiga verktyg i NLP-verktygslådan. Det finns många varianter av Transformer-arkitekturer, bland annat BERT, DistilBERT, BigBird, GPT och fler, som kan finjusteras. Paketet [HuggingFace](https://github.com/huggingface/) tillhandahåller ett arkiv för träning av många av dessa arkitekturer med PyTorch. Transformers v5 har inte längre stöd för TensorFlow, så [TensorFlow-anteckningsboken](TransformersTF.ipynb) implementerar ett transformerblock med Keras och använder inte Hugging Face-modeller.

## 🚀 Utmaning

## [Efterföreläsningstest](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Repetition och självstudier

* [Blogginlägg](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), som förklarar den klassiska artikeln [Attention Is All You Need](https://arxiv.org/abs/1706.03762) om transformermodeller.
* [En serie blogginlägg](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) om transformermodeller, där arkitekturen förklaras i detalj.

## [Inlämningsuppgift](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->