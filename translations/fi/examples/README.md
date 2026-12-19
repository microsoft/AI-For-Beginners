# Tekoälyesimerkkejä aloittelijoille

Tervetuloa! Tämä hakemisto sisältää yksinkertaisia, itsenäisiä esimerkkejä, joiden avulla pääset alkuun tekoälyn ja koneoppimisen parissa. Jokainen esimerkki on suunniteltu aloittelijaystävälliseksi, ja niissä on yksityiskohtaisia kommentteja sekä vaiheittaisia selityksiä.

## 📚 Esimerkkejä

| Esimerkki | Kuvaus | Vaikeustaso | Esitiedot |
|---------|-------------|------------|---------------|
| [Hei tekoälymaailma](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Ensimmäinen tekoälyohjelmasi – yksinkertaista hahmontunnistusta | ⭐ Aloittelija | Pythonin perusteet |
| [Yksinkertainen neuroverkko](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Rakenna neuroverkko alusta alkaen | ⭐⭐ Aloittelija+ | Python, matematiikan perusteet |
| [Kuvantunnistin](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Luokittele kuvia esikoulutetulla mallilla | ⭐⭐ Aloittelija+ | Python, numpy |
| [Tekstin sävy](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analysoi tekstin sävyä (positiivinen/negatiivinen) | ⭐⭐ Aloittelija+ | Python |

## 🚀 Näin pääset alkuun

### Esitiedot

Varmista, että Python on asennettu ((suositellaan versiota 3.8 tai uudempaa)). Asenna tarvittavat paketit:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Tai käytä pääopintokokonaisuuden conda-ympäristöä:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Esimerkkien suorittaminen

**Python-komentosarjoille (.py-tiedostot):**
```bash
python 01-hello-ai-world.py
```

**Jupyter-muistikirjoille (.ipynb-tiedostot):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Oppimispolku

Suosittelemme käymään esimerkit läpi järjestyksessä:

1. **Aloita esimerkillä "Hei tekoälymaailma"** – Opi hahmontunnistuksen perusteet
2. **Rakenna yksinkertainen neuroverkko** – Ymmärrä, miten neuroverkot toimivat
3. **Kokeile kuvantunnistinta** – Näe tekoäly toiminnassa oikeiden kuvien avulla
4. **Analysoi tekstin sävyä** – Tutustu luonnollisen kielen käsittelyyn

## 💡 Vinkkejä aloittelijoille

- **Lue koodikommentit huolellisesti** – Niissä selitetään, mitä kukin rivi tekee
- **Kokeile rohkeasti!** – Muuta arvoja ja katso, mitä tapahtuu
- **Älä huoli, vaikka et ymmärtäisi kaikkea** – Oppiminen vie aikaa
- **Esitä kysymyksiä** – Käytä [keskustelupalstaa](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Seuraavat vaiheet

Kun olet käynyt nämä esimerkit läpi, tutustu koko opintokokonaisuuteen:
- [Johdanto tekoälyyn](../lessons/1-Intro/README.md)
- [Neuroverkot](../lessons/3-NeuralNetworks/README.md)
- [Konenäkö](../lessons/4-ComputerVision/README.md)
- [Luonnollisen kielen käsittely](../lessons/5-NLP/README.md)

## 🤝 Osallistuminen

Oliko näistä esimerkeistä hyötyä? Auta meitä parantamaan niitä:
- Ilmoita ongelmista tai ehdota parannuksia
- Lisää esimerkkejä aloittelijoille
- Paranna dokumentaatiota ja kommentteja

---

*Muista: jokainen asiantuntija on joskus ollut aloittelija. Hauskoja oppimishetkiä! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->