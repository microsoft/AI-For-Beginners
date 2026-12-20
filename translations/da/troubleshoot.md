# Fejlfindingsvejledning til AI-For-Beginners

Denne vejledning hjælper dig med at løse almindelige problemer, du støder på, når du bruger eller bidrager til [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) -arkivet. Hvert problem omfatter baggrund, symptomer, forklaringer og trinvise løsninger.

---

## Indholdsfortegnelse

- [Generelle problemer](#general-issues)
- [Installationsproblemer](#installation-issues)
- [Konfigurationsproblemer](#configuration-issues)
- [Kørsel af notesbøger](#running-notebooks)
- [Problemer med ydeevnen](#performance-problems)
- [Problemer med lærebogens websted](#textbook-website-problems)
- [Problemer med at bidrage](#contributing-issues)
- [Ofte stillede spørgsmål](#faq)
- [Få hjælp](#getting-help)

---

## Generelle problemer

### 1. Problemer med at klone arkivet

**Baggrund:** Når du kloner, kopierer du arkivet til din maskine.

**Symptomer:**
- Fejl: `fatal: repository not found`
- Fejl: `Permission denied (publickey)`

**Mulige årsager:**
- Forkert URL til arkivet
- Utilstrækkelige tilladelser
- SSH-nøgler er ikke konfigureret

**Løsninger:**
1. **Kontrollér URL'en til arkivet.**  
   Brug HTTPS-URL'en:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Skift til HTTPS, hvis SSH ikke virker.**  
   Hvis du ser `Permission denied (publickey)`, skal du bruge HTTPS-linket ovenfor i stedet for SSH.
3. **Konfigurer SSH-nøgler (valgfrit).**  
   Hvis du vil bruge SSH, skal du følge [GitHubs vejledning til SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Installationsproblemer

### 2. Problemer med Python-miljøet

**Baggrund:** Arkivet er afhængigt af Python og forskellige biblioteker.

**Symptomer:**
- Fejl: `ModuleNotFoundError: No module named '<package>'`
- Importfejl under kørsel af scripts eller notesbøger

**Mulige årsager:**
- Afhængigheder er ikke installeret
- Forkert Python-version

**Løsninger:**
1. **Konfigurer et virtuelt miljø.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Installer afhængigheder.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Kontrollér Python-versionen.**  
   Brug Python 3.11 eller 3.12. Keras 3.15 og Transformers 5.27 kræver Python 3.11 eller nyere. Kursets fastlåste versioner af NumPy 1.26, SciPy 1.13 og pandas 2.2.2 har ikke færdigbyggede pakker til Python 3.13 eller nyere, selvom nyere TensorFlow-versioner understøtter det.
   ```bash
   python --version
   ```

### 3. Jupyter er ikke installeret

**Baggrund:** Notesbøger er en central del af læringsmaterialet.

**Symptomer:**
- Fejl: `jupyter: command not found`
- Notesbøger starter ikke

**Mulige årsager:**
- Jupyter er ikke installeret

**Løsninger:**
1. **Installer Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   eller, hvis du bruger Anaconda:
   ```bash
   conda install notebook
   ```
2. **Start Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflikter mellem afhængighedsversioner

**Baggrund:** Projekter kan gå i stykker, hvis pakkeversionerne ikke passer sammen.

**Symptomer:**
- Fejl eller advarsler om inkompatible versioner

**Mulige årsager:**
- Forældede eller modstridende Python-pakker

**Løsninger:**
1. **Installer i et rent miljø.**  
   Slet den gamle venv/conda-miljøet, og opret et nyt.
2. **Brug præcise versioner.**  
   Kør altid:
   ```bash
   pip install -r requirements.txt
   ```
   Hvis dette mislykkes, skal du installere manglende pakker manuelt som beskrevet i README.
3. **`No module named 'importlib_resources'` når en notesbog kalder `tfds.load`.**
   `tensorflow-datasets` importerer denne pakke, men angiver den kun for Python-versioner under 3.9. De opdaterede krav til kurset og NLP med TensorFlow angiver den begge. Geninstaller disse krav, eller kør:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` når du importerer `tensorflow_datasets`.**
   Ældre kursusmiljøer brugte TensorFlow 2.17, som holdt protobuf under version 5 og var i konflikt med metadataene for nyere TensorFlow Datasets. Opret et nyt miljø med den opdaterede `requirements.txt`, i stedet for kun at opgradere protobuf. TensorFlow forbliver nu på 2.21, så det passer til Binders `tensorflow-text==2.21.1`; de separate NLP-krav holder også `tf-keras` på 2.21. Opdater ikke én af disse til 2.22 alene.
5. **`ValueError: NoneType copy mode not allowed` når du gemmer en Keras-model.**
   Keras 3.16 videregiver `copy=None` til NumPy, når vægte gemmes, men kursets NumPy 1.26 understøtter ikke denne argumentværdi. Kravene fastlåser Keras 3.15, som gemmer og genindlæser modeller med NumPy 1.26. Geninstaller de opdaterede krav i stedet for at ændre NumPy i et eksisterende kursusmiljø.

---

## Konfigurationsproblemer

### 5. Miljøvariabler er ikke angivet

**Baggrund:** Nogle moduler kan kræve nøgler, tokens eller konfigurationsindstillinger.

**Symptomer:**
- Fejl: `KeyError` eller advarsler om manglende konfiguration

**Mulige årsager:**
- Påkrævede miljøvariabler er ikke angivet

**Løsninger:**
1. **Se efter `.env.example` eller lignende filer.**
2. **Opret en `.env` fil, og udfyld de påkrævede værdier.**
3. **Genindlæs terminalen eller IDE'en, når du har angivet miljøvariablerne.**

---

## Kørsel af notesbøger

### 6. Notesbogen vil ikke åbne eller køre

**Baggrund:** Jupyter-notesbøger skal konfigureres korrekt.

**Symptomer:**
- Notesbogen starter ikke
- Browseren åbner ikke automatisk

**Mulige årsager:**
- Jupyter er ikke installeret
- Problemer med browserkonfigurationen

**Løsninger:**
1. **Installer Jupyter (se Installationsproblemer ovenfor).**
2. **Åbn notesbøger manuelt.**
   - Kopiér URL'en fra terminalen (f.eks. `http://localhost:8888/?token=...`) og indsæt den i browseren.

### 7. Kernen går ned eller fryser

**Baggrund:** Notesbogens kerne kan gå ned på grund af ressourcebegrænsninger eller kodefejl.

**Symptomer:**
- Kernen stopper eller genstarter gentagne gange
- Fejl om utilstrækkelig hukommelse

**Mulige årsager:**
- Store datasæt
- Inkompatibel kode eller pakker

**Løsninger:**
1. **Genstart kernen.**  
   Brug knappen "Genstart kerne" i Jupyter.
2. **Kontrollér hukommelsesforbruget.**  
   Luk programmer, du ikke bruger.
3. **Kør notesbøger på cloudplatforme.**  
   Brug [Google Colab](https://colab.research.google.com/) eller [notesbøger i Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problemer med ydeevnen

### 8. Notesbøger kører langsomt

**Baggrund:** Nogle AI-opgaver kræver betydelig hukommelse og CPU-kraft.

**Symptomer:**
- Langsom kørsel
- Den bærbare computers blæser larmer

**Mulige årsager:**
- Store datasæt eller modeller
- Begrænsede systemressourcer

**Løsninger:**
1. **Brug en cloudplatform.**
   - Upload notesbogen til Colab, eller kør den i Azure Machine Learning-notesbøger.
2. **Reducer størrelsen på datasættet.**
   - Brug eksempeldata til øvelser.
3. **Luk unødvendige programmer.**
   - Frigør systemets RAM.

### 9. En TensorFlow-notesbog ser ud til at sidde fast under en konvolution

**Baggrund:** TensorFlow kan bruge Intels oneDNN-bibliotek til at gøre nogle operationer på en CPU hurtigere. Det er slået til som standard, og TensorFlow udskriver en linje, der begynder med `oneDNN custom operations are on` ved opstart.

**Symptomer:**
- En celle, der kører et konvolutionsnetværk på CPU'en, for eksempel den første forudsigelse med VGG16 i `AdversarialCat_TF` notesbogen i lektionen om transfer learning, kører i mange minutter, mens en eller to CPU-kerner er belastede
- Den samme celle afsluttes på få sekunder på en anden computer

**Mulige årsager:**
- På den ene Windows-computer, hvor vi målte dette, brugte TensorFlow 2.22.0 281 sekunder på den første VGG16-forudsigelse med standardindstillingen og 0,5 sekunder med oneDNN slået fra. Vi ved ikke, hvilke processorer og TensorFlow-versioner der er berørt, så prøv dette som en mulig løsning, ikke som en fast regel.
- En langsom første import eller en model, der stadig downloades. Det er et andet problem: vent først, til overførslen er færdig.

**Løsninger:**
1. **Stop notesbogen, og genstart kernen.**
2. **Slå oneDNN fra, før TensorFlow importeres.** Indsæt disse linjer i den første celle, før den første `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Hvis TensorFlow allerede er importeret i denne kerne, skal du først genstarte kernen, da indstillingen kun læses én gang.
3. **Lad det være, hvis dine notesbøger kører med normal hastighed.** De to indstillinger udfører beregningerne i forskellig rækkefølge, så de viste tal kan afvige en smule.

---

## Problemer med lærebogens websted

### 10. Et kapitel indlæses ikke

**Baggrund:** Den online lærebog viser lektioner og kapitler.

**Symptomer:**
- Et kapitel (f.eks. Transformers/BERT) mangler eller åbner ikke

**Kendt problem:**  
- [Problem #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. kan ikke åbnes på lærebogens websted.” Skyldes en fejl i filnavnet (`READMEtransformers.md` i stedet for `README.md`).

**Løsninger:**
1. **Kontrollér, om der er fejl ved omdøbning af filer.**  
   Hvis du bidrager, skal du sikre dig, at kapitelfilerne hedder `README.md`.
2. **Indberet manglende filer.**  
   Opret et GitHub-issue med kapitlets navn og oplysninger om fejlen.

---

## Problemer med at bidrage

### 11. PR accepteres ikke, eller builds mislykkes

**Baggrund:** Bidrag skal bestå testene og følge retningslinjerne.

**Symptomer:**
- Pull request afvist
- Fejl i CI/CD-pipeline

**Mulige årsager:**
- Testfejl
- Kodestandarder følges ikke

**Løsninger:**
1. **Læs retningslinjerne for bidrag.**
   - Følg arkivets [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Kør testene lokalt, før du pusher.**
3. **Kontrollér reglerne for linting eller kravene til formatering.**

---

## Ofte stillede spørgsmål

### Hvor finder jeg hjælp til specifikke moduler?
- Hvert modul har normalt sin egen README. Start dér for at få tips til opsætning og brug.

### Hvordan indberetter jeg en fejl eller foreslår en funktion?
- [Opret et GitHub-issue](https://github.com/microsoft/AI-For-Beginners/issues/new) med en tydelig beskrivelse og trin til at genskabe problemet.

### Kan jeg bede om hjælp, hvis mit problem ikke er nævnt?
- Ja! Søg først i eksisterende issues, og opret et nyt issue, hvis du ikke finder dit problem.

---

## Få hjælp

- **Se issues:** [GitHub-issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **Stil spørgsmål:** Brug GitHub Discussions, eller opret et issue.
- **Fællesskab:** Se arkivets links for chat-/og forum-muligheder.

---

_Senest opdateret: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->