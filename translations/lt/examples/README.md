# DI pavyzdžiai pradedantiesiems

Sveiki! Šiame kataloge rasite paprastų, savarankiškų pavyzdžių, kurie padės pradėti mokytis apie DI ir mašininį mokymąsi. Kiekvienas pavyzdys pritaikytas pradedantiesiems: jame rasite išsamius komentarus ir nuoseklius paaiškinimus.

## 📚 Pavyzdžių apžvalga

| Pavyzdys | Aprašymas | Sudėtingumas | Būtinos žinios |
|---------|-------------|------------|---------------|
| [Sveikas, DI pasauli](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Pirmoji jūsų DI programa – paprastas šablonų atpažinimas | ⭐ Pradedantiesiems | Python pagrindai |
| [Paprastas neuroninis tinklas](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Sukurkite neuroninį tinklą nuo nulio | ⭐⭐ Pradedantiesiems+ | Python, matematikos pagrindai |
| [Vaizdų klasifikatorius](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Klasifikuokite vaizdus naudodami iš anksto parengtą modelį | ⭐⭐ Pradedantiesiems+ | Python, numpy |
| [Teksto nuotaikos analizė](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analizuokite teksto nuotaiką (teigiama/neigiama) | ⭐⭐ Pradedantiesiems+ | Python |

## 🚀 Pradžia

### Būtinos žinios

Įsitikinkite, kad įdiegėte Python (Rekomenduojama 3.8 ar naujesnė versija). Įdiekite reikiamus paketus:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Arba naudokite conda aplinką iš pagrindinės mokymo programos:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Pavyzdžių paleidimas

**Python scenarijams (.py failai):**
```bash
python 01-hello-ai-world.py
```

**Jupyter užrašinėms (.ipynb failai):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Mokymosi kelias

Rekomenduojame pavyzdžius nagrinėti eilės tvarka:

1. **Pradėkite nuo „Sveikas, DI pasauli"** - Išmokite šablonų atpažinimo pagrindų
2. **Sukurkite paprastą neuroninį tinklą** - Supraskite, kaip veikia neuroniniai tinklai
3. **Išbandykite vaizdų klasifikatorių** - Pamatykite, kaip DI veikia su tikrais vaizdais
4. **Analizuokite teksto nuotaiką** - Susipažinkite su natūralios kalbos apdorojimu

## 💡 Patarimai pradedantiesiems

- **Atidžiai skaitykite kodo komentarus** - Juose paaiškinama, ką daro kiekviena eilutė
- **Eksperimentuokite!** - Pabandykite pakeisti reikšmes ir pažiūrėkite, kas nutiks
- **Nesijaudinkite, jei nesuprantate visko** - Mokymuisi reikia laiko
- **Užduokite klausimų** - Naudokitės [diskusijų forumu](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Tolesni žingsniai

Išnagrinėję šiuos pavyzdžius, susipažinkite su visa mokymo programa:
- [Įvadas į DI](../lessons/1-Intro/README.md)
- [Neuroniniai tinklai](../lessons/3-NeuralNetworks/README.md)
- [Kompiuterinė rega](../lessons/4-ComputerVision/README.md)
- [Natūralios kalbos apdorojimas](../lessons/5-NLP/README.md)

## 🤝 Prisidėjimas

Ar šie pavyzdžiai jums buvo naudingi? Padėkite mums juos tobulinti:
- Praneškite apie problemas arba pasiūlykite patobulinimų
- Pridėkite daugiau pavyzdžių pradedantiesiems
- Tobulinkite dokumentaciją ir komentarus

---

*Atminkite: kiekvienas ekspertas kadaise buvo pradedantysis. Sėkmingo mokymosi! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->