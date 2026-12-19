# Feilsøkingsveiledning for AI-For-Beginners

Denne veiledningen hjelper deg med å løse vanlige problemer du kan støte på når du bruker eller bidrar til [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) -arkivet. Hvert problem omfatter bakgrunn, symptomer, forklaringer og trinnvise løsninger.

---

## Innholdsfortegnelse

- [Generelle problemer](#general-issues)
- [Installasjonsproblemer](#installation-issues)
- [Konfigurasjonsproblemer](#configuration-issues)
- [Kjøre notatbøker](#running-notebooks)
- [Ytelsesproblemer](#performance-problems)
- [Problemer med læreboknettstedet](#textbook-website-problems)
- [Problemer med bidrag](#contributing-issues)
- [Vanlige spørsmål](#faq)
- [Få hjelp](#getting-help)

---

## Generelle problemer

### 1. Arkivet klones ikke riktig

**Bakgrunn:** Klonefunksjonen lar deg kopiere arkivet til maskinen din.

**Symptomer:**
- Feil: `fatal: repository not found`
- Feil: `Permission denied (publickey)`

**Mulige årsaker:**
- Feil URL til arkivet
- Utilstrekkelige tillatelser
- SSH-nøkler er ikke konfigurert

**Løsninger:**
1. **Kontroller URL-en til arkivet.**  
   Bruk HTTPS-URL-en:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Bytt til HTTPS hvis SSH ikke fungerer.**  
   Hvis du ser `Permission denied (publickey)`, bruk HTTPS-lenken ovenfor i stedet for SSH.
3. **Konfigurer SSH-nøkler (valgfritt).**  
   Hvis du vil bruke SSH, følger du [GitHubs veiledning for SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Installasjonsproblemer

### 2. Problemer med Python-miljøet

**Bakgrunn:** Arkivet bruker Python og ulike biblioteker.

**Symptomer:**
- Feil: `ModuleNotFoundError: No module named '<package>'`
- Importfeil når du kjører skript eller notatbøker

**Mulige årsaker:**
- Avhengigheter er ikke installert
- Feil Python-versjon

**Løsninger:**
1. **Sett opp et virtuelt miljø.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Installer avhengighetene.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Kontroller Python-versjonen.**  
   Bruk Python 3.11 eller 3.12. Keras 3.15 og Transformers 5.27 krever Python 3.11 eller nyere. De fastlåste versjonene av NumPy 1.26, SciPy 1.13 og pandas 2.2.2 i kurset har ikke ferdige pakker for Python 3.13 eller nyere, selv om nyere TensorFlow-versjoner støtter det.
   ```bash
   python --version
   ```

### 3. Jupyter er ikke installert

**Bakgrunn:** Notatbøker er en viktig læringsressurs.

**Symptomer:**
- Feil: `jupyter: command not found`
- Notatbøker starter ikke

**Mulige årsaker:**
- Jupyter er ikke installert

**Løsninger:**
1. **Installer Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   eller, hvis du bruker Anaconda:
   ```bash
   conda install notebook
   ```
2. **Start Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflikter mellom avhengighetsversjoner

**Bakgrunn:** Prosjekter kan slutte å fungere hvis pakkeversjonene ikke passer sammen.

**Symptomer:**
- Feil eller advarsler om inkompatible versjoner

**Mulige årsaker:**
- Gamle eller motstridende Python-pakker

**Løsninger:**
1. **Installer i et rent miljø.**  
   Slett det gamle venv/conda-miljøet og opprett et nytt.
2. **Bruk nøyaktige versjoner.**  
   Kjør alltid:
   ```bash
   pip install -r requirements.txt
   ```
   Hvis dette mislykkes, installerer du manglende pakker manuelt som beskrevet i README.
3. **`No module named 'importlib_resources'` når en notatbok kaller `tfds.load`.**
   `tensorflow-datasets` importerer denne pakken, men oppgir den bare for Python-versjoner under 3.9. De oppdaterte kravene for kurset og NLP med TensorFlow oppgir den begge. Installer disse kravene på nytt, eller kjør:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` når du importerer `tensorflow_datasets`.**
   Eldre kursmiljøer brukte TensorFlow 2.17, som holdt protobuf under versjon 5 og var i konflikt med metadataene for nyere TensorFlow Datasets. Opprett et nytt miljø med den oppdaterte `requirements.txt`, i stedet for å oppgradere protobuf alene. TensorFlow holdes nå på 2.21 for å samsvare med Binders `tensorflow-text==2.21.1`; de separate NLP-kravene holder også `tf-keras` på 2.21. Ikke oppdater noen av disse til 2.22 alene.
5. **`ValueError: NoneType copy mode not allowed` når du lagrer en Keras-modell.**
   Keras 3.16 sender `copy=None` til NumPy når vekter lagres, men NumPy 1.26 i kurset støtter ikke denne argumentverdien. Kravene låser Keras til 3.15, som lagrer og laster inn modeller på nytt med NumPy 1.26. Installer de oppdaterte kravene på nytt i stedet for å endre NumPy i et eksisterende kursmiljø.

---

## Konfigurasjonsproblemer

### 5. Miljøvariabler er ikke angitt

**Bakgrunn:** Noen moduler kan kreve nøkler, tokener eller konfigurasjonsinnstillinger.

**Symptomer:**
- Feil: `KeyError` eller advarsler om manglende konfigurasjon

**Mulige årsaker:**
- Nødvendige miljøvariabler er ikke angitt

**Løsninger:**
1. **Se etter `.env.example` eller lignende filer.**
2. **Opprett en `.env` fil og fyll inn de nødvendige verdiene.**
3. **Last terminalen eller IDE-en på nytt etter at du har angitt miljøvariabler.**

---

## Kjøre notatbøker

### 6. Notatboken åpnes eller kjører ikke

**Bakgrunn:** Jupyter-notatbøker trenger riktig oppsett.

**Symptomer:**
- Notatboken starter ikke
- Nettleseren åpnes ikke automatisk

**Mulige årsaker:**
- Jupyter er ikke installert
- Problemer med nettleserkonfigurasjonen

**Løsninger:**
1. **Installer Jupyter (se Installasjonsproblemer ovenfor).**
2. **Åpne notatbøker manuelt.**
   - Kopier URL-en fra terminalen (for eksempel `http://localhost:8888/?token=...`) og lim den inn i nettleseren.

### 7. Kjernen krasjer eller fryser

**Bakgrunn:** Notatbokskjerner kan krasje på grunn av ressursbegrensninger eller kodefeil.

**Symptomer:**
- Kjernen avsluttes eller starter på nytt gjentatte ganger
- Feil om for lite minne

**Mulige årsaker:**
- Store datasett
- Inkompatibel kode eller pakker

**Løsninger:**
1. **Start kjernen på nytt.**  
   Bruk knappen «Start kjernen på nytt» i Jupyter.
2. **Kontroller minnebruken.**  
   Lukk programmer du ikke bruker.
3. **Kjør notatbøker på skyplattformer.**  
   Bruk [Google Colab](https://colab.research.google.com/) eller [notatbøker i Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Ytelsesproblemer

### 8. Notatbøker kjører sakte

**Bakgrunn:** Noen AI-oppgaver krever mye minne og CPU-kraft.

**Symptomer:**
- Langsom kjøring
- Viften på den bærbare datamaskinen går høyt

**Mulige årsaker:**
- Store datasett eller modeller
- Begrensede systemressurser

**Løsninger:**
1. **Bruk en skyplattform.**
   - Last opp notatboken til Colab, eller kjør den i Azure Machine Learning-notatbøker.
2. **Reduser størrelsen på datasettet.**
   - Bruk eksempeldata til øving.
3. **Lukk unødvendige programmer.**
   - Frigjør systemminne.

### 9. En TensorFlow-notatbok ser ut til å stå fast under en konvolusjon

**Bakgrunn:** TensorFlow kan bruke Intels oneDNN-bibliotek for å gjøre enkelte operasjoner raskere på en CPU. Det er slått på som standard, og TensorFlow skriver ut en linje som begynner med `oneDNN custom operations are on` når den starter.

**Symptomer:**
- En celle som kjører et konvolusjonelt nettverk på CPU-en, for eksempel den første prediksjonen med VGG16 i `AdversarialCat_TF` notatboken i leksjonen om overføringslæring, kjører i mange minutter mens én eller to CPU-kjerner er opptatt
- Den samme cellen fullføres på sekunder på en annen datamaskin

**Mulige årsaker:**
- På den ene Windows-datamaskinen der vi målte dette, brukte TensorFlow 2.22.0 281 sekunder på den første VGG16-prediksjonen med standardinnstillingen, og 0,5 sekunder med oneDNN slått av. Vi vet ikke hvilke prosessorer og TensorFlow-versjoner dette påvirker, så prøv dette hvis du vil, men ikke betrakt det som en fast regel.
- En treg første import eller en modell som fremdeles lastes ned. Dette er et annet problem: vent først til nedlastingen er fullført.

**Løsninger:**
1. **Stopp notatboken og start kjernen på nytt.**
2. **Slå av oneDNN før TensorFlow importeres.** Legg disse linjene i den første cellen, før den første `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Hvis TensorFlow allerede er importert i denne kjernen, må du starte kjernen på nytt først, siden innstillingen bare leses én gang.
3. **La det være som det er hvis notatbøkene dine kjører med normal hastighet.** De to innstillingene utfører beregningene i ulik rekkefølge, så tallene du ser, kan avvike litt.

---

## Problemer med læreboknettstedet

### 10. Et kapittel lastes ikke inn

**Bakgrunn:** Den nettbaserte læreboken viser leksjoner og kapitler.

**Symptomer:**
- Et kapittel (for eksempel Transformers/BERT) mangler eller åpnes ikke

**Kjent problem:**  
- [Problem #303](https://github.com/microsoft/AI-For-Beginners/issues/303): «18 Transformers. BERT kan ikke åpnes på læreboknettstedet.» Skyldes en feil i filnavnet (`READMEtransformers.md` i stedet for `README.md`).

**Løsninger:**
1. **Se etter feil ved endring av filnavn.**  
   Hvis du bidrar, må du sørge for at kapittelfilene har navnene `README.md`.
2. **Rapporter manglende filer.**  
   Opprett et GitHub-issue med kapittelnavnet og detaljer om feilen.

---

## Problemer med bidrag

### 11. Pull-forespørselen godtas ikke, eller byggingen mislykkes

**Bakgrunn:** Bidrag må bestå tester og følge retningslinjene.

**Symptomer:**
- Pull-forespørsel avvist
- Feil i/CI/CD-pipeline

**Mulige årsaker:**
- Tester som mislykkes
- Retningslinjene for koding følges ikke

**Løsninger:**
1. **Les retningslinjene for bidrag.**
   - Følg arkivets [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Kjør tester lokalt før du sender endringene.**
3. **Kontroller reglene for linting eller formateringskrav.**

---

## Vanlige spørsmål

### Hvor finner jeg hjelp til bestemte moduler?
- Hver modul har vanligvis sin egen README. Begynn der for å finne tips om oppsett og bruk.

### Hvordan rapporterer jeg en feil eller foreslår en funksjon?
- [Opprett et GitHub-issue](https://github.com/microsoft/AI-For-Beginners/issues/new) med en tydelig beskrivelse og trinn for å gjenskape problemet.

### Kan jeg be om hjelp hvis problemet mitt ikke er oppført?
- Ja! Søk først i eksisterende saker, og opprett en ny sak hvis du ikke finner problemet ditt.

---

## Få hjelp

- **Se gjennom saker:** [GitHub Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **Still spørsmål:** Bruk GitHub Discussions eller opprett et issue.
- **Fellesskap:** Se arkivets lenker til chat/og forumalternativer.

---

_Sist oppdatert: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->