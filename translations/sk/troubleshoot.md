# Sprievodca riešením problémov s AI-For-Beginners

Táto príručka vám pomôže vyriešiť bežné problémy, s ktorými sa môžete stretnúť pri používaní alebo prispievaní do repozitára [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) . Pri každom probléme nájdete jeho pozadie, príznaky, vysvetlenia a podrobné riešenia.

---

## Obsah

- [Všeobecné problémy](#general-issues)
- [Problémy s inštaláciou](#installation-issues)
- [Problémy s konfiguráciou](#configuration-issues)
- [Spúšťanie zápisníkov](#running-notebooks)
- [Problémy s výkonom](#performance-problems)
- [Problémy s webovou stránkou učebnice](#textbook-website-problems)
- [Problémy s prispievaním](#contributing-issues)
- [Časté otázky](#faq)
- [Získanie pomoci](#getting-help)

---

## Všeobecné problémy

### 1. Repozitár sa nedarí správne naklonovať

**Pozadie:** Klonovanie vám umožňuje skopírovať repozitár do svojho počítača.

**Príznaky:**
- Chyba: `fatal: repository not found`
- Chyba: `Permission denied (publickey)`

**Možné príčiny:**
- Nesprávna adresa URL repozitára
- Nedostatočné oprávnenia
- Nakonfigurované kľúče SSH

**Riešenia:**
1. **Skontrolujte adresu URL repozitára.**  
   Použite adresu URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Ak SSH zlyhá, prepnite na HTTPS.**  
   Ak sa zobrazí `Permission denied (publickey)`, namiesto SSH použite vyššie uvedený odkaz HTTPS.
3. **Nakonfigurujte kľúče SSH (voliteľné).**  
   Ak chcete použiť SSH, postupujte podľa [príručky GitHubu pre SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Problémy s inštaláciou

### 2. Problémy s prostredím Python

**Pozadie:** Repozitár využíva Python a rôzne knižnice.

**Príznaky:**
- Chyba: `ModuleNotFoundError: No module named '<package>'`
- Chyby pri importe pri spúšťaní skriptov alebo zápisníkov

**Možné príčiny:**
- Závislosti nie sú nainštalované
- Nesprávna verzia Pythonu

**Riešenia:**
1. **Nastavte virtuálne prostredie.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Nainštalujte závislosti.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Skontrolujte verziu Pythonu.**  
   Používajte Python 3.11 alebo 3.12. Keras 3.15 a Transformers 5.27 vyžadujú Python 3.11 alebo novší. Verzie NumPy 1.26, SciPy 1.13 a pandas 2.2.2 požadované kurzom neposkytujú pripravené balíky pre Python 3.13 ani novší, hoci novšie vydania TensorFlow ho podporujú.
   ```bash
   python --version
   ```

### 3. Jupyter nie je nainštalovaný

**Pozadie:** Zápisníky sú základným zdrojom na učenie.

**Príznaky:**
- Chyba: `jupyter: command not found`
- Zápisníky sa nedajú spustiť

**Možné príčiny:**
- Jupyter nie je nainštalovaný

**Riešenia:**
1. **Nainštalujte Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   alebo, ak používate Anacondu:
   ```bash
   conda install notebook
   ```
2. **Spustite Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflikty verzií závislostí

**Pozadie:** Projekty môžu prestať fungovať, ak sa verzie balíkov nezhodujú.

**Príznaky:**
- Chyby alebo upozornenia na nekompatibilné verzie

**Možné príčiny:**
- Zastarané alebo konfliktné balíky Pythonu

**Riešenia:**
1. **Nainštalujte balíky v čistom prostredí.**  
   Odstráňte staré virtuálne prostredie/prostredie conda a vytvorte nové.
2. **Používajte presné verzie.**  
   Vždy spustite:
   ```bash
   pip install -r requirements.txt
   ```
   Ak to zlyhá, nainštalujte chýbajúce balíky ručne podľa pokynov v súbore README.
3. **`No module named 'importlib_resources'` keď zápisník volá `tfds.load`.**
   `tensorflow-datasets` importuje tento balík, ale uvádza ho ako závislosť iba pre Python starší ako 3.9. Aktualizované požiadavky kurzu aj požiadavky NLP pre TensorFlow ho uvádzajú. Znova nainštalujte tieto požiadavky alebo spustite:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` keď importujete `tensorflow_datasets`.**
   Staršie prostredia kurzu používali TensorFlow 2.17, ktorý vyžadoval protobuf starší ako verzia 5 a bol v konflikte s metadátami novších TensorFlow Datasets. Vytvorte nové prostredie s aktualizovaným `requirements.txt`, namiesto toho, aby ste aktualizovali iba protobuf. TensorFlow teraz zostáva vo verzii 2.21, aby zodpovedal verzii v Binderi `tensorflow-text==2.21.1`; samostatné požiadavky NLP tiež ponechávajú `tf-keras` vo verzii 2.21. Neaktualizujte žiadnu z týchto závislostí samostatne na verziu 2.22.
5. **`ValueError: NoneType copy mode not allowed` pri ukladaní modelu Keras.**
   Keras 3.16 odovzdáva `copy=None` funkcii NumPy pri ukladaní váh, ale NumPy 1.26 požadovaný kurzom túto hodnotu argumentu nepodporuje. Požiadavky určujú Keras 3.15, ktorý ukladá a znova načítava modely s NumPy 1.26. Namiesto zmeny NumPy v existujúcom prostredí kurzu znova nainštalujte aktualizované požiadavky.

---

## Problémy s konfiguráciou

### 5. Premenné prostredia nie sú nastavené

**Pozadie:** Niektoré moduly môžu vyžadovať kľúče, tokeny alebo konfiguračné nastavenia.

**Príznaky:**
- Chyba: `KeyError` alebo upozornenia na chýbajúcu konfiguráciu

**Možné príčiny:**
- Požadované premenné prostredia nie sú nastavené

**Riešenia:**
1. **Skontrolujte, či existujú súbory ako `.env.example` alebo podobné.**
2. **Vytvorte súbor `.env` a vyplňte požadované hodnoty.**
3. **Po nastavení premenných prostredia znova načítajte terminál alebo IDE.**

---

## Spúšťanie zápisníkov

### 6. Zápisník sa nedá otvoriť ani spustiť

**Pozadie:** Zápisníky Jupyter vyžadujú správne nastavenie.

**Príznaky:**
- Zápisník sa nedá spustiť
- Prehliadač sa neotvorí automaticky

**Možné príčiny:**
- Jupyter nie je nainštalovaný
- Problémy s konfiguráciou prehliadača

**Riešenia:**
1. **Nainštalujte Jupyter (pozrite si vyššie uvedenú časť Problémy s inštaláciou).**
2. **Otvorte zápisníky ručne.**
   - Skopírujte adresu URL z terminálu (napr. `http://localhost:8888/?token=...`) a vložte ju do prehliadača.

### 7. Jadro sa zrúti alebo zamrzne

**Pozadie:** Jadrá zápisníkov môžu zlyhať pre nedostatok systémových prostriedkov alebo chyby v kóde.

**Príznaky:**
- Jadro opakovane končí alebo sa reštartuje
- Chyby nedostatku pamäte

**Možné príčiny:**
- Veľké súbory údajov
- Nekompatibilný kód alebo balíky

**Riešenia:**
1. **Reštartujte jadro.**  
   Použite tlačidlo „Reštartovať jadro“ v Jupyteri.
2. **Skontrolujte využitie pamäte.**  
   Zatvorte nepoužívané aplikácie.
3. **Spúšťajte zápisníky na cloudových platformách.**  
   Použite [Google Colab](https://colab.research.google.com/) alebo [zápisníky v Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problémy s výkonom

### 8. Zápisníky sa spúšťajú pomaly

**Pozadie:** Niektoré úlohy umelej inteligencie vyžadujú veľa pamäte a výkonu procesora.

**Príznaky:**
- Pomalé vykonávanie
- Hlasno bežiaci ventilátor notebooku

**Možné príčiny:**
- Veľké súbory údajov alebo modely
- Obmedzené systémové prostriedky

**Riešenia:**
1. **Použite cloudovú platformu.**
   - Nahrajte zápisník do Colabu alebo ho spustite v zápisníkoch Azure Machine Learning.
2. **Zmenšite súbor údajov.**
   - Na precvičovanie používajte vzorové údaje.
3. **Zatvorte nepotrebné programy.**
   - Uvoľnite operačnú pamäť.

### Zdá sa, že zápisník TensorFlow uviazol pri konvolúcii

**Pozadie:** TensorFlow môže na zrýchlenie niektorých operácií na procesore využívať knižnicu oneDNN od spoločnosti Intel. Predvolene je zapnutá a TensorFlow vypíše riadok, ktorý začína na `oneDNN custom operations are on` počas spúšťania.

**Príznaky:**
- Bunka, ktorá spúšťa konvolučnú sieť na procesore, napríklad prvú predikciu VGG16 v zápisníku `AdversarialCat_TF` z lekcie o transferovom učení, beží mnoho minút a jedno alebo dve jadrá procesora sú vyťažené
- Tá istá bunka sa na inom počítači dokončí za niekoľko sekúnd

**Možné príčiny:**
- Na jedinom počítači so systémom Windows, na ktorom sme to merali, trval TensorFlow 2.22.0 pri predvolenom nastavení 281 sekúnd na prvú predikciu VGG16, zatiaľ čo pri vypnutom oneDNN to bolo 0,5 sekundy. Nevieme, ktorých procesorov a verzií TensorFlow sa to týka, preto to berte ako možnosť na vyskúšanie, nie ako pravidlo.
- Pomalý prvý import alebo model, ktorý sa ešte sťahuje. Ide o iný problém: najskôr počkajte na dokončenie sťahovania.

**Riešenia:**
1. **Zastavte zápisník a reštartujte jadro.**
2. **Vypnite oneDNN pred importovaním TensorFlow.** Tieto riadky vložte do prvej bunky, pred prvý `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Ak už bol TensorFlow v tomto jadre importovaný, najskôr jadro reštartujte, pretože nastavenie sa načíta iba raz.
3. **Ak zápisníky bežia normálnou rýchlosťou, nič nemeňte.** Tieto dve nastavenia vykonávajú výpočty v odlišnom poradí, takže zobrazené čísla sa môžu mierne líšiť.

---

## Problémy s webovou stránkou učebnice

### 10. Kapitola sa nenačítava

**Pozadie:** Online učebnica zobrazuje lekcie a kapitoly.

**Príznaky:**
- Kapitola (napr. Transformers/BERT) chýba alebo sa nedá otvoriť

**Známy problém:**  
- [Problém #303](https://github.com/microsoft/AI-For-Beginners/issues/303)(„18 Transformers. BERT.“ sa nedá otvoriť na webovej stránke učebnice.) Príčinou je chyba v názve súboru (`READMEtransformers.md` namiesto `README.md`).

**Riešenia:**
1. **Skontrolujte, či nedošlo k chybe pri premenovaní súboru.**  
   Ak prispievate, uistite sa, že súbory kapitol majú správne názvy `README.md`.
2. **Nahláste chýbajúce súbory.**  
   Otvorte issue na GitHube a uveďte názov kapitoly a podrobnosti o chybe.

---

## Problémy s prispievaním

### 11. PR nebol prijatý alebo zostavenia zlyhávajú

**Pozadie:** Príspevky musia prejsť testami a spĺňať pokyny.

**Príznaky:**
- Žiadosť o stiahnutie (PR) bola zamietnutá
- Chyby v kanáli/CI/CD

**Možné príčiny:**
- Neúspešné testy
- Nedodržiavanie štandardov kódovania

**Riešenia:**
1. **Prečítajte si pokyny na prispievanie.**
   - Dodržiavajte pokyny v súbore [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Pred odoslaním spustite testy lokálne.**
3. **Skontrolujte pravidlá lintovania alebo požiadavky na formátovanie.**

---

## Časté otázky

### Kde nájdem pomoc pre konkrétne moduly?
- Každý modul má zvyčajne vlastný súbor README. Začnite tam, kde nájdete tipy na nastavenie a používanie.

### Ako nahlásim chybu alebo navrhnem novú funkciu?
- [Otvorte issue na GitHube](https://github.com/microsoft/AI-For-Beginners/issues/new) s jasným opisom a krokmi na reprodukovanie problému.

### Môžem požiadať o pomoc, ak môj problém nie je uvedený?
- Áno! Najskôr vyhľadajte existujúce issues. Ak svoj problém nenájdete, vytvorte nové issue.

---

## Získanie pomoci

- **Pozrite si issues:** [Issues na GitHube](https://github.com/microsoft/AI-For-Beginners/issues)
- **Pýtajte sa:** Použite diskusie na GitHube alebo otvorte issue.
- **Komunita:** Odkazy na chat nájdete v repozitári/a možnosti fóra.

---

_Posledná aktualizácia: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->