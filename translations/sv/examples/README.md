# AI-exempel för nybörjare

Välkommen! Den här katalogen innehåller enkla, fristående exempel som hjälper dig att komma igång med AI och maskininlärning. Varje exempel är utformat för nybörjare, med utförliga kommentarer och stegvisa förklaringar.

## 📚 Översikt över exemplen

| Exempel | Beskrivning | Svårighetsgrad | Förkunskaper |
|---------|-------------|------------|---------------|
| [Hej AI-världen](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Ditt första AI-program – enkel mönsterigenkänning | ⭐ Nybörjare | Grunderna i Python |
| [Enkelt neuralt nätverk](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Bygg ett neuralt nätverk från grunden | ⭐⭐ Nybörjare+ | Python, grundläggande matematik |
| [Bildklassificerare](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Klassificera bilder med en förtränad modell | ⭐⭐ Nybörjare+ | Python, numpy |
| [Textsentiment](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analysera textens sentiment (positivt/negativt) | ⭐⭐ Nybörjare+ | Python |

## 🚀 Kom igång

### Förkunskaper

Se till att Python är installerat (3.8 eller senare rekommenderas). Installera de paket som behövs:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Eller använd conda-miljön från huvudkursplanen:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Köra exemplen

**För Python-skript (.py-filer):**
```bash
python 01-hello-ai-world.py
```

**För Jupyter-anteckningsböcker (.ipynb-filer):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Lärstig

Vi rekommenderar att du går igenom exemplen i ordning:

1. **Börja med "Hej AI-världen"** – Lär dig grunderna i mönsterigenkänning
2. **Bygg ett enkelt neuralt nätverk** – Förstå hur neurala nätverk fungerar
3. **Prova bildklassificeraren** – Se AI i praktiken med riktiga bilder
4. **Analysera textens sentiment** – Utforska naturlig språkbehandling

## 💡 Tips för nybörjare

- **Läs kodkommentarerna noggrant** – De förklarar vad varje rad gör
- **Experimentera!** – Prova att ändra värden och se vad som händer
- **Oroa dig inte om du inte förstår allt** – Det tar tid att lära sig
- **Ställ frågor** – Använd [diskussionsforumet](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Nästa steg

När du har gått igenom de här exemplen kan du utforska hela kursplanen:
- [Introduktion till AI](../lessons/1-Intro/README.md)
- [Neurala nätverk](../lessons/3-NeuralNetworks/README.md)
- [Datorseende](../lessons/4-ComputerVision/README.md)
- [Naturlig språkbehandling](../lessons/5-NLP/README.md)

## 🤝 Bidra

Tyckte du att exemplen var användbara? Hjälp oss att förbättra dem:
- Rapportera problem eller föreslå förbättringar
- Lägg till fler exempel för nybörjare
- Förbättra dokumentationen och kommentarerna

---

*Kom ihåg: Alla experter har en gång varit nybörjare. Lycka till med lärandet! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->