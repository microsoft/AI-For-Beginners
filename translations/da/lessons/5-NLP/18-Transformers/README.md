# Opmærksomhedsmekanismer og Transformer-modeller

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Et af de vigtigste problemer inden for NLP er **maskinoversættelse**, en essentiel opgave, der ligger til grund for værktøjer som Google Translate. I dette afsnit fokuserer vi på maskinoversættelse eller mere generelt på enhver *sekvens-til-sekvens-* opgave (som også kaldes **sætnings-transduktion**).

Med RNN'er implementeres sekvens-til-sekvens ved hjælp af to rekurrente netværk, hvor det ene netværk, **koderen**, sammentrækker en inputsekvens til en skjult tilstand, mens et andet netværk, **dekoderen**, folder denne skjulte tilstand ud til et oversat resultat. Der er et par problemer med denne tilgang:

* Den endelige tilstand i kodernetværket har svært ved at huske begyndelsen af en sætning, hvilket medfører en dårligere modelkvalitet for lange sætninger
* Alle ord i en sekvens har samme indflydelse på resultatet. I virkeligheden har bestemte ord i inputsekvensen dog ofte større indflydelse på de sekventielle output end andre.

**Opmærksomhedsmekanismer** giver mulighed for at vægte hver inputvektors kontekstuelle indflydelse på hver outputforudsigelse fra RNN'et. Det implementeres ved at oprette genveje mellem input-RNN'ets og output-RNN'ets mellemliggende tilstande. På denne måde tager vi, når vi genererer outputsymbolet y<sub>t</sub>, alle inputtets skjulte tilstande h<sub>i</sub>i betragtning med forskellige vægtkoefficienter &alpha;<sub>t,i</sub>.

![Billede, der viser en koder/dekoder-model med et additivt opmærksomhedslag](../../../../../translated_images/da/encoder-decoder-attention.7a726296894fb567.webp)

