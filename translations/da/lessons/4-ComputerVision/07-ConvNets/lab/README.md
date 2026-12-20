# Klassificering af kæledyrsansigter

Laboratorieopgave fra [AI for Beginners-læseplanen](https://github.com/microsoft/ai-for-beginners).

## Opgave

Forestil dig, at du skal udvikle en applikation til et dyreinternat, som kan katalogisere alle kæledyrene. En af de gode funktioner i en sådan applikation ville være automatisk at finde racen ud fra et fotografi. Det kan man gøre effektivt ved hjælp af neurale netværk.

Du skal træne et konvolutionsneuralt netværk til at klassificere forskellige racer af katte og hunde ved hjælp af **Pet Faces** datasættet.

## Datasættet

Vi bruger [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), som indeholder billeder af 37 forskellige racer af hunde og katte.

![Datasættet, vi skal arbejde med](../../../../../../translated_images/da/data.50b2a9d5484bdbf0.webp)

Brug dette kodestykke til at downloade datasættet:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Bemærk:** Billederne i Oxford-IIIT Pet Dataset er organiseret efter filnavn (f.eks. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Notesbogen indeholder kode, der organiserer billederne i racespecifikke undermapper, så de er nemmere at klassificere.

## Kom i gang med notesbogen

Start laboratorieøvelsen ved at åbne [PetFaces.ipynb](PetFaces.ipynb)

## Opsummering

Du har løst et forholdsvis komplekst problem med billedklassificering helt fra bunden! Der var ret mange klasser, og alligevel kunne du opnå en rimelig nøjagtighed! Det giver også mening at måle top-k-nøjagtighed, fordi nogle af klasserne er lette at forveksle, når de ikke er tydeligt forskellige selv for mennesker.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->