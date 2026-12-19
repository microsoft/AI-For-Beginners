# Ghid de depanare AI-For-Beginners

Acest ghid vă ajută să rezolvați problemele frecvente întâmpinate în timpul utilizării sau al contribuirii la depozitul [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) Fiecare problemă include context, simptome, explicații și soluții pas cu pas.

---

## Cuprins

- [Probleme generale](#general-issues)
- [Probleme de instalare](#installation-issues)
- [Probleme de configurare](#configuration-issues)
- [Rularea notebook-urilor](#running-notebooks)
- [Probleme de performanță](#performance-problems)
- [Probleme cu site-ul manualului](#textbook-website-problems)
- [Probleme legate de contribuții](#contributing-issues)
- [Întrebări frecvente](#faq)
- [Obținerea ajutorului](#getting-help)

---

## Probleme generale

### 1. Clonarea depozitului nu funcționează corect

**Context:** Clonarea vă permite să copiați depozitul pe calculatorul dumneavoastră.

**Simptome:**
- Eroare: `fatal: repository not found`
- Eroare: `Permission denied (publickey)`

**Cauze posibile:**
- Adresa URL a depozitului este incorectă
- Permisiuni insuficiente
- Cheile SSH nu sunt configurate

**Soluții:**
1. **Verificați adresa URL a depozitului.**  
   Folosiți adresa URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Treceți la HTTPS dacă SSH nu funcționează.**  
   Dacă vedeți `Permission denied (publickey)`, folosiți în schimb linkul HTTPS de mai sus, nu SSH.
3. **Configurați cheile SSH (opțional).**  
   Dacă doriți să folosiți SSH, urmați [ghidul SSH de la GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Probleme de instalare

### 2. Probleme cu mediul Python

**Context:** Depozitul se bazează pe Python și pe diverse biblioteci.

**Simptome:**
- Eroare: `ModuleNotFoundError: No module named '<package>'`
- Erori de import la rularea scripturilor sau a notebook-urilor

**Cauze posibile:**
- Dependențele nu sunt instalate
- Versiune Python incorectă

**Soluții:**
1. **Configurați un mediu virtual.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Instalați dependențele.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Verificați versiunea Python.**  
   Folosiți Python 3.11 sau 3.12. Keras 3.15 și Transformers 5.27 necesită Python 3.11 sau o versiune mai nouă. Versiunile fixate în curs — NumPy 1.26, SciPy 1.13 și pandas 2.2.2 — nu oferă pachete precompilate pentru Python 3.13 sau versiuni mai noi, chiar dacă versiunile mai recente de TensorFlow sunt compatibile cu acestea.
   ```bash
   python --version
   ```

### 3. Jupyter nu este instalat

**Context:** Notebook-urile sunt o resursă esențială pentru învățare.

**Simptome:**
- Eroare: `jupyter: command not found`
- Notebook-urile nu pornesc

**Cauze posibile:**
- Jupyter nu este instalat

**Soluții:**
1. **Instalați Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   sau, dacă folosiți Anaconda:
   ```bash
   conda install notebook
   ```
2. **Porniți Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Conflicte între versiunile dependențelor

**Context:** Proiectele pot să nu mai funcționeze dacă versiunile pachetelor nu se potrivesc.

**Simptome:**
- Erori sau avertismente despre versiuni incompatibile

**Cauze posibile:**
- Pachete Python vechi sau incompatibile între ele

**Soluții:**
1. **Instalați într-un mediu curat.**  
   Ștergeți mediul venv vechi/sau mediul conda și creați unul nou.
2. **Folosiți versiunile exacte.**  
   Rulați întotdeauna:
   ```bash
   pip install -r requirements.txt
   ```
   Dacă nu funcționează, instalați manual pachetele lipsă, conform descrierii din README.
3. **`No module named 'importlib_resources'` când un notebook apelează `tfds.load`.**
   `tensorflow-datasets` importă acest pachet, dar îl declară doar pentru Python versiunile sub 3.9. Cerințele actualizate ale cursului și cele pentru TensorFlow NLP îl includ pe amândouă. Reinstalați aceste cerințe sau rulați:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` când importați `tensorflow_datasets`.**
   Mediile mai vechi ale cursului foloseau TensorFlow 2.17, care impunea o versiune protobuf mai veche de 5 și intra în conflict cu metadatele mai noi din TensorFlow Datasets. Creați un mediu nou folosind `requirements.txt`, în loc să actualizați doar protobuf. Acum TensorFlow rămâne la versiunea 2.21 pentru a corespunde cu versiunea folosită de Binder `tensorflow-text==2.21.1`; cerințele NLP separate folosesc, de asemenea, versiunea `tf-keras` 2.21. Nu actualizați separat niciunul dintre acestea la versiunea 2.22.
5. **`ValueError: NoneType copy mode not allowed` când salvați un model Keras.**
   Keras 3.16 transmite `copy=None` către NumPy la salvarea ponderilor, dar NumPy 1.26, folosit de curs, nu acceptă valoarea acelui argument. Cerințele fixează Keras 3.15, care salvează și reîncarcă modele cu NumPy 1.26. Reinstalați cerințele actualizate în loc să schimbați NumPy într-un mediu existent al cursului.

---

## Probleme de configurare

### 5. Variabilele de mediu nu sunt setate

**Context:** Unele module pot necesita chei, tokenuri sau setări de configurare.

**Simptome:**
- Eroare: `KeyError` sau avertismente privind lipsa configurării

**Cauze posibile:**
- Variabilele de mediu necesare nu sunt setate

**Soluții:**
1. **Verificați dacă există fișiere de tipul `.env.example` sau similare.**
2. **Creați un fișier `.env` și completați valorile necesare.**
3. **Reîncărcați terminalul sau IDE-ul după setarea variabilelor de mediu.**

---

## Rularea notebook-urilor

### 6. Notebook-ul nu se deschide sau nu rulează

**Context:** Notebook-urile Jupyter necesită o configurare corespunzătoare.

**Simptome:**
- Notebook-ul nu pornește
- Browserul nu se deschide automat

**Cauze posibile:**
- Jupyter nu este instalat
- Probleme de configurare a browserului

**Soluții:**
1. **Instalați Jupyter (consultați secțiunea Probleme de instalare de mai sus).**
2. **Deschideți notebook-urile manual.**
   - Copiați adresa URL din terminal (de exemplu, `http://localhost:8888/?token=...`) și lipiți-o în browser.

### 7. Nucleul se blochează sau nu mai răspunde

**Context:** Nucleele notebook-urilor se pot bloca din cauza limitelor de resurse sau a erorilor din cod.

**Simptome:**
- Nucleul se oprește sau repornește în mod repetat
- Erori de memorie insuficientă

**Cauze posibile:**
- Seturi mari de date
- Cod sau pachete incompatibile

**Soluții:**
1. **Reporniți nucleul.**  
   Folosiți butonul „Restart Kernel” din Jupyter.
2. **Verificați utilizarea memoriei.**  
   Închideți aplicațiile pe care nu le folosiți.
3. **Rulați notebook-urile pe platforme cloud.**  
   Folosiți [Google Colab](https://colab.research.google.com/) sau [notebook-urile din Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Probleme de performanță

### 8. Notebook-urile rulează lent

**Context:** Unele sarcini AI necesită multă memorie și putere de procesare.

**Simptome:**
- Execuție lentă
- Ventilatorul laptopului funcționează zgomotos

**Cauze posibile:**
- Seturi mari de date sau modele
- Resurse de sistem limitate

**Soluții:**
1. **Folosiți o platformă cloud.**
   - Încărcați notebook-ul în Colab sau rulați-l în notebook-urile Azure Machine Learning.
2. **Reduceți dimensiunea setului de date.**
   - Folosiți date eșantion pentru exerciții.
3. **Închideți programele inutile.**
   - Eliberați memoria RAM a sistemului.

### 9. Un notebook TensorFlow pare blocat la o convoluție

**Context:** TensorFlow poate folosi biblioteca oneDNN de la Intel pentru a accelera anumite operații pe CPU. Este activată în mod implicit, iar TensorFlow afișează o linie care începe cu `oneDNN custom operations are on` la pornire.

**Simptome:**
- O celulă care rulează o rețea convoluțională pe CPU — de exemplu, prima predicție VGG16 din notebook-ul `AdversarialCat_TF` din lecția despre învățarea prin transfer — rulează multe minute, cu unul sau două nuclee CPU ocupate
- Aceeași celulă se termină în câteva secunde pe alt calculator

**Cauze posibile:**
- Pe singurul calculator Windows pe care am făcut măsurători, TensorFlow 2.22.0 a avut nevoie de 281 de secunde pentru prima predicție VGG16 cu setarea implicită și de 0,5 secunde cu oneDNN dezactivat. Nu știm ce procesoare și versiuni TensorFlow sunt afectate, așa că încercați această soluție fără a o considera o regulă generală.
- Un prim import lent sau un model care încă se descarcă. Aceasta este o problemă diferită: așteptați mai întâi să se termine descărcarea.

**Soluții:**
1. **Opriți notebook-ul și reporniți nucleul.**
2. **Dezactivați oneDNN înainte de importarea TensorFlow.** Adăugați aceste linii în prima celulă, înainte de primul `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Dacă TensorFlow a fost deja importat în acest nucleu, reporniți mai întâi nucleul, deoarece setarea este citită o singură dată.
3. **Nu schimbați nimic dacă notebook-urile rulează la o viteză normală.** Cele două setări execută calculele într-o ordine diferită, astfel că valorile afișate pot diferi ușor.

---

## Probleme cu site-ul manualului

### 10. Capitolul nu se încarcă

**Context:** Manualul online prezintă lecțiile și capitolele.

**Simptome:**
- Un capitol (de exemplu, Transformers/BERT) lipsește sau nu se deschide

**Problemă cunoscută:**  
- [Problemă #303](https://github.com/microsoft/AI-For-Beginners/issues/303): „18 Transformers. BERT. nu poate fi deschis pe site-ul manualului.” Cauza este o eroare în numele fișierului (`READMEtransformers.md` în loc de `README.md`).

**Soluții:**
1. **Verificați dacă există erori de redenumire a fișierelor.**  
   Dacă contribuiți la proiect, asigurați-vă că fișierele capitolelor poartă numele `README.md`.
2. **Raportați fișierele lipsă.**  
   Deschideți o problemă pe GitHub și includeți numele capitolului și detaliile erorii.

---

## Probleme legate de contribuții

### 11. PR-ul nu este acceptat sau compilările eșuează

**Context:** Contribuțiile trebuie să treacă testele și să respecte instrucțiunile.

**Simptome:**
- Cererea de integrare este respinsă
- Erori în fluxul de lucru/CI/CD

**Cauze posibile:**
- Testele eșuează
- Standardele de codare nu sunt respectate

**Soluții:**
1. **Citiți instrucțiunile pentru contribuții.**
   - Respectați instrucțiunile din depozit [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Rulați testele local înainte de a trimite modificările.**
3. **Verificați regulile de analiză statică sau cerințele de formatare.**

---

## Întrebări frecvente

### Unde pot găsi ajutor pentru anumite module?
- De obicei, fiecare modul are propriul fișier README. Începeți de acolo pentru sfaturi privind configurarea și utilizarea.

### Cum raportez o eroare sau solicit o funcționalitate?
- [Deschideți o problemă pe GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) cu o descriere clară și pașii necesari pentru reproducerea problemei.

### Pot cere ajutor dacă problema mea nu este menționată aici?
- Da! Căutați mai întâi printre problemele existente și, dacă nu o găsiți pe a dumneavoastră, creați una nouă.

---

## Obținerea ajutorului

- **Verificați problemele:** [Probleme GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Puneți întrebări:** Folosiți GitHub Discussions sau deschideți o problemă.
- **Comunitate:** Consultați linkurile depozitului pentru opțiunile de chat/și forum.

---

_Ultima actualizare: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->