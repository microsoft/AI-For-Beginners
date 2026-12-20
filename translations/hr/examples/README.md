# Primjeri umjetne inteligencije za početnike

Dobro došli! Ovaj direktorij sadrži jednostavne, samostalne primjere koji će vam pomoći da započnete s umjetnom inteligencijom i strojnim učenjem. Svaki je primjer prilagođen početnicima te uključuje detaljne komentare i objašnjenja korak po korak.

## 📚 Pregled primjera

| Primjer | Opis | Težina | Preduvjeti |
|---------|-------------|------------|---------------|
| [Pozdrav, AI svijete](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Vaš prvi program umjetne inteligencije – jednostavno prepoznavanje uzoraka | ⭐ Početnik | Osnove Pythona |
| [Jednostavna neuronska mreža](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Izradite neuronsku mrežu od nule | ⭐⭐ Početnik+ | Python, osnovna matematika |
| [Klasifikator slika](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Klasificirajte slike unaprijed treniranim modelom | ⭐⭐ Početnik+ | Python, numpy |
| [Sentiment teksta](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analizirajte sentiment teksta (pozitivan/negativan) | ⭐⭐ Početnik+ | Python |

## 🚀 Početak rada

### Preduvjeti

Provjerite je li Python instaliran (preporučuje se verzija 3.8 ili novija). Instalirajte potrebne pakete:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Ili upotrijebite conda okruženje iz glavnog kurikuluma:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Pokretanje primjera

**Za Python skripte (.py datoteke):**
```bash
python 01-hello-ai-world.py
```

**Za Jupyter bilježnice (.ipynb datoteke):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Plan učenja

Preporučujemo da primjere prolazite redom:

1. **Započnite s "Pozdrav, AI svijete"** - Naučite osnove prepoznavanja uzoraka
2. **Izradite jednostavnu neuronsku mrežu** - Shvatite kako neuronske mreže funkcioniraju
3. **Isprobajte klasifikator slika** - Pogledajte umjetnu inteligenciju na djelu uz stvarne slike
4. **Analizirajte sentiment teksta** - Istražite obradu prirodnog jezika

## 💡 Savjeti za početnike

- **Pažljivo pročitajte komentare u kodu** - Objašnjavaju što radi svaki redak
- **Eksperimentirajte!** - Pokušajte mijenjati vrijednosti i promatrajte što će se dogoditi
- **Ne brinite ako ne razumijete sve** - Za učenje je potrebno vrijeme
- **Postavljajte pitanja** - Upotrijebite [forum za raspravu](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Sljedeći koraci

Nakon što prođete ove primjere, istražite cijeli kurikulum:
- [Uvod u umjetnu inteligenciju](../lessons/1-Intro/README.md)
- [Neuronske mreže](../lessons/3-NeuralNetworks/README.md)
- [Računalni vid](../lessons/4-ComputerVision/README.md)
- [Obrada prirodnog jezika](../lessons/5-NLP/README.md)

## 🤝 Doprinos

Jesu li vam ovi primjeri bili korisni? Pomozite nam da ih poboljšamo:
- Prijavite probleme ili predložite poboljšanja
- Dodajte još primjera za početnike
- Poboljšajte dokumentaciju i komentare

---

*Zapamtite: svaki stručnjak nekoć je bio početnik. Sretno u učenju! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->