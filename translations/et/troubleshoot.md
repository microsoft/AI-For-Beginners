# AI-For-Beginnersi tõrkeotsingu juhend

See juhend aitab lahendada levinud probleeme, mis tekivad [AI-For-Beginnersi](https://github.com/microsoft/AI-For-Beginners) hoidla kasutamisel või sellesse panustamisel. Iga probleemi juures on taustteave, sümptomid, selgitused ja samm-sammulised lahendused.

---

## Sisukord

- [Üldised probleemid](#general-issues)
- [Paigaldusprobleemid](#installation-issues)
- [Konfigureerimisprobleemid](#configuration-issues)
- [Märkmike käivitamine](#running-notebooks)
- [Jõudlusprobleemid](#performance-problems)
- [Õpiku veebisaidi probleemid](#textbook-website-problems)
- [Panustamisega seotud probleemid](#contributing-issues)
- [KKK](#faq)
- [Abi saamine](#getting-help)

---

## Üldised probleemid

### 1. Hoidla kloonimine ei õnnestu

**Taustteave:** Kloonimine võimaldab hoidla oma arvutisse kopeerida.

**Sümptomid:**
- Tõrge: `fatal: repository not found`
- Tõrge: `Permission denied (publickey)`

**Võimalikud põhjused:**
- Vale hoidla URL
- Ebapiisavad õigused
- SSH-võtmed pole konfigureeritud

**Lahendused:**
1. **Kontrollige hoidla URL-i.**  
   Kasutage HTTPS-i URL-i:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Kui SSH ei tööta, kasutage HTTPS-i.**  
   Kui näete teadet `Permission denied (publickey)`, kasutage SSH asemel ülaltoodud HTTPS-i linki.
3. **Konfigureerige SSH-võtmed (valikuline).**  
   Kui soovite kasutada SSH-d, järgige [GitHubi SSH-juhendit](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Paigaldusprobleemid

### 2. Pythoni keskkonna probleemid

**Taustteave:** See hoidla kasutab Pythonit ja mitmesuguseid teeke.

**Sümptomid:**
- Tõrge: `ModuleNotFoundError: No module named '<package>'`
- Skriptide või märkmike käivitamisel ilmnevad imporditõrked

**Võimalikud põhjused:**
- Sõltuvused pole paigaldatud
- Vale Pythoni versioon

**Lahendused:**
1. **Seadistage virtuaalkeskkond.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Paigaldage sõltuvused.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Kontrollige Pythoni versiooni.**  
   Kasutage Pythonit versiooniga 3.11 või 3.12. Keras 3.15 ja Transformers 5.27 vajavad Pythonit 3.11 või uuemat. Kursuse NumPy 1.26, SciPy 1.13 ja pandas 2.2.2 versioonipiirangutele pole Python 3.13 või uuema jaoks valmis pakette, kuigi TensorFlow uuemad versioonid neid toetavad.
   ```bash
   python --version
   ```

### 3. Jupyter pole paigaldatud

**Taustteave:** Märkmikud on õppimise oluline osa.

**Sümptomid:**
- Tõrge: `jupyter: command not found`
- Märkmikud ei käivitu

**Võimalikud põhjused:**
- Jupyter pole paigaldatud

**Lahendused:**
1. **Paigaldage Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   või Anaconda kasutamisel:
   ```bash
   conda install notebook
   ```
2. **Käivitage Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Sõltuvuste versioonikonfliktid

**Taustteave:** Projektides võib esineda tõrkeid, kui pakettide versioonid ei sobi kokku.

**Sümptomid:**
- Vead või hoiatused ühildumatute versioonide kohta

**Võimalikud põhjused:**
- Vanad või omavahel konfliktis olevad Pythoni paketid

**Lahendused:**
1. **Paigaldage puhtas keskkonnas.**  
   Kustutage vana venv/conda keskkond ja looge uus.
2. **Kasutage täpseid versioone.**  
   Käivitage alati:
   ```bash
   pip install -r requirements.txt
   ```
   Kui see ei õnnestu, paigaldage puuduvad paketid käsitsi, nagu on kirjeldatud failis README.
3. **`No module named 'importlib_resources'` kui märkmik kutsub välja `tfds.load`.**
   `tensorflow-datasets` impordib see paketi, kuid määrab selle sõltuvuseks ainult Pythonile, mis on vanem kui 3.9. Uuendatud kursuse ja NLP TensorFlow nõuete loendites on see mõlemal olemas. Paigaldage need nõuded uuesti või käivitage:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` kui impordite `tensorflow_datasets`.**
   Vanemates kursusekeskkondades kasutati TensorFlow 2.17, mis piiras protobufi alla versiooni 5 ning oli vastuolus TensorFlow Datasetsi uuemate metaandmetega. Looge uue keskkond uuendatud `requirements.txt`abil, selle asemel et uuendada ainult protobufi. TensorFlow püsib nüüd versioonil 2.21, et sobida kokku Binderi `tensorflow-text==2.21.1`-ga; eraldi NLP nõuetes on samuti `tf-keras` versioon 2.21. Ärge uuendage neist ühte eraldi versioonile 2.22.
5. **`ValueError: NoneType copy mode not allowed` Kerase mudeli salvestamisel.**
   Keras 3.16 edastab `copy=None` kaalude salvestamisel NumPy-le, kuid kursuse NumPy 1.26 ei toeta seda argumendi väärtust. Nõuetes on määratud Keras 3.15, mis salvestab ja laadib mudelid uuesti NumPy 1.26-ga. Paigaldage uuendatud nõuded uuesti, selle asemel et muuta olemasolevas kursusekeskkonnas NumPy versiooni.

---

## Konfigureerimisprobleemid

### 5. Keskkonnamuutujad pole määratud

**Taustteave:** Mõned moodulid võivad vajada võtmeid, tokeneid või konfiguratsioonisätteid.

**Sümptomid:**
- Tõrge: `KeyError` või hoiatused puuduva konfiguratsiooni kohta

**Võimalikud põhjused:**
- Nõutavad keskkonnamuutujad pole määratud

**Lahendused:**
1. **Kontrollige, kas olemas on `.env.example` või sarnased failid.**
2. **Looge fail `.env` ja täitke nõutavad väärtused.**
3. **Pärast keskkonnamuutujate määramist laadige terminal või IDE uuesti.**

---

## Märkmike käivitamine

### 6. Märkmik ei avane või ei käivitu

**Taustteave:** Jupyteri märkmikud vajavad korrektset seadistust.

**Sümptomid:**
- Märkmik ei käivitu
- Brauser ei avane automaatselt

**Võimalikud põhjused:**
- Jupyter pole paigaldatud
- Brauseri konfiguratsiooniprobleemid

**Lahendused:**
1. **Paigaldage Jupyter (vt eespool jaotist „Paigaldusprobleemid”).**
2. **Avage märkmikud käsitsi.**
   - Kopeerige URL terminalist (nt `http://localhost:8888/?token=...`) ja kleepige see brauserisse.

### 7. Kernel jookseb kokku või hangub

**Taustteave:** Märkmike kernelid võivad ressursipiirangute või koodivigade tõttu kokku joosta.

**Sümptomid:**
- Kernel seiskub või taaskäivitub korduvalt
- Mälu otsalõppemise vead

**Võimalikud põhjused:**
- Suured andmestikud
- Ühildumatu kood või paketid

**Lahendused:**
1. **Taaskäivitage kernel.**  
   Kasutage Jupyteris nuppu „Restart Kernel”.
2. **Kontrollige mälukasutust.**  
   Sulgege kasutamata rakendused.
3. **Käivitage märkmikke pilveplatvormidel.**  
   Kasutage [Google Colabi](https://colab.research.google.com/) või [Azure Machine Learningu märkmikke](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Jõudlusprobleemid

### 8. Märkmikud töötavad aeglaselt

**Taustteave:** Mõned tehisintellekti ülesanded vajavad palju mälu ja protsessoriressursse.

**Sümptomid:**
- Aeglane täitmine
- Sülearvuti ventilaator töötab valjult

**Võimalikud põhjused:**
- Suured andmestikud või mudelid
- Piiratud süsteemiressursid

**Lahendused:**
1. **Kasutage pilveplatvormi.**
   - Laadige märkmik Colabi üles või käivitage see Azure Machine Learningu märkmikes.
2. **Vähendage andmestiku suurust.**
   - Kasutage harjutamiseks näidisandmeid.
3. **Sulgege mittevajalikud programmid.**
   - Vabastage süsteemi RAM-i.

### 9. TensorFlow’ märkmik näib konvolutsiooni ajal hanguvat

**Taustteave:** TensorFlow saab kasutada Inteli oneDNN-i teeki, et kiirendada protsessori mõningaid toiminguid. See on vaikimisi sisse lülitatud ning TensorFlow väljastab käivitumisel rea, mis algab tekstiga `oneDNN custom operations are on` .

**Sümptomid:**
- Lahter, mis käivitab protsessoril konvolutsioonivõrgu, näiteks VGG16 esimese ennustuse ülekandeõppe tunni `AdversarialCat_TF` märkmikus, töötab mitu minutit, samal ajal kui üks või kaks protsessorituuma on hõivatud
- Sama lahter lõpetab teises arvutis töö mõne sekundiga

**Võimalikud põhjused:**
- Ühes Windowsi arvutis, kus seda mõõtsime, kulus TensorFlow 2.22.0-l VGG16 esimese ennustuse tegemiseks vaikesättega 281 sekundit ja oneDNN-i väljalülitatuna 0,5 sekundit. Me ei tea, milliseid protsessoreid ja TensorFlow versioone see mõjutab, seega tasub seda proovida, kuid see pole kindel reegel.
- Aeglane esmane importimine või mudel, mida alles laaditakse alla. See on teine probleem: oodake esmalt allalaadimise lõppemist.

**Lahendused:**
1. **Peatage märkmik ja taaskäivitage kernel.**
2. **Lülitage oneDNN välja enne TensorFlow importimist.** Lisage need read esimesse lahtrisse, enne esimest `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Kui TensorFlow on selles kernelis juba imporditud, taaskäivitage esmalt kernel, sest sätet loetakse ainult üks kord.
3. **Ärge muutke midagi, kui teie märkmikud töötavad tavakiirusel.** Need kaks sätet teevad arvutusi eri järjekorras, mistõttu nähtavad arvud võivad veidi erineda.

---

## Õpiku veebisaidi probleemid

### 10. Peatükk ei laadi

**Taustteave:** Veebiõpik sisaldab õppetunde ja peatükke.

**Sümptomid:**
- Peatükk (nt Transformers/BERT) puudub või ei avane

**Teadaolev probleem:**  
- [Probleem #303](https://github.com/microsoft/AI-For-Beginners/issues/303): „18 Transformers. BERT. ei avane õpiku veebisaidil.” Põhjuseks on failinime viga (`READMEtransformers.md` asemel `README.md`).

**Lahendused:**
1. **Kontrollige failide ümbernimetamise vigu.**  
   Kui panustate projekti, veenduge, et peatükkide failid kannaksid nimesid `README.md`.
2. **Teatage puuduvatest failidest.**  
   Avage GitHubis probleem, lisades peatüki nime ja vea üksikasjad.

---

## Panustamisega seotud probleemid

### 11. PR-i ei aktsepteerita või järkude koostamine nurjub

**Taustteave:** Panused peavad läbima testid ja järgima juhiseid.

**Sümptomid:**
- Tõmbetaotlus lükatakse tagasi
- CI/CD-konveieri vead

**Võimalikud põhjused:**
- Testid nurjuvad
- Kodeerimisstandardite eiramine

**Lahendused:**
1. **Lugege panustamisjuhiseid.**
   - Järgige hoidla faili [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Käivitage testid enne muudatuste üleslaadimist kohapeal.**
3. **Kontrollige lintimise reegleid ja vormindusnõudeid.**

---

## KKK

### Kust leian abi konkreetsete moodulite kohta?
- Tavaliselt on igal moodulil oma README. Alustage sealt seadistamise ja kasutamise nõuannete leidmiseks.

### Kuidas teatada veast või taotleda uut funktsiooni?
- [Avage GitHubis probleem](https://github.com/microsoft/AI-For-Beginners/issues/new) ning kirjeldage selgelt probleemi ja selle taasesitamise samme.

### Kas võin abi küsida, kui minu probleemi loendis pole?
- Jah! Otsige esmalt olemasolevatest probleemidest. Kui te oma probleemi ei leia, looge uus.

---

## Abi saamine

- **Vaadake probleeme:** [GitHubi probleemid](https://github.com/microsoft/AI-For-Beginners/issues)
- **Esitage küsimusi:** Kasutage GitHub Discussionsit või avage probleem.
- **Kogukond:** Vestlusvõimaluste kohta vaadake hoidla linke/ja foorumivõimalusi.

---

_Viimati uuendatud: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->