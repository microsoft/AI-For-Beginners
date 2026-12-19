# AI-For-Beginners trikčių šalinimo vadovas

Šis vadovas padės išspręsti dažnai pasitaikančias problemas, su kuriomis susiduriama naudojant arba prisidedant prie [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) saugyklos. Prie kiekvienos problemos pateikiama informacija apie ją, simptomai, paaiškinimai ir nuoseklūs sprendimo būdai.

---

## Turinys

- [Bendrosios problemos](#general-issues)
- [Diegimo problemos](#installation-issues)
- [Konfigūravimo problemos](#configuration-issues)
- [Darbas su užrašinėmis](#running-notebooks)
- [Našumo problemos](#performance-problems)
- [Vadovėlio svetainės problemos](#textbook-website-problems)
- [Prisidėjimo problemos](#contributing-issues)
- [DUK](#faq)
- [Kur kreiptis pagalbos](#getting-help)

---

## Bendrosios problemos

### 1. Nepavyksta tinkamai nukopijuoti saugyklos

**Pagrindinė informacija:** Klonuodami galite nukopijuoti saugyklą į savo kompiuterį.

**Simptomai:**
- Klaida: `fatal: repository not found`
- Klaida: `Permission denied (publickey)`

**Galimos priežastys:**
- Neteisingas saugyklos URL
- Nepakanka teisių
- Nesukonfigūruoti SSH raktai

**Sprendimai:**
1. **Patikrinkite saugyklos URL.**  
   Naudokite HTTPS URL:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Jei SSH neveikia, pereikite prie HTTPS.**  
   Jei matote `Permission denied (publickey)`, vietoj SSH naudokite anksčiau pateiktą HTTPS nuorodą.
3. **Sukonfigūruokite SSH raktus (pasirinktinai).**  
   Jei norite naudoti SSH, vadovaukitės [GitHub SSH vadovu](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Diegimo problemos

### 2. Python aplinkos problemos

**Pagrindinė informacija:** Saugyklai reikia Python ir įvairių bibliotekų.

**Simptomai:**
- Klaida: `ModuleNotFoundError: No module named '<package>'`
- Vykdant scenarijus arba užrašines kyla importavimo klaidų

**Galimos priežastys:**
- Neįdiegtos priklausomybės
- Netinkama Python versija

**Sprendimai:**
1. **Sukurkite virtualiąją aplinką.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Įdiekite priklausomybes.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Patikrinkite Python versiją.**  
   Naudokite Python 3.11 arba 3.12. Keras 3.15 ir Transformers 5.27 reikia Python 3.11 arba naujesnės versijos. Kurso NumPy 1.26, SciPy 1.13 ir pandas 2.2.2 versijų apribojimams nėra paruoštų paketų, skirtų Python 3.13 arba naujesnei versijai, nors naujesnės TensorFlow versijos ją palaiko.
   ```bash
   python --version
   ```

### 3. Jupyter neįdiegtas

**Pagrindinė informacija:** Užrašinės yra viena iš pagrindinių mokymosi priemonių.

**Simptomai:**
- Klaida: `jupyter: command not found`
- Nepavyksta paleisti užrašinių

**Galimos priežastys:**
- Jupyter neįdiegtas

**Sprendimai:**
1. **Įdiekite Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   arba, jei naudojate Anaconda:
   ```bash
   conda install notebook
   ```
2. **Paleiskite Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Priklausomybių versijų konfliktai

**Pagrindinė informacija:** Projektai gali neveikti, jei paketų versijos nesuderintos.

**Simptomai:**
- Klaidos arba įspėjimai apie nesuderinamas versijas

**Galimos priežastys:**
- Pasenę arba tarpusavyje konfliktuojantys Python paketai

**Sprendimai:**
1. **Įdiekite švarioje aplinkoje.**  
   Ištrinkite seną venv/conda aplinką ir sukurkite naują.
2. **Naudokite tikslias versijas.**  
   Visada vykdykite:
   ```bash
   pip install -r requirements.txt
   ```
   Jei tai nepavyksta, trūkstamus paketus įdiekite rankiniu būdu, kaip aprašyta faile README.
3. **`No module named 'importlib_resources'` kai užrašinėje iškviečiama `tfds.load`.**
   `tensorflow-datasets` importuoja šį paketą, tačiau nurodo jį tik Python versijoms, senesnėms nei 3.9. Atnaujintuose kurso ir NLP TensorFlow reikalavimuose jis nurodytas. Iš naujo įdiekite šiuos reikalavimus arba vykdykite:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` kai importuojate `tensorflow_datasets`.**
   Senesnėse kurso aplinkose buvo naudojamas TensorFlow 2.17, kuriam reikėjo senesnės nei 5 protobuf versijos, todėl kilo konfliktas su naujesniais TensorFlow Datasets metaduomenimis. Sukurkite naują aplinką su atnaujintais `requirements.txt`, o ne atnaujinkite vien protobuf. Dabar TensorFlow versija lieka 2.21, kad atitiktų Binder `tensorflow-text==2.21.1`; atskiruose NLP reikalavimuose taip pat naudojama `tf-keras` 2.21 versija. Neatnaujinkite vienos iš jų iki 2.22.
5. **`ValueError: NoneType copy mode not allowed` įrašant Keras modelį.**
   Keras 3.16 perduoda `copy=None` NumPy, kai įrašomi svoriai, tačiau kurso NumPy 1.26 nepalaiko šios argumento reikšmės. Reikalavimuose nurodyta Keras 3.15 versija, kuri įrašo ir iš naujo įkelia modelius naudojant NumPy 1.26. Iš naujo įdiekite atnaujintus reikalavimus, o ne keiskite NumPy jau sukurtoje kurso aplinkoje.

---

## Konfigūravimo problemos

### 5. Nenustatyti aplinkos kintamieji

**Pagrindinė informacija:** Kai kuriems moduliams gali reikėti raktų, žetonų arba konfigūracijos parametrų.

**Simptomai:**
- Klaida: `KeyError` arba įspėjimai apie trūkstamą konfigūraciją

**Galimos priežastys:**
- Nenustatyti būtini aplinkos kintamieji

**Sprendimai:**
1. **Patikrinkite, ar yra `.env.example` ar panašių failų.**
2. **Sukurkite `.env` failą ir užpildykite reikiamas reikšmes.**
3. **Nustatę aplinkos kintamuosius iš naujo paleiskite terminalą arba IDE.**

---

## Darbas su užrašinėmis

### 6. Užrašinė neatsidaro arba neveikia

**Pagrindinė informacija:** Jupyter užrašinėms reikia tinkamos sąrankos.

**Simptomai:**
- Nepavyksta paleisti užrašinės
- Naršyklė neatsidaro automatiškai

**Galimos priežastys:**
- Jupyter neįdiegtas
- Naršyklės konfigūracijos problemos

**Sprendimai:**
1. **Įdiekite Jupyter (žr. pirmiau pateiktą skyrių „Diegimo problemos“).**
2. **Atidarykite užrašines rankiniu būdu.**
   - Nukopijuokite URL iš terminalo (pvz., `http://localhost:8888/?token=...`) ir įklijuokite jį į naršyklę.

### 7. Branduolys užstringa arba nebereaguoja

**Pagrindinė informacija:** Užrašinės branduoliai gali nustoti veikti dėl išteklių trūkumo arba kodo klaidų.

**Simptomai:**
- Branduolys išsijungia arba nuolat paleidžiamas iš naujo
- Atminties trūkumo klaidos

**Galimos priežastys:**
- Dideli duomenų rinkiniai
- Nesuderinamas kodas arba paketai

**Sprendimai:**
1. **Paleiskite branduolį iš naujo.**  
   Jupyter spustelėkite mygtuką „Paleisti branduolį iš naujo“.
2. **Patikrinkite atminties naudojimą.**  
   Uždarykite nenaudojamas programas.
3. **Paleiskite užrašines debesijos platformose.**  
   Naudokite [Google Colab](https://colab.research.google.com/) arba [Azure Machine Learning užrašines](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Našumo problemos

### 8. Užrašinės veikia lėtai

**Pagrindinė informacija:** Kai kurioms AI užduotims reikia daug atminties ir procesoriaus išteklių.

**Simptomai:**
- Vykdymas lėtas
- Nešiojamojo kompiuterio ventiliatorius garsiai veikia

**Galimos priežastys:**
- Dideli duomenų rinkiniai arba modeliai
- Riboti sistemos ištekliai

**Sprendimai:**
1. **Naudokite debesijos platformą.**
   - Įkelkite užrašinę į Colab arba paleiskite ją Azure Machine Learning užrašinėse.
2. **Sumažinkite duomenų rinkinio dydį.**
   - Pratyboms naudokite pavyzdinius duomenis.
3. **Uždarykite nereikalingas programas.**
   - Atlaisvinkite sistemos RAM.

### 9. Atrodo, kad TensorFlow užrašinė užstrigo vykdydama konvoliuciją

**Pagrindinė informacija:** TensorFlow gali naudoti Intel oneDNN biblioteką, kad pagreitintų kai kurias procesoriaus operacijas. Ji įjungta pagal numatytuosius nustatymus, o paleidęs TensorFlow išveda eilutę, prasidedančią `oneDNN custom operations are on` kai paleidžiama.

**Simptomai:**
- Užrašinės langelis, kuriame konvoliucinis tinklas vykdomas procesoriumi, pavyzdžiui, pirmoji VGG16 prognozė `AdversarialCat_TF` perkėlimo mokymosi pamokos užrašinėje, veikia daug minučių, apkraudamas vieną ar du procesoriaus branduolius
- Tas pats langelis kitame kompiuteryje įvykdomas per kelias sekundes

**Galimos priežastys:**
- Viename Windows kompiuteryje, kuriame tai matavome, TensorFlow 2.22.0 pirmajai VGG16 prognozei atlikti prireikė 281 sekundės naudojant numatytąjį nustatymą ir 0,5 sekundės išjungus oneDNN. Nežinome, kuriems procesoriams ir TensorFlow versijoms tai būdinga, todėl vertinkite tai kaip galimą sprendimą, o ne kaip taisyklę.
- Lėtas pirmasis importavimas arba vis dar atsisiunčiamas modelis. Tai kita problema: pirmiausia palaukite, kol atsisiuntimas bus baigtas.

**Sprendimai:**
1. **Sustabdykite užrašinę ir paleiskite branduolį iš naujo.**
2. **Išjunkite oneDNN prieš importuodami TensorFlow.** Įrašykite šias eilutes į pirmą langelį, prieš pirmąjį `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Jei šiame branduolyje TensorFlow jau importuotas, pirmiausia paleiskite branduolį iš naujo, nes nustatymas nuskaitomas tik vieną kartą.
3. **Nieko nekeiskite, jei užrašinės veikia įprastu greičiu.** Taikant šiuos du nustatymus skaičiavimai atliekami skirtinga tvarka, todėl matomi skaičiai gali šiek tiek skirtis.

---

## Vadovėlio svetainės problemos

### 10. Neįkeliamas skyrius

**Pagrindinė informacija:** Internetiniame vadovėlyje pateikiamos pamokos ir skyriai.

**Simptomai:**
- Skyriaus (pvz., Transformers/BERT) trūksta arba jis neatsidaro

**Žinoma problema:**  
- [Problema #303](https://github.com/microsoft/AI-For-Beginners/issues/303): „18 Transformers. BERT. negalima atidaryti vadovėlio svetainėje.“ Priežastis – failo pavadinimo klaida (`READMEtransformers.md` vietoj `README.md`).

**Sprendimai:**
1. **Patikrinkite, ar failai nebuvo netinkamai pervadinti.**  
   Jei prisidedate prie projekto, įsitikinkite, kad skyrių failai pavadinti `README.md`.
2. **Praneškite apie trūkstamus failus.**  
   Sukurkite GitHub problemos pranešimą, nurodydami skyriaus pavadinimą ir išsamią informaciją apie klaidą.

---

## Prisidėjimo problemos

### 11. PR nepriimamas arba kūrimo procesai nepavyksta

**Pagrindinė informacija:** Pakeitimai turi išlaikyti testus ir atitikti gaires.

**Simptomai:**
- Prašymas įtraukti pakeitimus atmetamas
- CI/CD konvejerio klaidos

**Galimos priežastys:**
- Nepavyksta atlikti testų
- Nesilaikoma kodavimo standartų

**Sprendimai:**
1. **Perskaitykite prisidėjimo gaires.**
   - Laikykitės saugyklos [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Prieš siųsdami pakeitimus, paleiskite testus savo kompiuteryje.**
3. **Patikrinkite lint taisykles ir formatavimo reikalavimus.**

---

## DUK

### Kur rasti pagalbos dėl konkrečių modulių?
- Paprastai kiekvienas modulis turi savo README. Pradėkite nuo jo – jame rasite sąrankos ir naudojimo patarimų.

### Kaip pranešti apie klaidą arba pasiūlyti naują funkciją?
- [Sukurkite GitHub problemos pranešimą](https://github.com/microsoft/AI-For-Beginners/issues/new) aiškiai aprašydami problemą ir nurodydami jos atkūrimo veiksmus.

### Ar galiu prašyti pagalbos, jei mano problemos čia nėra?
- Taip! Pirmiausia paieškokite esamų problemų pranešimų. Jei nerandate savosios, sukurkite naują.

---

## Kur kreiptis pagalbos

- **Peržiūrėkite problemų pranešimus:** [GitHub problemų pranešimai](https://github.com/microsoft/AI-For-Beginners/issues)
- **Užduokite klausimų:** Pasinaudokite GitHub Discussions arba sukurkite problemos pranešimą.
- **Bendruomenė:** Pokalbių nuorodas rasite saugykloje/forumo parinktys.

---

_Paskutinį kartą atnaujinta: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->