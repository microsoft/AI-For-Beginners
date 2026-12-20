# Vodič za rješavanje problema u projektu AI-For-Beginners

Ovaj vam vodič pomaže riješiti uobičajene probleme na koje možete naići tijekom upotrebe ili doprinosa [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repozitoriju. Svaki problem obuhvaća kontekst, simptome, objašnjenja i rješenja opisana korak po korak.

---

## Sadržaj

- [Opći problemi](#general-issues)
- [Problemi s instalacijom](#installation-issues)
- [Problemi s konfiguracijom](#configuration-issues)
- [Pokretanje bilježnica](#running-notebooks)
- [Problemi s performansama](#performance-problems)
- [Problemi s web-mjestom udžbenika](#textbook-website-problems)
- [Problemi s doprinosima](#contributing-issues)
- [Česta pitanja](#faq)
- [Zatražite pomoć](#getting-help)

---

## Opći problemi

### 1. Repozitorij se ne klonira ispravno

**Kontekst:** Kloniranjem možete kopirati repozitorij na svoje računalo.

**Simptomi:**
- Pogreška: `fatal: repository not found`
- Pogreška: `Permission denied (publickey)`

**Mogući uzroci:**
- Netočan URL repozitorija
- Nedovoljne dozvole
- SSH ključevi nisu konfigurirani

**Rješenja:**
1. **Provjerite URL repozitorija.**  
   Upotrijebite HTTPS URL:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Ako SSH ne uspije, prijeđite na HTTPS.**  
   Ako vidite `Permission denied (publickey)`, upotrijebite gornju HTTPS vezu umjesto SSH-a.
3. **Konfigurirajte SSH ključeve (neobavezno).**  
   Ako želite upotrebljavati SSH, slijedite [GitHubov vodič za SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Problemi s instalacijom

### 2. Problemi s Python okruženjem

**Kontekst:** Repozitorij se oslanja na Python i razne biblioteke.

**Simptomi:**
- Pogreška: `ModuleNotFoundError: No module named '<package>'`
- Pogreške pri uvozu tijekom pokretanja skripti ili bilježnica

**Mogući uzroci:**
- Ovisnosti nisu instalirane
- Pogrešna verzija Pythona

**Rješenja:**
1. **Postavite virtualno okruženje.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Instalirajte ovisnosti.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Provjerite verziju Pythona.**  
   Upotrijebite Python 3.11 ili 3.12. Keras 3.15 i Transformers 5.27 zahtijevaju Python 3.11 ili noviji. Verzije NumPyja 1.26, SciPyja 1.13 i panda 2.2.2, navedene u zahtjevima kolegija, nemaju pripremljene pakete za Python 3.13 ili noviji, iako ih novija izdanja TensorFlowa podržavaju.
   ```bash
   python --version
   ```

### 3. Jupyter nije instaliran

**Kontekst:** Bilježnice su ključan resurs za učenje.

**Simptomi:**
- Pogreška: `jupyter: command not found`
- Bilježnice se ne pokreću

**Mogući uzroci:**
- Jupyter nije instaliran

**Rješenja:**
1. **Instalirajte Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   ili, ako upotrebljavate Anacondu:
   ```bash
   conda install notebook
   ```
2. **Pokrenite Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Sukobi verzija ovisnosti

**Kontekst:** Projekti mogu prestati raditi ako se verzije paketa ne podudaraju.

**Simptomi:**
- Pogreške ili upozorenja o nekompatibilnim verzijama

**Mogući uzroci:**
- Zastarjeli ili međusobno nekompatibilni Python paketi

**Rješenja:**
1. **Instalirajte u čisto okruženje.**  
   Izbrišite stari venv/conda okruženje i izradite novo.
2. **Upotrijebite točne verzije.**  
   Uvijek pokrenite:
   ```bash
   pip install -r requirements.txt
   ```
   Ako ovo ne uspije, ručno instalirajte pakete koji nedostaju, kako je opisano u README-u.
3. **`No module named 'importlib_resources'` kada bilježnica poziva `tfds.load`.**
   `tensorflow-datasets` uvozi ovaj paket, ali ga navodi samo za Python stariji od verzije 3.9. Ažurirani zahtjevi za kolegij i NLP TensorFlow navode ga oba. Ponovno instalirajte te zahtjeve ili pokrenite:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` kada uvozite `tensorflow_datasets`.**
   U starijim okruženjima kolegija upotrebljavao se TensorFlow 2.17, koji je zahtijevao protobuf stariji od verzije 5 i bio u sukobu s metapodacima novijih verzija TensorFlow Datasets. Izradite novo okruženje s ažuriranim `requirements.txt`, umjesto da samo nadogradite protobuf. TensorFlow je sada na verziji 2.21 kako bi odgovarao verziji na Binderu `tensorflow-text==2.21.1`; zasebni zahtjevi za NLP također zadržavaju verziju `tf-keras` na 2.21. Nemojte zasebno nadograditi nijedan od njih na 2.22.
5. **`ValueError: NoneType copy mode not allowed` prilikom spremanja Kerasova modela.**
   Keras 3.16 prosljeđuje `copy=None` NumPyju prilikom spremanja težina, ali NumPy 1.26, koji se upotrebljava u kolegiju, ne podržava tu vrijednost argumenta. Zahtjevi određuju Keras 3.15, koji sprema i ponovno učitava modele uz NumPy 1.26. Ponovno instalirajte ažurirane zahtjeve umjesto da mijenjate NumPy u postojećem okruženju kolegija.

---

## Problemi s konfiguracijom

### 5. Varijable okruženja nisu postavljene

**Kontekst:** Neki moduli mogu zahtijevati ključeve, tokene ili konfiguracijske postavke.

**Simptomi:**
- Pogreška: `KeyError` ili upozorenja o nedostajućoj konfiguraciji

**Mogući uzroci:**
- Potrebne varijable okruženja nisu postavljene

**Rješenja:**
1. **Provjerite postoje li datoteke `.env.example` ili slične datoteke.**
2. **Izradite datoteku `.env` i unesite potrebne vrijednosti.**
3. **Nakon postavljanja varijabli okruženja ponovno učitajte terminal ili IDE.**

---

## Pokretanje bilježnica

### 6. Bilježnica se ne otvara ili ne pokreće

**Kontekst:** Bilježnice Jupytera zahtijevaju odgovarajuće postavke.

**Simptomi:**
- Bilježnica se ne pokreće
- Preglednik se ne otvara automatski

**Mogući uzroci:**
- Jupyter nije instaliran
- Problemi s konfiguracijom preglednika

**Rješenja:**
1. **Instalirajte Jupyter (pogledajte odjeljak Problemi s instalacijom iznad).**
2. **Ručno otvorite bilježnice.**
   - Kopirajte URL iz terminala (npr. `http://localhost:8888/?token=...`) i zalijepite ga u preglednik.

### 7. Jezgra se ruši ili zamrzava

**Kontekst:** Jezgre bilježnica mogu se srušiti zbog ograničenih resursa ili pogrešaka u kodu.

**Simptomi:**
- Jezgra se prekida ili opetovano ponovno pokreće
- Pogreške zbog nedostatka memorije

**Mogući uzroci:**
- Veliki skupovi podataka
- Nekompatibilan kod ili paketi

**Rješenja:**
1. **Ponovno pokrenite jezgru.**  
   Upotrijebite gumb „Restart Kernel” u Jupyteru.
2. **Provjerite upotrebu memorije.**  
   Zatvorite aplikacije koje ne upotrebljavate.
3. **Pokrenite bilježnice na platformama u oblaku.**  
   Upotrijebite [Google Colab](https://colab.research.google.com/) ili [bilježnice u Azure Machine Learningu](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problemi s performansama

### 8. Bilježnice rade sporo

**Kontekst:** Neki zadaci umjetne inteligencije zahtijevaju mnogo memorije i procesorske snage.

**Simptomi:**
- Sporo izvršavanje
- Ventilator prijenosnog računala glasno radi

**Mogući uzroci:**
- Veliki skupovi podataka ili modeli
- Ograničeni resursi sustava

**Rješenja:**
1. **Upotrijebite platformu u oblaku.**
   - Prenesite bilježnicu u Colab ili je pokrenite u bilježnicama Azure Machine Learninga.
2. **Smanjite veličinu skupa podataka.**
   - Za vježbu upotrijebite ogledne podatke.
3. **Zatvorite nepotrebne programe.**
   - Oslobodite RAM sustava.

### 9. Čini se da je TensorFlowova bilježnica zapela pri konvoluciji

**Kontekst:** TensorFlow može upotrebljavati Intelovu biblioteku oneDNN za ubrzavanje nekih operacija na procesoru. Ta je mogućnost zadano uključena, a TensorFlow ispisuje redak koji počinje s `oneDNN custom operations are on` pri pokretanju.

**Simptomi:**
- Ćelija koja pokreće konvolucijsku mrežu na procesoru, primjerice prvu predikciju modela VGG16 u `AdversarialCat_TF` bilježnici iz lekcije o prijenosnom učenju, izvršava se mnogo minuta dok je zauzgrena jedna ili dvije procesorske jezgre
- Ista se ćelija na drugom računalu izvrši za nekoliko sekundi

**Mogući uzroci:**
- Na jedinom računalu sa sustavom Windows na kojem smo to izmjerili, TensorFlowu 2.22.0 trebalo je 281 sekunda za prvu predikciju modela VGG16 uz zadanu postavku, a 0,5 sekundi kad je oneDNN bio isključen. Ne znamo na koje se procesore i verzije TensorFlowa to odnosi, stoga ovo shvatite kao nešto što možete isprobati, a ne kao pravilo.
- Sporo prvo učitavanje ili model koji se još preuzima. To je drugi problem: najprije pričekajte da se preuzimanje dovrši.

**Rješenja:**
1. **Zaustavite bilježnicu i ponovno pokrenite jezgru.**
2. **Isključite oneDNN prije uvoza TensorFlowa.** Dodajte ove retke u prvu ćeliju, prije prvog `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Ako je TensorFlow već uvezen u ovoj jezgri, najprije je ponovno pokrenite jer se postavka očitava samo jedanput.
3. **Ne mijenjajte postavku ako se bilježnice izvršavaju normalnom brzinom.** Te dvije postavke izvršavaju izračune drukčijim redoslijedom, pa se prikazani brojevi mogu neznatno razlikovati.

---

## Problemi s web-mjestom udžbenika

### 10. Poglavlje se ne učitava

**Kontekst:** Internetski udžbenik prikazuje lekcije i poglavlja.

**Simptomi:**
- Poglavlje (npr. Transformers/BERT) nedostaje ili se ne otvara

**Poznati problem:**  
- [Problem #303](https://github.com/microsoft/AI-For-Beginners/issues/303): „18 Transformers. BERT. ne može se otvoriti na web-mjestu udžbenika.” Uzrok je pogreška u nazivu datoteke (`READMEtransformers.md` umjesto `README.md`).

**Rješenja:**
1. **Provjerite postoje li pogreške pri preimenovanju datoteka.**  
   Ako doprinosite projektu, provjerite jesu li datoteke poglavlja imenovane `README.md`.
2. **Prijavite datoteke koje nedostaju.**  
   Otvorite GitHubovu prijavu problema s nazivom poglavlja i pojedinostima o pogrešci.

---

## Problemi s doprinosima

### 11. Zahtjev za povlačenje nije prihvaćen ili međuverzije ne prolaze

**Kontekst:** Doprinosi moraju proći testove i biti u skladu sa smjernicama.

**Simptomi:**
- Zahtjev za povlačenje je odbijen
- Pogreške u CI/CD kanalu

**Mogući uzroci:**
- Testovi koji ne prolaze
- Nepridržavanje standarda kodiranja

**Rješenja:**
1. **Pročitajte smjernice za doprinos.**
   - Slijedite smjernice iz datoteke [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Pokrenite testove lokalno prije slanja promjena.**
3. **Provjerite pravila lintiranja ili zahtjeve za oblikovanje.**

---

## Česta pitanja

### Gdje mogu pronaći pomoć za određene module?
- Svaki modul obično ima vlastitu datoteku README. Ondje najprije potražite savjete za postavljanje i upotrebu.

### Kako prijaviti pogrešku ili zatražiti novu značajku?
- [Otvorite GitHubovu prijavu problema](https://github.com/microsoft/AI-For-Beginners/issues/new) s jasnim opisom i koracima za ponavljanje problema.

### Mogu li zatražiti pomoć ako moj problem nije naveden?
- Da! Najprije pretražite postojeće prijave problema. Ako ne pronađete svoj problem, otvorite novu prijavu.

---

## Zatražite pomoć

- **Provjerite prijave problema:** [GitHubove prijave problema](https://github.com/microsoft/AI-For-Beginners/issues)
- **Postavite pitanja:** Upotrijebite GitHub Discussions ili otvorite prijavu problema.
- **Zajednica:** Poveznice za chat potražite u repozitoriju/ili na forumu.

---

_Zadnje ažurirano: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->