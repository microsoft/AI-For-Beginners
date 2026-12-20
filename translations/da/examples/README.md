# Begyndervenlige AI-eksempler

Velkommen! Denne mappe indeholder enkle, selvstændige eksempler, der hjælper dig i gang med AI og maskinlæring. Hvert eksempel er lavet, så det er nemt for begyndere at følge med, med detaljerede kommentarer og trinvis forklaring.

## 📚 Oversigt over eksempler

| Eksempel | Beskrivelse | Sværhedsgrad | Forudsætninger |
|---------|-------------|------------|---------------|
| [Hej AI-verden](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Dit første AI-program – simpel mønstergenkendelse | ⭐ Begynder | Grundlæggende Python |
| [Simpelt neuralt netværk](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Byg et neuralt netværk fra bunden | ⭐⭐ Begynder+ | Python, grundlæggende matematik |
| [Billedklassifikator](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Klassificér billeder med en forudtrænet model | ⭐⭐ Begynder+ | Python, numpy |
| [Tekststemning](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analysér tekstens stemning (positiv/negativ) | ⭐⭐ Begynder+ | Python |

## 🚀 Kom godt i gang

### Forudsætninger

Sørg for, at Python er installeret (3.8 eller nyere anbefales). Installér de nødvendige pakker:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Eller brug conda-miljøet fra hovedpensummet:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Kørsel af eksemplerne

**Til Python-scripts (.py-filer):**
```bash
python 01-hello-ai-world.py
```

**Til Jupyter-notesbøger (.ipynb-filer):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Læringsforløb

Vi anbefaler, at du følger eksemplerne i denne rækkefølge:

1. **Begynd med "Hej AI-verden"** - Lær det grundlæggende om mønstergenkendelse
2. **Byg et simpelt neuralt netværk** - Forstå, hvordan neurale netværk fungerer
3. **Prøv billedklassifikatoren** - Se AI i aktion med rigtige billeder
4. **Analysér tekstens stemning** - Udforsk behandling af naturligt sprog

## 💡 Tips til begyndere

- **Læs kommentarerne i koden grundigt** - De forklarer, hvad hver linje gør
- **Eksperimentér!** - Prøv at ændre værdierne, og se, hvad der sker
- **Du behøver ikke bekymre dig om at forstå det hele** - Det tager tid at lære
- **Stil spørgsmål** - Brug [diskussionsforummet](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Næste trin

Når du har gennemført disse eksempler, kan du udforske hele pensummet:
- [Introduktion til AI](../lessons/1-Intro/README.md)
- [Neurale netværk](../lessons/3-NeuralNetworks/README.md)
- [Computersyn](../lessons/4-ComputerVision/README.md)
- [Behandling af naturligt sprog](../lessons/5-NLP/README.md)

## 🤝 Bidrag

Har du haft glæde af disse eksempler? Hjælp os med at forbedre dem:
- Indberet problemer, eller foreslå forbedringer
- Tilføj flere eksempler for begyndere
- Forbedr dokumentationen og kommentarerne

---

*Husk: Alle eksperter har engang været begyndere. God fornøjelse med læringen! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->