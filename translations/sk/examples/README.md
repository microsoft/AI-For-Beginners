# Príklady AI pre začiatočníkov

Vitajte! Tento adresár obsahuje jednoduché samostatné príklady, ktoré vám pomôžu začať s umelou inteligenciou a strojovým učením. Každý príklad je navrhnutý tak, aby bol vhodný pre začiatočníkov, a obsahuje podrobné komentáre a vysvetlenia krok za krokom.

## 📚 Prehľad príkladov

| Príklad | Opis | Obtiažnosť | Predpoklady |
|---------|-------------|------------|---------------|
| [Ahoj, svet AI](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Váš prvý program AI – jednoduché rozpoznávanie vzorov | ⭐ Začiatočník | Základy Pythonu |
| [Jednoduchá neurónová sieť](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Vytvorte neurónovú sieť od základov | ⭐⭐ Mierne pokročilý začiatočník | Python, základy matematiky |
| [Klasifikátor obrázkov](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Klasifikujte obrázky pomocou predtrénovaného modelu | ⭐⭐ Mierne pokročilý začiatočník | Python, numpy |
| [Sentiment textu](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analyzujte sentiment textu (pozitívny/negatívny) | ⭐⭐ Mierne pokročilý začiatočník | Python |

## 🚀 Začíname

### Predpoklady

Uistite sa, že máte nainštalovaný Python (odporúča sa verzia 3.8 alebo vyššia). Nainštalujte požadované balíky:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Alebo použite prostredie conda z hlavného učebného plánu:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Spustenie príkladov

**Pre skripty Pythonu (súbory .py):**
```bash
python 01-hello-ai-world.py
```

**Pre notebooky Jupyter (súbory .ipynb):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Postup učenia

Odporúčame prechádzať príklady v tomto poradí:

1. **Začnite s „Ahoj, svet AI"** – Naučte sa základy rozpoznávania vzorov
2. **Vytvorte jednoduchú neurónovú sieť** – Pochopte, ako fungujú neurónové siete
3. **Vyskúšajte klasifikátor obrázkov** – Pozrite sa na AI v akcii pri práci so skutočnými obrázkami
4. **Analyzujte sentiment textu** – Preskúmajte spracovanie prirodzeného jazyka

## 💡 Tipy pre začiatočníkov

- **Pozorne si prečítajte komentáre v kóde** – Vysvetľujú, čo robí každý riadok
- **Experimentujte!** – Skúste meniť hodnoty a sledujte, čo sa stane
- **Netrápte sa tým, ak všetkému nerozumiete** – Učenie si vyžaduje čas
- **Pýtajte sa** – Použite [diskusné fórum](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Ďalšie kroky

Po dokončení týchto príkladov preskúmajte celý učebný plán:
- [Úvod do AI](../lessons/1-Intro/README.md)
- [Neurónové siete](../lessons/3-NeuralNetworks/README.md)
- [Počítačové videnie](../lessons/4-ComputerVision/README.md)
- [Spracovanie prirodzeného jazyka](../lessons/5-NLP/README.md)

## 🤝 Prispievanie

Boli pre vás tieto príklady užitočné? Pomôžte nám ich vylepšiť:
- Nahláste problémy alebo navrhnite vylepšenia
- Pridajte ďalšie príklady pre začiatočníkov
- Vylepšite dokumentáciu a komentáre

---

*Pamätajte: Každý odborník bol kedysi začiatočníkom. Prajeme vám veľa radosti z učenia!! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->