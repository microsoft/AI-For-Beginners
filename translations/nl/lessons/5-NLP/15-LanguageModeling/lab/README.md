# Het Skip-Gram-model trainen

Labopdracht uit het [AI-curriculum voor beginners](https://github.com/microsoft/ai-for-beginners).

## Opdracht

In dit practicum dagen we je uit om een Word2Vec-model te trainen met de Skip-Gram-techniek. Train een netwerk met embeddings om naburige woorden te voorspellen binnen een venster van $N$-tokens breed met de Skip-Gram-techniek. Je kunt de [code uit deze les](../CBoW-TF.ipynb), en die enigszins aanpassen.

## De dataset

Je kunt elk boek gebruiken. Je vindt veel gratis teksten op [Project Gutenberg](https://www.gutenberg.org/), bijvoorbeeld via deze directe link naar [Alice in Wonderland](https://www.gutenberg.org/files/11/11-0.txt)) van Lewis Carroll. Je kunt ook de toneelstukken van Shakespeare gebruiken, die je met de volgende code kunt ophalen:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Verder verkennen!

Als je tijd hebt en je verder in het onderwerp wilt verdiepen, probeer dan een paar dingen te onderzoeken:

* Welke invloed heeft de grootte van de embedding op de resultaten?
* Welke invloed hebben verschillende tekststijlen op het resultaat?
* Kies verschillende, sterk uiteenlopende soorten woorden en hun synoniemen, verkrijg hun vectorrepresentaties, gebruik PCA om het aantal dimensies terug te brengen tot 2 en plot ze in een 2D-ruimte. Zie je patronen?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->