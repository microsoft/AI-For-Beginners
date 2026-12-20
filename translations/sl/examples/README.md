# Primeri umetne inteligence za začetnike

Dobrodošli! Ta imenik vsebuje preproste, samostojne primere, ki vam bodo pomagali začeti z umetno inteligenco in strojnim učenjem. Vsak primer je zasnovan za začetnike, vključuje podrobne komentarje in pojasnila po korakih.

## 📚 Pregled primerov

| Primer | Opis | Zahtevnost | Predpogoji |
|---------|-------------|------------|---------------|
| [Pozdrav, svet umetne inteligence](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Vaš prvi program umetne inteligence – prepoznavanje preprostih vzorcev | ⭐ Začetna | Osnove Pythona |
| [Preprosta nevronska mreža](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Ustvarite nevronsko mrežo od začetka | ⭐⭐ Začetna+ | Python, osnove matematike |
| [Klasifikator slik](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Klasificirajte slike z vnaprej naučenim modelom | ⭐⭐ Začetna+ | Python, numpy |
| [Sentiment besedila](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analizirajte sentiment besedila (pozitiven/negativen) | ⭐⭐ Začetna+ | Python |

## 🚀 Začetek

### Predpogoji

Prepričajte se, da imate nameščen Python (priporočamo različico 3.8 ali novejšo). Namestite zahtevane pakete:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Lahko pa uporabite okolje conda iz glavnega učnega programa:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Zagon primerov

**Za skripte Python (datoteke .py):**
```bash
python 01-hello-ai-world.py
```

**Za zvezke Jupyter (datoteke .ipynb):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Učna pot

Priporočamo, da primere obravnavate po vrsti:

1. **Začnite z "Pozdrav, svet umetne inteligence"** – Naučite se osnov prepoznavanja vzorcev
2. **Ustvarite preprosto nevronsko mrežo** – Spoznajte delovanje nevronskih mrež
3. **Preizkusite klasifikator slik** – Oglejte si umetno inteligenco v praksi s pravimi slikami
4. **Analizirajte sentiment besedila** – Raziščite obdelavo naravnega jezika

## 💡 Nasveti za začetnike

- **Pozorno preberite komentarje v kodi** – Pojasnjujejo, kaj počne vsaka vrstica
- **Eksperimentirajte!** – Poskusite spremeniti vrednosti in opazujte, kaj se zgodi
- **Ne skrbite, če ne razumete vsega** – Učenje zahteva čas
- **Postavljajte vprašanja** – Uporabite [forum za razprave](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Naslednji koraki

Ko končate te primere, raziščite celoten učni program:
- [Uvod v umetno inteligenco](../lessons/1-Intro/README.md)
- [Nevronske mreže](../lessons/3-NeuralNetworks/README.md)
- [Računalniški vid](../lessons/4-ComputerVision/README.md)
- [Obdelava naravnega jezika](../lessons/5-NLP/README.md)

## 🤝 Prispevanje

So vam bili ti primeri v pomoč? Pomagajte nam jih izboljšati:
- Prijavite težave ali predlagajte izboljšave
- Dodajte več primerov za začetnike
- Izboljšajte dokumentacijo in komentarje

---

*Ne pozabite: vsak strokovnjak je bil nekoč začetnik. Veselo učenje! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->