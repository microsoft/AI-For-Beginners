# Tehisintellekti näited algajatele

Tere tulemast! See kataloog sisaldab lihtsaid, iseseisvaid näiteid, mis aitavad sul tehisintellekti ja masinõppega tutvust teha. Iga näide on loodud algajasõbralikuks, sisaldades põhjalikke kommentaare ja samm-sammulisi selgitusi.

## 📚 Näidete ülevaade

| Näide | Kirjeldus | Raskusaste | Eelteadmised |
|---------|-------------|------------|---------------|
| [Tere, tehisintellekti maailm](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Sinu esimene tehisintellekti programm – lihtne mustrite tuvastamine | ⭐ Algaja | Pythoni põhialused |
| [Lihtne närvivõrk](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Loo närvivõrk algusest peale | ⭐⭐ Algaja+ | Python, matemaatika põhialused |
| [Pildiklassifikaator](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Liigita pilte eeltreenitud mudeli abil | ⭐⭐ Algaja+ | Python, numpy |
| [Teksti sentiment](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analüüsi teksti sentimenti (positiivne/negatiivne) | ⭐⭐ Algaja+ | Python |

## 🚀 Alustamine

### Eelteadmised

Veendu, et Python oleks installitud (Soovitatav on versioon 3.8 või uuem). Paigalda vajalikud paketid:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Või kasuta põhikursuse conda-keskkonda:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Näidete käivitamine

**Pythoni skriptide jaoks (.py-failid):**
```bash
python 01-hello-ai-world.py
```

**Jupyteri märkmike jaoks (.ipynb-failid):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Õpiteekond

Soovitame läbida näited järjekorras:

1. **Alusta „Hello AI World"** – Õpi mustrite tuvastamise põhialuseid
2. **Loo lihtne närvivõrk** – Saa aru, kuidas närvivõrgud töötavad
3. **Proovi pildiklassifikaatorit** – Vaata, kuidas tehisintellekt päris piltidega toimib
4. **Analüüsi teksti sentimenti** – Tutvu loomuliku keele töötlusega

## 💡 Näpunäited algajatele

- **Loe koodikommentaare hoolikalt** – Need selgitavad iga rea eesmärki
- **Katseta!** – Proovi väärtusi muuta ja vaata, mis juhtub
- **Ära muretse, kui sa kõigest aru ei saa** – Õppimine võtab aega
- **Esita küsimusi** – Kasuta [arutelulauda](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Järgmised sammud

Pärast nende näidete läbimist tutvu kogu õppekavaga:
- [Sissejuhatus tehisintellekti](../lessons/1-Intro/README.md)
- [Närvivõrgud](../lessons/3-NeuralNetworks/README.md)
- [Arvutinägemine](../lessons/4-ComputerVision/README.md)
- [Loomuliku keele töötlus](../lessons/5-NLP/README.md)

## 🤝 Kaasa aitamine

Leidsid neist näidetest abi? Aita meil neid täiustada:
- Teata probleemidest või paku parandusi
- Lisa algajatele rohkem näiteid
- Täienda dokumentatsiooni ja kommentaare

---

*Pea meeles: iga ekspert oli kunagi algaja. Head õppimist! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->