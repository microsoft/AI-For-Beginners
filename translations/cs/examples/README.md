# Příklady AI pro začátečníky

Vítejte! Tento adresář obsahuje jednoduché samostatné příklady, které vám pomohou začít s umělou inteligencí a strojovým učením. Každý příklad je přizpůsoben začátečníkům a obsahuje podrobné komentáře a vysvětlení krok za krokem.

## 📚 Přehled příkladů

| Příklad | Popis | Obtížnost | Předpoklady |
|---------|-------------|------------|---------------|
| [Ahoj, světe AI](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Váš první program s AI – jednoduché rozpoznávání vzorů | ⭐ Začátečník | Základy Pythonu |
| [Jednoduchá neuronová síť](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Vytvořte neuronovou síť od základu | ⭐⭐ Začátečník+ | Python, základy matematiky |
| [Klasifikátor obrázků](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Klasifikujte obrázky pomocí předtrénovaného modelu | ⭐⭐ Začátečník+ | Python, numpy |
| [Sentiment textu](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analyzujte sentiment textu (pozitivní/negativní) | ⭐⭐ Začátečník+ | Python |

## 🚀 Začínáme

### Předpoklady

Ujistěte se, že máte nainstalovaný Python (doporučujeme verzi 3.8 nebo novější). Nainstalujte požadované balíčky:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Nebo použijte prostředí conda z hlavního kurikula:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Spouštění příkladů

**Pro skripty Pythonu (soubory .py):**
```bash
python 01-hello-ai-world.py
```

**Pro notebooky Jupyter (soubory .ipynb):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Studijní cesta

Doporučujeme procházet příklady v tomto pořadí:

1. **Začněte s "Ahoj, světe AI"** – Naučte se základy rozpoznávání vzorů
2. **Vytvořte jednoduchou neuronovou síť** – Pochopte, jak fungují neuronové sítě
3. **Vyzkoušejte klasifikátor obrázků** – Podívejte se, jak AI pracuje se skutečnými obrázky
4. **Analyzujte sentiment textu** – Prozkoumejte zpracování přirozeného jazyka

## 💡 Tipy pro začátečníky

- **Pečlivě čtěte komentáře v kódu** – Vysvětlují, co dělá každý řádek
- **Experimentujte!** – Zkuste měnit hodnoty a sledujte, co se stane
- **Nedělejte si starosti, pokud všemu nerozumíte** – Učení vyžaduje čas
- **Ptejte se** – Použijte [diskuzní fórum](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Další kroky

Po dokončení těchto příkladů prozkoumejte celé kurikulum:
- [Úvod do AI](../lessons/1-Intro/README.md)
- [Neuronové sítě](../lessons/3-NeuralNetworks/README.md)
- [Počítačové vidění](../lessons/4-ComputerVision/README.md)
- [Zpracování přirozeného jazyka](../lessons/5-NLP/README.md)

## 🤝 Přispívání

Byly pro vás tyto příklady užitečné? Pomozte nám je vylepšit:
- Nahlašte problémy nebo navrhněte vylepšení
- Přidejte další příklady pro začátečníky
- Vylepšete dokumentaci a komentáře

---

*Nezapomeňte: Každý odborník byl kdysi začátečníkem. Ať vás učení baví! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->