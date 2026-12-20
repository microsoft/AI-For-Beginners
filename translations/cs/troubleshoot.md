# Průvodce řešením problémů AI-For-Beginners

Tato příručka vám pomůže vyřešit běžné problémy, na které můžete narazit při používání nebo přispívání do [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repozitáře. Každý problém obsahuje souvislosti, příznaky, vysvětlení a podrobný postup řešení.

---

## Obsah

- [Obecné problémy](#general-issues)
- [Problémy s instalací](#installation-issues)
- [Problémy s konfigurací](#configuration-issues)
- [Spouštění notebooků](#running-notebooks)
- [Problémy s výkonem](#performance-problems)
- [Problémy s webem učebnice](#textbook-website-problems)
- [Problémy s přispíváním](#contributing-issues)
- [Časté dotazy](#faq)
- [Kde získat pomoc](#getting-help)

---

## Obecné problémy

### 1. Klonování repozitáře nefunguje správně

**Souvislosti:** Klonováním zkopírujete repozitář do svého počítače.

**Příznaky:**
- Chyba: `fatal: repository not found`
- Chyba: `Permission denied (publickey)`

**Možné příčiny:**
- Nesprávná adresa URL repozitáře
- Nedostatečná oprávnění
- Nekonfigurované klíče SSH

**Řešení:**
1. **Zkontrolujte adresu URL repozitáře.**  
   Použijte adresu URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Pokud SSH nefunguje, přejděte na HTTPS.**  
   Pokud se zobrazí `Permission denied (publickey)`, použijte místo SSH výše uvedený odkaz HTTPS.
3. **Nakonfigurujte klíče SSH (volitelné).**  
   Pokud chcete používat SSH, postupujte podle [průvodce GitHubem pro SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Problémy s instalací

### 2. Problémy s prostředím Pythonu

**Souvislosti:** Tento repozitář vyžaduje Python a různé knihovny.

**Příznaky:**
- Chyba: `ModuleNotFoundError: No module named '<package>'`
- Při spouštění skriptů nebo notebooků dochází k chybám importu

**Možné příčiny:**
- Nejsou nainstalované závislosti
- Nesprávná verze Pythonu

**Řešení:**
1. **Vytvořte virtuální prostředí.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Nainstalujte závislosti.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Zkontrolujte verzi Pythonu.**  
   Použijte Python 3.11 nebo 3.12. Keras 3.15 a Transformers 5.27 vyžadují Python 3.11 nebo novější. Pro verzi Pythonu 3.13 a novější nejsou připravené balíčky s verzemi NumPy 1.26, SciPy 1.13 a pandas 2.2.2 požadovanými kurzem, přestože novější verze TensorFlow tuto verzi podporují.
   ```bash
   python --version
   ```

### 3. Jupyter není nainstalovaný

**Souvislosti:** Notebooky jsou klíčovým výukovým zdrojem.

**Příznaky:**
- Chyba: `jupyter: command not found`
- Notebooky se nespustí

**Možné příčiny:**
- Jupyter není nainstalovaný

**Řešení:**
1. **Nainstalujte Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   nebo, pokud používáte Anacondu:
   ```bash
   conda install notebook
   ```
2. **Spusťte Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflikty verzí závislostí

**Souvislosti:** Projekty mohou přestat fungovat, pokud se verze balíčků neshodují.

**Příznaky:**
- Chyby nebo upozornění týkající se nekompatibilních verzí

**Možné příčiny:**
- Zastaralé nebo konfliktní balíčky Pythonu

**Řešení:**
1. **Nainstalujte vše v čistém prostředí.**  
   Odstraňte staré prostředí venv/prostředí conda a vytvořte nové.
2. **Používejte přesné verze.**  
   Vždy spusťte:
   ```bash
   pip install -r requirements.txt
   ```
   Pokud to selže, nainstalujte chybějící balíčky ručně podle pokynů v README.
3. **`No module named 'importlib_resources'` když notebook zavolá `tfds.load`.**
   `tensorflow-datasets` import tohoto balíčku, ale uvádí jej pouze pro Python nižší než 3.9. Aktualizované požadavky kurzu i požadavky NLP pro TensorFlow jej obsahují. Znovu nainstalujte tyto požadavky nebo spusťte:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` při importu `tensorflow_datasets`.**
   Ve starších prostředích kurzu se používal TensorFlow 2.17, který vyžadoval protobuf nižší než verze 5 a byl v konfliktu s metadaty novějšího TensorFlow Datasets. Vytvořte nové prostředí s aktualizovaným `requirements.txt`, místo toho, abyste aktualizovali pouze protobuf. TensorFlow nyní zůstává na verzi 2.21, aby odpovídal verzi v Binderu `tensorflow-text==2.21.1`; samostatné požadavky NLP také používají `tf-keras` ve verzi 2.21. Neaktualizujte jednu z těchto závislostí samostatně na verzi 2.22.
5. **`ValueError: NoneType copy mode not allowed` při ukládání modelu Keras.**
   Keras 3.16 předává `copy=None` knihovně NumPy při ukládání vah, ale NumPy 1.26 požadované kurzem tuto hodnotu argumentu nepodporuje. Požadavky určují Keras 3.15, který ukládá a znovu načítá modely s NumPy 1.26. Znovu nainstalujte aktualizované požadavky, místo abyste měnili NumPy v existujícím prostředí kurzu.

---

## Problémy s konfigurací

### 5. Nejsou nastavené proměnné prostředí

**Souvislosti:** Některé moduly mohou vyžadovat klíče, tokeny nebo konfigurační nastavení.

**Příznaky:**
- Chyba: `KeyError` nebo upozornění na chybějící konfiguraci

**Možné příčiny:**
- Nejsou nastavené požadované proměnné prostředí

**Řešení:**
1. **Zkontrolujte, zda existují soubory `.env.example` nebo podobné soubory.**
2. **Vytvořte soubor `.env` a vyplňte požadované hodnoty.**
3. **Po nastavení proměnných prostředí znovu načtěte terminál nebo IDE.**

---

## Spouštění notebooků

### 6. Notebook se neotevře nebo nespustí

**Souvislosti:** Notebooky Jupyter vyžadují správné nastavení.

**Příznaky:**
- Notebook se nespustí
- Prohlížeč se neotevře automaticky

**Možné příčiny:**
- Jupyter není nainstalovaný
- Problémy s konfigurací prohlížeče

**Řešení:**
1. **Nainstalujte Jupyter (viz výše část Problémy s instalací).**
2. **Otevřete notebooky ručně.**
   - Zkopírujte adresu URL z terminálu (například `http://localhost:8888/?token=...`) a vložte ji do prohlížeče.

### 7. Jádro se hroutí nebo zamrzá

**Souvislosti:** Jádra notebooků mohou kvůli omezeným prostředkům nebo chybám v kódu selhávat.

**Příznaky:**
- Jádro se opakovaně ukončuje nebo restartuje
- Chyby kvůli nedostatku paměti

**Možné příčiny:**
- Velké datové sady
- Nekompatibilní kód nebo balíčky

**Řešení:**
1. **Restartujte jádro.**  
   V Jupyteru použijte tlačítko „Restartovat jádro“.
2. **Zkontrolujte využití paměti.**  
   Zavřete nepoužívané aplikace.
3. **Spouštějte notebooky na cloudových platformách.**  
   Použijte [Google Colab](https://colab.research.google.com/) nebo [notebooky v Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problémy s výkonem

### 8. Notebooky běží pomalu

**Souvislosti:** Některé úlohy umělé inteligence vyžadují značné množství paměti a výkonu procesoru.

**Příznaky:**
- Pomalé spouštění
- Hlučný ventilátor notebooku

**Možné příčiny:**
- Velké datové sady nebo modely
- Omezené systémové prostředky

**Řešení:**
1. **Použijte cloudovou platformu.**
   - Nahrajte notebook do Colabu nebo jej spusťte v noteboocích Azure Machine Learning.
2. **Zmenšete datovou sadu.**
   - Procvičujte s ukázkovými daty.
3. **Zavřete nepotřebné programy.**
   - Uvolněte systémovou paměť RAM.

### 9. Notebook TensorFlow jako by se zasekl při konvoluci

**Souvislosti:** TensorFlow může používat knihovnu Intel oneDNN ke zrychlení některých operací na procesoru. Ve výchozím nastavení je zapnutá a TensorFlow při spuštění vypíše řádek začínající na `oneDNN custom operations are on` při spuštění.

**Příznaky:**
- Buňka, která na procesoru spouští konvoluční síť – například první predikci VGG16 v `AdversarialCat_TF` notebooku z lekce o transfer learningu – běží mnoho minut a jedno nebo dvě jádra procesoru jsou vytížená
- Stejná buňka se na jiném počítači dokončí během několika sekund

**Možné příčiny:**
- Na jediném počítači s Windows, kde jsme to měřili, trvala první predikce VGG16 v TensorFlow 2.22.0 při výchozím nastavení 281 sekund, ale s vypnutým oneDNN jen 0,5 sekundy. Nevíme, které procesory a verze TensorFlow se to týká, proto to berte jako možnost k vyzkoušení, nikoli jako obecné pravidlo.
- Pomalý první import nebo model, který se stále stahuje. To je jiný problém: nejprve počkejte na dokončení stahování.

**Řešení:**
1. **Zastavte notebook a restartujte jádro.**
2. **Vypněte oneDNN před importováním TensorFlow.** Vložte tyto řádky do první buňky před prvním `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Pokud už byl TensorFlow v tomto jádře importován, nejprve jádro restartujte, protože nastavení se načítá pouze jednou.
3. **Pokud notebooky běží běžnou rychlostí, nic neměňte.** Tato dvě nastavení mění pořadí výpočtů, takže zobrazené hodnoty se mohou mírně lišit.

---

## Problémy s webem učebnice

### 10. Kapitola se nenačítá

**Souvislosti:** Online učebnice zobrazuje lekce a kapitoly.

**Příznaky:**
- Kapitola (například Transformers/BERT) chybí nebo se neotevře

**Známý problém:**  
- [Problém #303](https://github.com/microsoft/AI-For-Beginners/issues/303): „Kapitolu 18 Transformers. BERT. nelze otevřít na webu učebnice.“ Příčinou je chyba v názvu souboru (`READMEtransformers.md` místo `README.md`).

**Řešení:**
1. **Zkontrolujte chyby při přejmenování souborů.**  
   Pokud přispíváte, ujistěte se, že jsou soubory kapitol pojmenované `README.md`.
2. **Nahlaste chybějící soubory.**  
   Otevřete problém na GitHubu a uveďte název kapitoly a podrobnosti o chybě.

---

## Problémy s přispíváním

### 11. Pull request nebyl přijat nebo sestavení selhávají

**Souvislosti:** Příspěvky musí projít testy a dodržovat pokyny.

**Příznaky:**
- Pull request byl zamítnut
- Chyby v kanálu/CI/CD

**Možné příčiny:**
- Neúspěšné testy
- Nedodržení standardů pro psaní kódu

**Řešení:**
1. **Přečtěte si pokyny pro přispívání.**
   - Dodržujte pokyny v souboru [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Před odesláním spusťte testy lokálně.**
3. **Zkontrolujte pravidla lintování nebo požadavky na formátování.**

---

## Časté dotazy

### Kde najdu nápovědu ke konkrétním modulům?
- Každý modul má obvykle vlastní README. Začněte tam, najdete v něm tipy k nastavení a používání.

### Jak nahlásím chybu nebo požádám o novou funkci?
- [Otevřete problém na GitHubu](https://github.com/microsoft/AI-For-Beginners/issues/new) s jasným popisem a kroky k reprodukci.

### Mohu požádat o pomoc, když můj problém není uvedený?
- Ano! Nejprve vyhledejte existující problémy, a pokud svůj problém nenajdete, založte nový.

---

## Kde získat pomoc

- **Zkontrolujte problémy:** [Problémy na GitHubu](https://github.com/microsoft/AI-For-Beginners/issues)
- **Ptejte se:** Použijte GitHub Discussions nebo otevřete problém.
- **Komunita:** Odkazy na chat v repozitáři najdete/možnosti fóra.

---

_Poslední aktualizace: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->