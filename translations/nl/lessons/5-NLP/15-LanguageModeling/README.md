# Taalmodellering

Semantische embeddings, zoals Word2Vec en GloVe, zijn in feite een eerste stap richting **taalmodellering** - het maken van modellen die op de een of andere manier *begrijpen* (of *weergeven*) de aard van de taal.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Het belangrijkste idee achter taalmodellering is om taalmodellen op een ongesuperviseerde manier te trainen op ongelabelde datasets. Dit is belangrijk omdat er enorme hoeveelheden ongelabelde tekst beschikbaar zijn, terwijl de hoeveelheid gelabelde tekst altijd beperkt zal zijn door de inspanning die we in het labelen kunnen steken. Meestal kunnen we taalmodellen bouwen die **ontbrekende woorden voorspellen** in de tekst, omdat je eenvoudig een willekeurig woord in de tekst kunt maskeren en het als trainingsvoorbeeld kunt gebruiken.

## Embeddings trainen

In onze eerdere voorbeelden gebruikten we vooraf getrainde semantische embeddings, maar het is interessant om te zien hoe je zulke embeddings kunt trainen. Er zijn verschillende mogelijke ideeën die je kunt gebruiken:

* **N-gram** taalmodellering, waarbij we een token voorspellen door naar N voorgaande tokens te kijken (N-gram)
* **Continue zak met woorden** (CBoW), waarbij we het middelste token voorspellen $W_0$ in een tokenreeks $W_{-N}$, ..., $W_N$.
* **Skip-gram**, waarbij we een verzameling naburige tokens voorspellen {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} vanuit het middelste token $W_0$.

![afbeelding uit een artikel over het omzetten van woorden naar vectoren](../../../../../translated_images/nl/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Afbeelding uit [dit artikel](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Voorbeeldnotebooks: een CBoW-model trainen

Ga verder met leren in de volgende notebooks:

* [CBoW Word2Vec trainen met TensorFlow](CBoW-TF.ipynb)
* [CBoW Word2Vec trainen met PyTorch](CBoW-PyTorch.ipynb)

## Word2Vec en FastText trainen met Gensim

Nadat je zelf een trainingslus hebt geschreven, probeer je een bibliotheek die de lus voor je afhandelt. [Word2Vec en FastText trainen met Gensim](Embeddings-Gensim.ipynb), oorspronkelijk bijgedragen door @pravin-python, traint CBoW-, skip-gram- en FastText-embeddings op AG News. De notebook onderzoekt vergelijkbare woorden, visualiseert de vectoren, slaat ze op en laadt ze opnieuw, en vergelijkt bevroren en fijn afgestemde embeddings in een nieuwsclassifier.

Gebruik Python 3.11 of 3.12 met Gensim 4.4.0. Installeer de [vereisten](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) van deze notebook in een afzonderlijke omgeving; het bestand houdt NumPy 1.26.4 en SciPy 1.17.1 bij elkaar. Volledige CPU-uitvoeringen in Linux Docker duurden op 2026-12-12 143 seconden met Python 3.11.18 en 151 seconden met Python 3.12.16, met een limiet van vier CPU's en de standaardinstellingen voor gegevens en training. Dit zijn metingen, geen tijdslimieten; op andere machines kan het langer duren. De notebook legt uit hoe deze omgaat met artikelen zonder bekende woorden.

## Conclusie

In de vorige les hebben we gezien dat word embeddings als magie werken! Nu weten we dat het trainen van word embeddings geen erg complexe taak is, en dat we zo nodig onze eigen word embeddings voor domeinspecifieke tekst zouden moeten kunnen trainen. 

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Herhaling en zelfstudie

* [Officiële PyTorch-zelfstudie over taalmodellering](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Officiële TensorFlow-zelfstudie over het trainen van een Word2Vec-model](https://www.TensorFlow.org/tutorials/text/word2vec).
* Bekijk de [Gensim Word2Vec-documentatie](https://radimrehurek.com/gensim/models/word2vec.html) voor de trainingsparameters van de bibliotheek.

## 🚀 [Opdracht: een Skip-Gram-model trainen](lab/README.md)

In het practicum dagen we je uit om de code uit deze les aan te passen, zodat je in plaats van CBoW een skip-gram-model traint. [Lees de details](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->