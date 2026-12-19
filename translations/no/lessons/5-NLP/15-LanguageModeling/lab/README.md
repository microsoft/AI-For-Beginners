# Tren en Skip-Gram-modell

Laboppgave fra [AI for Beginners-læreplanen](https://github.com/microsoft/ai-for-beginners).

## Oppgave

I denne labøvelsen utfordrer vi deg til å trene en Word2Vec-modell ved hjelp av Skip-Gram-teknikken. Tren et nettverk med en embedding for å forutsi nabord innenfor $N$token bredt Skip-Gram-vindu. Du kan bruke [koden fra denne leksjonen](../CBoW-TF.ipynb), og endre den litt.

## Datasettet

Du kan gjerne bruke hvilken som helst bok. Du finner mange gratis tekster på [Project Gutenberg](https://www.gutenberg.org/), for eksempel er her en direkte lenke til [Alice i Eventyrland](https://www.gutenberg.org/files/11/11-0.txt)) av Lewis Carroll. Eller du kan bruke Shakespeares skuespill, som du kan hente ved hjelp av følgende kode:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Utforsk!

Hvis du har tid og vil gå dypere inn i emnet, kan du prøve å utforske flere ting:

* Hvordan påvirker størrelsen på embedding resultatene?
* Hvordan påvirker ulike tekststiler resultatet?
* Velg flere svært forskjellige ordtyper og synonymene deres, hent vektorrepresentasjonene deres, bruk PCA til å redusere dimensjonene til 2, og plott dem i et todimensjonalt rom. Ser du noen mønstre?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->