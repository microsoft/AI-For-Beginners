# Vodnik za odpravljanje težav z AI-For-Beginners

Ta vodnik vam pomaga odpraviti pogoste težave pri uporabi ali prispevanju v [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) skladišče. Za vsako težavo so navedeni ozadje, simptomi, razlage in rešitve po korakih.

---

## Kazalo vsebine

- [Splošne težave](#general-issues)
- [Težave pri namestitvi](#installation-issues)
- [Težave s konfiguracijo](#configuration-issues)
- [Zagon zvezkov](#running-notebooks)
- [Težave z zmogljivostjo](#performance-problems)
- [Težave s spletnim učbenikom](#textbook-website-problems)
- [Težave pri prispevanju](#contributing-issues)
- [Pogosta vprašanja](#faq)
- [Pomoč](#getting-help)

---

## Splošne težave

### 1. Skladišča ni mogoče pravilno klonirati

**Ozadje:** S kloniranjem lahko kopirate skladišče v svoj računalnik.

**Simptomi:**
- Napaka: `fatal: repository not found`
- Napaka: `Permission denied (publickey)`

**Možni vzroki:**
- Napačen URL skladišča
- Nezadostna dovoljenja
- Ključi SSH niso nastavljeni

**Rešitve:**
1. **Preverite URL skladišča.**  
   Uporabite URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Če SSH ne deluje, preklopite na HTTPS.**  
   Če se prikaže `Permission denied (publickey)`, namesto SSH uporabite zgornjo povezavo HTTPS.
3. **Nastavite ključe SSH (izbirno).**  
   Če želite uporabljati SSH, upoštevajte [vodnik GitHub za SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Težave pri namestitvi

### 2. Težave z okoljem Python

**Ozadje:** Skladišče uporablja Python in različne knjižnice.

**Simptomi:**
- Napaka: `ModuleNotFoundError: No module named '<package>'`
- Napake pri uvažanju ob zagonu skriptov ali zvezkov

**Možni vzroki:**
- Odvisnosti niso nameščene
- Napačna različica Pythona

**Rešitve:**
1. **Nastavite navidezno okolje.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Namestite odvisnosti.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Preverite različico Pythona.**  
   Uporabite Python 3.11 ali 3.12. Keras 3.15 in Transformers 5.27 zahtevata Python 3.11 ali novejšo različico. Za različice NumPy 1.26, SciPy 1.13 in pandas 2.2.2, ki jih zahteva tečaj, niso na voljo pripravljeni paketi za Python 3.13 ali novejši, čeprav jih podpirajo novejše izdaje TensorFlowa.
   ```bash
   python --version
   ```

### 3. Jupyter ni nameščen

**Ozadje:** Zvezki so osrednji učni vir.

**Simptomi:**
- Napaka: `jupyter: command not found`
- Zvezkov ni mogoče zagnati

**Možni vzroki:**
- Jupyter ni nameščen

**Rešitve:**
1. **Namestite Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   ali, če uporabljate Anacondo:
   ```bash
   conda install notebook
   ```
2. **Zaženite Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Navzkrižja med različicami odvisnosti

**Ozadje:** Projekti lahko prenehajo delovati, če se različice paketov ne ujemajo.

**Simptomi:**
- Napake ali opozorila o nezdružljivih različicah

**Možni vzroki:**
- Stari ali nezdružljivi paketi Python

**Rešitve:**
1. **Namestite v čisto okolje.**  
   Izbrišite staro okolje venv/ali okolje conda in ustvarite novo.
2. **Uporabite natančne različice.**  
   Vedno zaženite:
   ```bash
   pip install -r requirements.txt
   ```
   Če to ne deluje, ročno namestite manjkajoče pakete, kot je opisano v README.
3. **`No module named 'importlib_resources'` ko zvezek pokliče `tfds.load`.**
   `tensorflow-datasets` ta paket uvozi, vendar ga navede kot odvisnost samo za Python pred različico 3.9. Posodobljeni tečaj in zahteve NLP za TensorFlow ga navajajo oba. Znova namestite te zahteve ali zaženite:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` ko uvozite `tensorflow_datasets`.**
   Starejša okolja tečaja so uporabljala TensorFlow 2.17, ki je omejeval protobuf na različico, nižjo od 5, kar je bilo v navzkrižju z metapodatki novejših različic TensorFlow Datasets. Ustvarite novo okolje s posodobljenimi `requirements.txt`, namesto da posodobite samo protobuf. TensorFlow je zdaj omejen na različico 2.21, da se ujema z Binderjevim `tensorflow-text==2.21.1`; ločene zahteve NLP prav tako ostajajo pri različici `tf-keras` 2.21. Nobenega od teh paketov ne posodabljajte samostojno na različico 2.22.
5. **`ValueError: NoneType copy mode not allowed` pri shranjevanju modela Keras.**
   Keras 3.16 posreduje `copy=None` NumPy pri shranjevanju uteži, vendar NumPy 1.26, ki ga zahteva tečaj, te vrednosti argumenta ne podpira. Zahteve omejujejo Keras na različico 3.15, ki shranjuje in znova nalaga modele z NumPy 1.26. Znova namestite posodobljene zahteve, namesto da bi spreminjali NumPy v obstoječem okolju tečaja.

---

## Težave s konfiguracijo

### 5. Spremenljivke okolja niso nastavljene

**Ozadje:** Nekateri moduli lahko zahtevajo ključe, žetone ali nastavitve konfiguracije.

**Simptomi:**
- Napaka: `KeyError` ali opozorila o manjkajoči konfiguraciji

**Možni vzroki:**
- Zahtevane spremenljivke okolja niso nastavljene

**Rešitve:**
1. **Preverite, ali obstajajo datoteke `.env.example` ali podobne datoteke.**
2. **Ustvarite datoteko `.env` in izpolnite zahtevane vrednosti.**
3. **Ko nastavite spremenljivke okolja, znova naložite terminal ali IDE.**

---

## Zagon zvezkov

### 6. Zvezka ni mogoče odpreti ali zagnati

**Ozadje:** Zvezki Jupyter zahtevajo ustrezno nastavitev.

**Simptomi:**
- Zvezka ni mogoče zagnati
- Brskalnik se ne odpre samodejno

**Možni vzroki:**
- Jupyter ni nameščen
- Težave s konfiguracijo brskalnika

**Rešitve:**
1. **Namestite Jupyter (glejte zgornji razdelek »Težave pri namestitvi«).**
2. **Zvezke odprite ročno.**
   - Kopirajte URL iz terminala (npr. `http://localhost:8888/?token=...`) in ga prilepite v brskalnik.

### 7. Jedro se sesuva ali zamrzne

**Ozadje:** Jedra zvezkov se lahko sesujejo zaradi omejitev virov ali napak v kodi.

**Simptomi:**
- Jedro preneha delovati ali se večkrat znova zažene
- Napake zaradi pomanjkanja pomnilnika

**Možni vzroki:**
- Veliki nabori podatkov
- Nezdružljiva koda ali paketi

**Rešitve:**
1. **Znova zaženite jedro.**  
   V Jupyterju uporabite gumb »Restart Kernel«.
2. **Preverite porabo pomnilnika.**  
   Zaprite aplikacije, ki jih ne uporabljate.
3. **Zaženite zvezke na platformah v oblaku.**  
   Uporabite [Google Colab](https://colab.research.google.com/) ali [zvezke v Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Težave z zmogljivostjo

### 8. Zvezki delujejo počasi

**Ozadje:** Nekatera opravila umetne inteligence zahtevajo veliko pomnilnika in procesorske moči.

**Simptomi:**
- Počasno izvajanje
- Ventilator prenosnika glasno deluje

**Možni vzroki:**
- Veliki nabori podatkov ali modeli
- Omejeni sistemski viri

**Rešitve:**
1. **Uporabite platformo v oblaku.**
   - Naložite zvezek v Colab ali ga zaženite v zvezkih Azure Machine Learning.
2. **Zmanjšajte velikost nabora podatkov.**
   - Za vajo uporabite vzorčne podatke.
3. **Zaprite nepotrebne programe.**
   - Sprostite sistemski pomnilnik RAM.

### Zdi se, da je zvezek TensorFlow obstal pri konvoluciji

**Ozadje:** TensorFlow lahko za pospešitev nekaterih operacij na procesorju uporablja Intelovo knjižnico oneDNN. Privzeto je vklopljena, TensorFlow pa ob zagonu izpiše vrstico, ki se začne z `oneDNN custom operations are on` ob zagonu.

**Simptomi:**
- Celica, ki na procesorju zažene konvolucijsko omrežje, na primer prvo napoved z VGG16 v `AdversarialCat_TF` zvezku v lekciji o prenosu učenja, se izvaja več minut, pri čemer sta zasedeni eno ali dve procesorski jedri
- Ista celica se na drugem računalniku zaključi v nekaj sekundah

**Možni vzroki:**
- Na enem računalniku z operacijskim sistemom Windows, kjer smo to izmerili, je TensorFlow 2.22.0 za prvo napoved z VGG16 pri privzetih nastavitvah potreboval 281 sekund, pri izklopljenem oneDNN pa 0,5 sekunde. Ne vemo, kateri procesorji in različice TensorFlowa so prizadeti, zato to poskusite, vendar tega ne jemljite kot splošno pravilo.
- Počasen prvi uvoz ali model, ki se še prenaša. To je druga težava: najprej počakajte, da se prenos konča.

**Rešitve:**
1. **Ustavite zvezek in znova zaženite jedro.**
2. **Izklopite oneDNN, preden uvozite TensorFlow.** Te vrstice vstavite v prvo celico, pred prvim `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Če je bil TensorFlow v tem jedru že uvožen, najprej znova zaženite jedro, saj se nastavitev prebere samo enkrat.
3. **Če zvezki delujejo z običajno hitrostjo, jih pustite pri miru.** Nastavitvi izvedeta izračune v drugačnem vrstnem redu, zato se lahko prikazane številke nekoliko razlikujejo.

---

## Težave s spletnim učbenikom

### 10. Poglavja ni mogoče naložiti

**Ozadje:** Spletni učbenik prikazuje lekcije in poglavja.

**Simptomi:**
- Poglavje (npr. Transformers/BERT) manjka ali se ne odpre

**Znana težava:**  
- [Težava #303](https://github.com/microsoft/AI-For-Beginners/issues/303): »18 Transformers. BERT. ni mogoče odpreti na spletnem učbeniku.« Vzrok je napačno ime datoteke (`READMEtransformers.md` namesto `README.md`).

**Rešitve:**
1. **Preverite, ali so bile datoteke napačno preimenovane.**  
   Če prispevate, poskrbite, da bodo imena datotek poglavij `README.md`.
2. **Prijavite manjkajoče datoteke.**  
   Ustvarite prijavo težave na GitHubu ter navedite ime poglavja in podrobnosti o napaki.

---

## Težave pri prispevanju

### 11. Zahteva za združitev ni sprejeta ali gradnje ne uspejo

**Ozadje:** Prispevki morajo uspešno prestati teste in upoštevati smernice.

**Simptomi:**
- Zahteva za združitev je zavrnjena
- Napake v cevovodu/CI/CD

**Možni vzroki:**
- Neuspešni testi
- Neupoštevanje standardov kodiranja

**Rešitve:**
1. **Preberite smernice za prispevanje.**
   - Upoštevajte smernice v datoteki [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Pred pošiljanjem zaženite teste lokalno.**
3. **Preverite pravila za lintanje ali zahteve glede oblikovanja.**

---

## Pogosta vprašanja

### Kje lahko najdem pomoč za posamezne module?
- Vsak modul ima običajno svojo datoteko README. Začnite tam, kjer najdete nasvete za namestitev in uporabo.

### Kako prijavim napako ali predlagam novo funkcionalnost?
- [Odprite prijavo težave na GitHubu](https://github.com/microsoft/AI-For-Beginners/issues/new) z jasnim opisom in koraki za ponovitev težave.

### Ali lahko prosim za pomoč, če moje težave ni na seznamu?
- Da! Najprej poiščite obstoječe prijave težav; če svoje težave ne najdete, ustvarite novo prijavo.

---

## Pomoč

- **Preverite prijave težav:** [Prijave težav na GitHubu](https://github.com/microsoft/AI-For-Beginners/issues)
- **Postavite vprašanja:** Uporabite GitHub Discussions ali odprite prijavo težave.
- **Skupnost:** Povezave do klepetov najdete v skladišču/in možnosti forumov.

---

_Zadnja posodobitev: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->