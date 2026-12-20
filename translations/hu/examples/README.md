# Kezdőbarát MI-példák

Üdvözlünk! Ez a könyvtár egyszerű, önálló példákat tartalmaz, amelyek segítenek elkezdeni az MI és a gépi tanulás használatát. Minden példa kezdők számára is könnyen követhető, részletes megjegyzésekkel és lépésről lépésre haladó magyarázatokkal.

## 📚 Példák áttekintése

| Példa | Leírás | Nehézségi szint | Előfeltételek |
|---------|-------------|------------|---------------|
| [Helló, MI-világ](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Az első MI-programod – egyszerű mintafelismerés | ⭐ Kezdő | Python-alapok |
| [Egyszerű neurális hálózat](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Neurális hálózat készítése az alapoktól | ⭐⭐ Kezdő+ | Python, alapvető matematika |
| [Képosztályozó](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Képek osztályozása előre betanított modellel | ⭐⭐ Kezdő+ | Python, numpy |
| [Szövegek hangulatelemzése](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Szövegek hangulatának elemzése (pozitív/negatív) | ⭐⭐ Kezdő+ | Python |

## 🚀 Első lépések

### Előfeltételek

Győződj meg róla, hogy telepítve van a Python (A 3.8-as vagy újabb verzió ajánlott). Telepítsd a szükséges csomagokat:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Vagy használd a tananyag fő részében található conda-környezetet:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### A példák futtatása

**Python-szkriptek esetén (.py fájlok):**
```bash
python 01-hello-ai-world.py
```

**Jupyter-jegyzetfüzetek esetén (.ipynb fájlok):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Tanulási útvonal

Javasoljuk, hogy a példákat sorrendben vedd végig:

1. **Kezdd ezzel: „Helló, MI-világ"** - Ismerd meg a mintafelismerés alapjait
2. **Készíts egy egyszerű neurális hálózatot** - Értsd meg, hogyan működnek a neurális hálózatok
3. **Próbáld ki a képosztályozót** - Lásd működés közben az MI-t valódi képekkel
4. **Elemezd a szövegek hangulatát** - Fedezd fel a természetesnyelv-feldolgozást

## 💡 Tippek kezdőknek

- **Olvasd el figyelmesen a kódban található megjegyzéseket** - Ezek elmagyarázzák az egyes sorok működését
- **Kísérletezz!** - Próbálj meg változtatni az értékeken, és figyeld meg, mi történik
- **Ne aggódj, ha nem értesz meg mindent** - A tanuláshoz idő kell
- **Tegyél fel kérdéseket** - Használd a [vitafórumot](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Következő lépések

A példák elvégzése után fedezd fel a teljes tananyagot:
- [Bevezetés a mesterséges intelligenciába](../lessons/1-Intro/README.md)
- [Neurális hálózatok](../lessons/3-NeuralNetworks/README.md)
- [Számítógépes látás](../lessons/4-ComputerVision/README.md)
- [Természetesnyelv-feldolgozás](../lessons/5-NLP/README.md)

## 🤝 Közreműködés

Hasznosnak találtad ezeket a példákat? Segíts a fejlesztésükben:
- Jelents hibákat vagy javasolj fejlesztéseket
- Adj hozzá további, kezdőknek szóló példákat
- Javítsd a dokumentációt és a megjegyzéseket

---

*Ne feledd: minden szakértő volt egyszer kezdő. Jó tanulást!! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->