> Koder-dekoder-modellen med additiv opmærksomhedsmekanisme fra [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), citeret fra [dette blogindlæg](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Opmærksomhedsmatricen {&alpha;<sub>i,j</sub>} repræsenterer graden af, i hvor høj grad bestemte inputord indgår i genereringen af et givent ord i outputsekvensen. Nedenfor ses et eksempel på en sådan matrix:

![Billede, der viser et eksempel på alignment fundet af RNNsearch-50, fra Bahdanau – arviz.org](../../../../../translated_images/da/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figur fra [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig. 3)

Opmærksomhedsmekanismer er ansvarlige for en stor del af det aktuelle eller næsten aktuelle state of the art inden for NLP. Opmærksomhed øger dog antallet af modelparametre betydeligt, hvilket førte til skaleringsproblemer med RNN'er. En vigtig begrænsning ved skalering af RNN'er er, at modellernes rekurrente natur gør det vanskeligt at batchbehandle og parallelisere træningen. I et RNN skal hvert element i en sekvens behandles i rækkefølge, hvilket betyder, at behandlingen ikke let kan paralleliseres.

![En koder læser kinesiske tegn, mens en dekoder genererer den engelske sætning »Knowledge is power«.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figur fra [Googles blog](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Indførelsen af opmærksomhedsmekanismer kombineret med denne begrænsning førte til skabelsen af de Transformer-modeller, vi kender og bruger i dag, fra BERT (2018) til GPT-familien af store sprogmodeller.

## Transformer-modeller

En af hovedidéerne bag transformere er at undgå RNN'ers sekventielle natur og skabe en model, der kan paralleliseres under træningen. Dette opnås ved at implementere to idéer:

* positionskodning
* brug af en selvopmærksomhedsmekanisme til at indfange mønstre i stedet for RNN'er (eller CNN'er) (derfor hedder artiklen, der introducerer transformere, *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Positionskodning/Indlejring

Idéen bag positionskodning er følgende. 
1. Når man bruger RNN'er, repræsenteres tokenenes relative position af antallet af trin, og derfor behøver den ikke at blive repræsenteret eksplicit. 
2. Når vi skifter til opmærksomhed, skal vi dog kende tokenenes relative positioner i en sekvens. 
3. For at få positionskodning føjer vi en sekvens af tokenpositioner i sekvensen til vores sekvens af tokens (dvs. en sekvens af tal 0, 1, 2, ...; figuren nedenfor begynder at tælle fra 1, hvilket fungerer på samme måde).
4. Derefter kombinerer vi tokenpositionen med en tokenindlejringsvektor. For at omdanne positions- (heltallet) til en vektor kan vi bruge forskellige metoder:

* Trænbar indlejring, som minder om tokenindlejring. Det er den metode, vi bruger her. Vi anvender indlejringslag på både tokens og deres positioner, hvilket giver indlejringsvektorer med samme dimensioner, som vi derefter lægger sammen.
* Fast positionskodningsfunktion, som foreslået i den oprindelige artikel.

<img src="../../../../../translated_images/da/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Billede af forfatteren

Resultatet af positionsindlejringen indlejrer både det oprindelige token og dets position i en sekvens.

### Multi-head selvopmærksomhed

Dernæst skal vi indfange nogle mønstre i vores sekvens. For at gøre dette bruger transformere en **selvopmærksomheds-** mekanisme, som grundlæggende er opmærksomhed anvendt på den samme sekvens som input og output. Ved at anvende selvopmærksomhed kan vi tage **konteksten** i sætningen i betragtning og se, hvilke ord der hænger sammen. For eksempel kan vi se, hvilke ord der henvises til af koreferencer, såsom *det*, og også tage konteksten i betragtning:

![I »The animal didn't cross the street because it was too tired« er opmærksomheden fra »it« stærkest på »animal«. Når »tired« ændres til »wide«, er den stærkest på »street«.](../../../../../translated_images/da/CoreferenceResolution.861924d6d384a7d6.webp)

> Billede fra [Googles blog](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

I transformere bruger vi **multi-head-opmærksomhed** for at give netværket mulighed for at indfange flere forskellige typer afhængigheder, f.eks. relationer mellem ord på lang og kort afstand, koreference kontra noget andet osv.

[TensorFlow Notebook](TransformersTF.ipynb) indeholder flere oplysninger om implementeringen af transformerlag.

### Koder-dekoder-opmærksomhed

I transformere bruges opmærksomhed to steder:

* Til at indfange mønstre i inputteksten ved hjælp af selvopmærksomhed
* Til at udføre sekvensoversættelse – det er opmærksomhedslaget mellem koderen og dekoderen.

Koder-dekoder-opmærksomhed minder meget om den opmærksomhedsmekanisme, der bruges i RNN'er, som beskrevet i begyndelsen af dette afsnit. Denne animerede illustration forklarer koder-dekoder-opmærksomhedens rolle.

![Animeret GIF, der viser, hvordan evalueringerne udføres i Transformer-modeller.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Da hver inputposition afbildes uafhængigt på hver outputposition, kan transformere paralleliseres bedre end RNN'er, hvilket gør det muligt at skabe meget større og mere udtryksfulde sprogmodeller. Hvert opmærksomhedshoved kan bruges til at lære forskellige relationer mellem ord, hvilket forbedrer efterfølgende opgaver inden for naturlig sprogbehandling.

## BERT

**BERT** (Bidirektionelle encoder-repræsentationer fra transformere) er et meget stort Transformer-netværk med flere lag, 12 lag for *BERT-base*, og 24 for *BERT-large*. Modellen fortrænes først på et stort tekstkorpus (Wikipedia + bøger) ved hjælp af uovervåget træning (med forudsigelse af maskeret ord i en sætning). Under fortræningen opnår modellen en betydelig forståelse af sproget, som derefter kan udnyttes sammen med andre datasæt ved hjælp af finjustering. Denne proces kaldes **transfer learning**.

![BERT modtager en sætning med et maskeret ord og forudsiger ordet ud fra outputtet på den maskerede position.](../../../../../translated_images/da/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Billede [kilde](http://jalammar.github.io/illustrated-bert/)

## ✍️ Øvelser: Transformere

Fortsæt din læring i følgende notebooks:

* [Transformere i PyTorch](TransformersPyTorch.ipynb)
* [Transformere i TensorFlow](TransformersTF.ipynb)

## Konklusion

I denne lektion har du lært om transformere og opmærksomhedsmekanismer, som alle er vigtige værktøjer i NLP-værktøjskassen. Der findes mange varianter af Transformer-arkitekturer, herunder BERT, DistilBERT, BigBird, GPT og flere, som kan finjusteres. [HuggingFace-pakken](https://github.com/huggingface/) stiller et repository til rådighed til træning af mange af disse arkitekturer med PyTorch. Transformers v5 understøtter ikke længere TensorFlow, så [TensorFlow-notebooken](TransformersTF.ipynb) implementerer en Transformer-blok med Keras og bruger ikke Hugging Face-modeller.

## 🚀 Udfordring

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Gennemgang og selvstudium

* [Blogindlæg](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), der forklarer den klassiske artikel [Attention is all you need](https://arxiv.org/abs/1706.03762) om transformere.
* [En serie blogindlæg](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) om transformere, der forklarer arkitekturen i detaljer.

## [Opgave](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->