# Felsökningsguide för AI-For-Beginners

Den här guiden hjälper dig att lösa vanliga problem som uppstår när du använder eller bidrar till [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) -arkivet. Varje problem innehåller bakgrund, symtom, förklaringar och stegvisa lösningar.

---

## Innehållsförteckning

- [Allmänna problem](#general-issues)
- [Installationsproblem](#installation-issues)
- [Konfigurationsproblem](#configuration-issues)
- [Köra anteckningsböcker](#running-notebooks)
- [Prestandaproblem](#performance-problems)
- [Problem med lärobokens webbplats](#textbook-website-problems)
- [Problem med att bidra](#contributing-issues)
- [Vanliga frågor](#faq)
- [Få hjälp](#getting-help)

---

## Allmänna problem

### 1. Arkivet klonas inte som det ska

**Bakgrund:** Genom att klona kan du kopiera arkivet till din dator.

**Symtom:**
- Fel: `fatal: repository not found`
- Fel: `Permission denied (publickey)`

**Möjliga orsaker:**
- Felaktig arkiv-URL
- Otillräckliga behörigheter
- SSH-nycklarna är inte konfigurerade

**Lösningar:**
1. **Kontrollera arkivets URL.**  
   Använd HTTPS-URL:en:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Byt till HTTPS om SSH misslyckas.**  
   Om du ser `Permission denied (publickey)`, använd HTTPS-länken ovan i stället för SSH.
3. **Konfigurera SSH-nycklar (valfritt).**  
   Om du vill använda SSH följer du [GitHubs SSH-guide](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Installationsproblem

### 2. Problem med Python-miljön

**Bakgrund:** Arkivet är beroende av Python och olika bibliotek.

**Symtom:**
- Fel: `ModuleNotFoundError: No module named '<package>'`
- Importfel när skript eller anteckningsböcker körs

**Möjliga orsaker:**
- Beroenden är inte installerade
- Fel Python-version

**Lösningar:**
1. **Konfigurera en virtuell miljö.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Installera beroenden.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Kontrollera Python-versionen.**  
   Använd Python 3.11 eller 3.12. Keras 3.15 och Transformers 5.27 kräver Python 3.11 eller senare. Kursens versioner av NumPy 1.26, SciPy 1.13 och pandas 2.2.2 har inga färdigbyggda paket för Python 3.13 eller senare, trots att nyare versioner av TensorFlow stöder det.
   ```bash
   python --version
   ```

### 3. Jupyter är inte installerat

**Bakgrund:** Anteckningsböcker är en central del av kursmaterialet.

**Symtom:**
- Fel: `jupyter: command not found`
- Anteckningsböcker startar inte

**Möjliga orsaker:**
- Jupyter är inte installerat

**Lösningar:**
1. **Installera Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   eller, om du använder Anaconda:
   ```bash
   conda install notebook
   ```
2. **Starta Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflikter mellan beroendeversioner

**Bakgrund:** Projekt kan sluta fungera om paketversionerna inte stämmer överens.

**Symtom:**
- Fel eller varningar om inkompatibla versioner

**Möjliga orsaker:**
- Föråldrade eller inkompatibla Python-paket

**Lösningar:**
1. **Installera i en ren miljö.**  
   Ta bort den gamla venv-miljön/conda-miljön och skapa en ny.
2. **Använd exakta versioner.**  
   Kör alltid:
   ```bash
   pip install -r requirements.txt
   ```
   Om detta misslyckas installerar du saknade paket manuellt enligt beskrivningen i README.
3. **`No module named 'importlib_resources'` när en anteckningsbok anropar `tfds.load`.**
   `tensorflow-datasets` importerar det här paketet men anger att det bara gäller för Python-versioner under 3.9. Både de uppdaterade kraven för kursen och för NLP med TensorFlow listar paketet. Installera om dessa krav eller kör:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` när du importerar `tensorflow_datasets`.**
   Äldre kursmiljöer använde TensorFlow 2.17, som krävde protobuf under version 5 och hamnade i konflikt med metadata för nyare TensorFlow Datasets. Skapa en ny miljö med de uppdaterade `requirements.txt`i stället för att bara uppgradera protobuf. TensorFlow är nu kvar på 2.21 för att matcha Binders `tensorflow-text==2.21.1`; de separata NLP-kraven använder också `tf-keras` med version 2.21. Uppdatera inte någon av dessa separat till 2.22.
5. **`ValueError: NoneType copy mode not allowed` när du sparar en Keras-modell.**
   Keras 3.16 skickar `copy=None` till NumPy när vikter sparas, men kursens NumPy 1.26 stöder inte det argumentvärdet. Kraven låser Keras till version 3.15, som sparar och läser in modeller med NumPy 1.26. Installera om de uppdaterade kraven i stället för att ändra NumPy i en befintlig kursmiljö.

---

## Konfigurationsproblem

### 5. Miljövariabler är inte inställda

**Bakgrund:** Vissa moduler kan kräva nycklar, token eller konfigurationsinställningar.

**Symtom:**
- Fel: `KeyError` eller varningar om att konfiguration saknas

**Möjliga orsaker:**
- Nödvändiga miljövariabler är inte inställda

**Lösningar:**
1. **Leta efter `.env.example` eller liknande filer.**
2. **Skapa en `.env` fil och fyll i de värden som krävs.**
3. **Läs in terminalen eller IDE:n igen efter att du har ställt in miljövariablerna.**

---

## Köra anteckningsböcker

### 6. Anteckningsboken går inte att öppna eller köra

**Bakgrund:** Jupyter-anteckningsböcker kräver rätt konfiguration.

**Symtom:**
- Anteckningsboken startar inte
- Webbläsaren öppnas inte automatiskt

**Möjliga orsaker:**
- Jupyter är inte installerat
- Problem med webbläsarens konfiguration

**Lösningar:**
1. **Installera Jupyter (se Installationsproblem ovan).**
2. **Öppna anteckningsböcker manuellt.**
   - Kopiera URL:en från terminalen (t.ex. `http://localhost:8888/?token=...`) och klistra in den i webbläsaren.

### 7. Kärnan kraschar eller låser sig

**Bakgrund:** Anteckningsbokens kärna kan krascha på grund av resursbegränsningar eller kodfel.

**Symtom:**
- Kärnan avslutas eller startas om upprepade gånger
- Fel om att minnet är slut

**Möjliga orsaker:**
- Stora datamängder
- Inkompatibel kod eller inkompatibla paket

**Lösningar:**
1. **Starta om kärnan.**  
   Använd knappen ”Starta om kärnan” i Jupyter.
2. **Kontrollera minnesanvändningen.**  
   Stäng program som inte används.
3. **Kör anteckningsböcker på molnplattformar.**  
   Använd [Google Colab](https://colab.research.google.com/) eller [anteckningsböcker i Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Prestandaproblem

### 8. Anteckningsböcker körs långsamt

**Bakgrund:** Vissa AI-uppgifter kräver mycket minne och processorkraft.

**Symtom:**
- Långsam körning
- Den bärbara datorns fläkt låter mycket

**Möjliga orsaker:**
- Stora datamängder eller modeller
- Begränsade systemresurser

**Lösningar:**
1. **Använd en molnplattform.**
   - Ladda upp anteckningsboken till Colab eller kör den i Azure Machine Learnings anteckningsböcker.
2. **Minska datamängdens storlek.**
   - Använd exempeldata för att öva.
3. **Stäng onödiga program.**
   - Frigör systemminne.

### 9. En TensorFlow-anteckningsbok verkar ha fastnat vid en konvolution

**Bakgrund:** TensorFlow kan använda Intels oneDNN-bibliotek för att snabba upp vissa operationer på en processor. Det är aktiverat som standard, och TensorFlow skriver ut en rad som börjar med `oneDNN custom operations are on` när det startar.

**Symtom:**
- En cell som kör ett konvolutionsnätverk på processorn, till exempel den första VGG16-prediktionen i `AdversarialCat_TF` anteckningsboken i lektionen om transfer learning, körs i många minuter medan en eller två processorkärnor arbetar hårt
- Samma cell körs klart på några sekunder på en annan dator

**Möjliga orsaker:**
- På den enda Windows-dator där vi mätte detta tog TensorFlow 2.22.0 281 sekunder för den första VGG16-prediktionen med standardinställningen och 0,5 sekunder när oneDNN var avstängt. Vi vet inte vilka processorer och TensorFlow-versioner som påverkas, så se detta som något att prova, inte som en regel.
- En långsam första import eller en modell som fortfarande laddas ned. Det är ett annat problem: vänta först tills nedladdningen är klar.

**Lösningar:**
1. **Stoppa anteckningsboken och starta om kärnan.**
2. **Stäng av oneDNN innan TensorFlow importeras.** Lägg in de här raderna i den första cellen, före den första `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Om TensorFlow redan har importerats i den här kärnan måste du starta om kärnan först, eftersom inställningen bara läses in en gång.
3. **Låt det vara om dina anteckningsböcker körs i normal hastighet.** De två inställningarna utför beräkningarna i olika ordning, så värdena du ser kan skilja sig något.

---

## Problem med lärobokens webbplats

### 10. Ett kapitel läses inte in

**Bakgrund:** Läroboken på nätet visar lektioner och kapitel.

**Symtom:**
- Ett kapitel (t.ex. Transformers/BERT) saknas eller går inte att öppna

**Känt problem:**  
- [Problem #303](https://github.com/microsoft/AI-For-Beginners/issues/303): ”18 Transformers. BERT. går inte att öppna på lärobokens webbplats.” Orsaken är ett felaktigt filnamn (`READMEtransformers.md` i stället för `README.md`).

**Lösningar:**
1. **Kontrollera om filnamnen har ändrats felaktigt.**  
   Om du bidrar, kontrollera att kapitelfilerna har namnen `README.md`.
2. **Rapportera saknade filer.**  
   Skapa ett GitHub-ärende med kapitlets namn och information om felet.

---

## Problem med att bidra

### 11. PR godkänns inte eller byggen misslyckas

**Bakgrund:** Bidrag måste klara tester och följa riktlinjerna.

**Symtom:**
- Pull-begäran avvisas
- Fel i CI/CD-pipeline

**Möjliga orsaker:**
- Tester misslyckas
- Kodningsstandarder följs inte

**Lösningar:**
1. **Läs riktlinjerna för bidrag.**
   - Följ arkivets [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Kör tester lokalt innan du skickar ändringarna.**
3. **Kontrollera regler för lintning och formateringskrav.**

---

## Vanliga frågor

### Var hittar jag hjälp för specifika moduler?
- Varje modul har vanligtvis en egen README. Börja där för information om konfiguration och användning.

### Hur rapporterar jag ett fel eller önskar en funktion?
- [Skapa ett GitHub-ärende](https://github.com/microsoft/AI-For-Beginners/issues/new) med en tydlig beskrivning och steg för att återskapa problemet.

### Kan jag be om hjälp om mitt problem inte finns med i listan?
- Ja! Sök först bland befintliga ärenden. Om du inte hittar ditt problem skapar du ett nytt ärende.

---

## Få hjälp

- **Kontrollera ärenden:** [GitHub-ärenden](https://github.com/microsoft/AI-For-Beginners/issues)
- **Ställ frågor:** Använd GitHub Discussions eller öppna ett ärende.
- **Gemenskap:** Se arkivets länkar för chatt/och forumalternativ.

---

_Senast uppdaterad: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->