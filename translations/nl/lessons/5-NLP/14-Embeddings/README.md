# Inbeddingen

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Bij het trainen van classifiers op basis van BoW of TF/-IDF werkten we met hoogdimensionale bag-of-wordsvectoren met lengte `vocab_size`, en zetten we positionele representatievectoren met een lage dimensionaliteit expliciet om in schaarse one-hotrepresentaties. Deze one-hotrepresentatie is echter niet geheugenefficiënt. Bovendien wordt elk woord onafhankelijk van de andere woorden behandeld; one-hotgecodeerde vectoren geven dus geen semantische overeenkomst tussen woorden weer.

Het idee van **inbedding** is om woorden weer te geven met dichte vectoren met een lagere dimensionaliteit, die op de een of andere manier de semantische betekenis van een woord weerspiegelen. Later bespreken we hoe je betekenisvolle woordinbeddingen kunt maken, maar laten we inbeddingen voorlopig beschouwen als een manier om de dimensionaliteit van een woordvector te verlagen.

De inbeddingslaag neemt dus een woord als invoer en produceert een uitvoervector met een opgegeven `embedding_size`. In zekere zin lijkt die sterk op een `Linear` laag, maar in plaats van een one-hotgecodeerde vector als invoer te nemen, kan deze een woordnummer als invoer gebruiken. Zo hoeven we geen grote one-hotgecodeerde vectoren te maken.

Door een inbeddingslaag als eerste laag in ons classificatienetwerk te gebruiken, kunnen we overschakelen van een bag-of-wordsmodel naar een **inbeddingszakmodel** , waarbij we eerst elk woord in onze tekst omzetten in de bijbehorende inbedding en vervolgens een aggregatiefunctie toepassen op al die inbeddingen, zoals `sum`, `average` of `max`.  

![Afbeelding van een classifier met inbeddingen voor vijf sequentiewoorden.](../../../../../translated_images/nl/embedding-classifier-example.b77f021a7ee67eee.webp)

> Afbeelding van de auteur

## ✍️ Oefeningen: inbeddingen

Ga verder met leren in de volgende notebooks:
* [Inbeddingen met PyTorch](EmbeddingsPyTorch.ipynb)
* [Inbeddingen met TensorFlow](EmbeddingsTF.ipynb)

## Semantische inbeddingen: Word2Vec

De inbeddingslaag leerde woorden weliswaar om te zetten in vectorrepresentaties, maar deze representatie had niet noodzakelijkerwijs veel semantische betekenis. Het zou mooi zijn om een vectorrepresentatie te leren waarbij soortgelijke woorden of synoniemen vectoren opleveren die dicht bij elkaar liggen volgens een bepaalde vectormaatstaf (bijv. de Euclidische afstand).

Daarvoor moeten we ons inbeddingsmodel op een specifieke manier vooraf trainen met een grote verzameling tekst. Een manier om semantische inbeddingen te trainen heet [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Deze is gebaseerd op twee hoofdarchitecturen die worden gebruikt om een gedistribueerde representatie van woorden te maken:

 - **Continu bag-of-words** (CBoW) — in deze architectuur trainen we het model om een woord te voorspellen op basis van de omringende context. Gegeven de n-gram $(W_{-2},W_{-1},W_0,W_1,W_2)$, is het doel van het model om te voorspellen $W_0$ uit $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** keert de CBoW-taak om: het gebruikt het huidige woord om woorden in de omringende context te voorspellen.

CBoW is sneller, terwijl skip-gram langzamer is, maar infrequente woorden beter weergeeft.

![Afbeelding met zowel de CBoW- als de Skip-Gram-algoritmen om woorden om te zetten in vectoren.](../../../../../translated_images/nl/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Afbeelding uit [dit artikel](https://arxiv.org/pdf/1301.3781.pdf)

Vooraf getrainde Word2Vec-inbeddingen (en ook andere vergelijkbare modellen, zoals GloVe,) kunnen ook worden gebruikt in plaats van een inbeddingslaag in neurale netwerken. We moeten echter rekening houden met woordenschatten, omdat de woordenschat die wordt gebruikt om Word2Vec/en GloVe vooraf te trainen waarschijnlijk verschilt van de woordenschat in ons tekstcorpus. Bekijk de bovenstaande notebooks om te zien hoe dit probleem kan worden opgelost.

## Contextuele inbeddingen

Een belangrijke beperking van traditionele vooraf getrainde inbeddingsrepresentaties, zoals Word2Vec, is het probleem van woordbetekenissen onderscheiden. Vooraf getrainde inbeddingen kunnen weliswaar een deel van de betekenis van woorden in context vastleggen, maar elke mogelijke betekenis van een woord wordt in dezelfde inbedding gecodeerd. Dit kan problemen veroorzaken in vervolgmodellen, omdat veel woorden, zoals het woord 'play', afhankelijk van de context waarin ze worden gebruikt verschillende betekenissen hebben.

Het woord 'play' heeft bijvoorbeeld een heel andere betekenis in deze twee zinnen:

- Ik ging naar een **toneelstuk** in het theater.
- John wil **spelen** met zijn vrienden.

De bovenstaande vooraf getrainde inbeddingen geven beide betekenissen van het woord 'play' weer in dezelfde inbedding. Om deze beperking te overwinnen, moeten we inbeddingen maken op basis van het **taalmodel**, dat is getraind op een groot tekstcorpus en *weet* hoe woorden in verschillende contexten kunnen worden gecombineerd. Een bespreking van contextuele inbeddingen valt buiten het bestek van deze tutorial, maar we komen erop terug wanneer we later in de cursus taalmodellen behandelen.

## Conclusie

In deze les heb je ontdekt hoe je inbeddingslagen kunt maken en gebruiken in TensorFlow en PyTorch om de semantische betekenissen van woorden beter weer te geven.

## 🚀 Uitdaging

Word2Vec is gebruikt voor enkele interessante toepassingen, waaronder het genereren van songteksten en poëzie. Bekijk [dit artikel](https://www.politetype.com/blog/word2vec-color-poems) waarin wordt uitgelegd hoe de auteur Word2Vec heeft gebruikt om poëzie te genereren. Bekijk ook [deze video van Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) om een andere uitleg van deze techniek te ontdekken. Probeer deze technieken vervolgens toe te passen op je eigen tekstcorpus, bijvoorbeeld afkomstig van Kaggle.

## Extra (optioneel): vergelijk inbeddingen op je eigen computer

Wil je een modern inbeddingsmodel vergelijken met een gewone bag-of-wordsrepresentatie? Probeer dan het optionele [Inbeddingen vergelijken met een lokaal model](../../X-Extras/X4-Embeddings/README.md) lab. Het voert een klein model uit met Foundry Local op je eigen computer, vereist geen account of sleutel en downloadt ongeveer 495 MB, maar alleen als je daarmee instemt. Niets anders in de cursus is hiervan afhankelijk.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Herhalen en zelfstudie

Lees dit artikel over Word2Vec: [Efficiënte schatting van woordrepresentaties in de vectorruimte](https://arxiv.org/pdf/1301.3781.pdf)

## [Opdracht: notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->