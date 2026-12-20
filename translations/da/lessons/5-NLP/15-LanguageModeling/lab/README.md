# Træn en Skip-Gram-model

Laboratorieopgave fra [AI for Beginners-læseplanen](https://github.com/microsoft/ai-for-beginners).

## Opgave

I denne øvelse skal du træne en Word2Vec-model ved hjælp af Skip-Gram-teknikken. Træn et netværk med en indlejring til at forudsige nabord inden for et $N$-tokenbredt Skip-Gram-vindue. Du kan bruge [koden fra denne lektion](../CBoW-TF.ipynb), og tilpasse den en smule.

## Datasættet

Du kan bruge en hvilken som helst bog. Du kan finde masser af gratis tekster på [Project Gutenberg](https://www.gutenberg.org/), for eksempel er her et direkte link til [Alice's Adventures in Wonderland](https://www.gutenberg.org/files/11/11-0.txt)) af Lewis Carroll. Eller du kan bruge Shakespeares skuespil, som du kan hente med følgende kode:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Udforsk!

Hvis du har tid og gerne vil gå mere i dybden med emnet, kan du prøve at undersøge flere ting:

* Hvordan påvirker indlejringens størrelse resultaterne?
* Hvordan påvirker forskellige tekststile resultatet?
* Vælg flere meget forskellige ordtyper og deres synonymer, find deres vektorrepræsentationer, brug PCA til at reducere dimensionerne til 2, og afbild dem i et 2D-rum. Kan du se nogle mønstre?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->