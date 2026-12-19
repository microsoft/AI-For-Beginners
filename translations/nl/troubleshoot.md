# Probleemoplossingsgids voor AI-For-Beginners

Deze gids helpt je veelvoorkomende problemen op te lossen die je tegenkomt bij het gebruik van of bijdragen aan de [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repository. Elk probleem bevat achtergrondinformatie, symptomen, uitleg en stapsgewijze oplossingen.

---

## Inhoudsopgave

- [Algemene problemen](#general-issues)
- [Installatieproblemen](#installation-issues)
- [Configuratieproblemen](#configuration-issues)
- [Notebooks uitvoeren](#running-notebooks)
- [Prestatieproblemen](#performance-problems)
- [Problemen met de website van het leerboek](#textbook-website-problems)
- [Problemen bij het bijdragen](#contributing-issues)
- [Veelgestelde vragen](#faq)
- [Hulp krijgen](#getting-help)

---

## Algemene problemen

### 1. De repository wordt niet correct gekloond

**Achtergrond:** Door te klonen kun je de repository naar je computer kopiëren.

**Symptomen:**
- Fout: `fatal: repository not found`
- Fout: `Permission denied (publickey)`

**Mogelijke oorzaken:**
- Onjuiste repository-URL
- Onvoldoende machtigingen
- SSH-sleutels zijn niet geconfigureerd

**Oplossingen:**
1. **Controleer de repository-URL.**  
   Gebruik de HTTPS-URL:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Schakel over op HTTPS als SSH niet werkt.**  
   Als je `Permission denied (publickey)`ziet, gebruik dan de bovenstaande HTTPS-link in plaats van SSH.
3. **SSH-sleutels configureren (optioneel).**  
   Als je SSH wilt gebruiken, volg dan [de SSH-handleiding van GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Installatieproblemen

### 2. Problemen met de Python-omgeving

**Achtergrond:** De repository is afhankelijk van Python en verschillende bibliotheken.

**Symptomen:**
- Fout: `ModuleNotFoundError: No module named '<package>'`
- Importfouten bij het uitvoeren van scripts of notebooks

**Mogelijke oorzaken:**
- Afhankelijkheden zijn niet geïnstalleerd
- Verkeerde Python-versie

**Oplossingen:**
1. **Een virtuele omgeving instellen.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Afhankelijkheden installeren.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Python-versie controleren.**  
   Gebruik Python 3.11 of 3.12. Keras 3.15 en Transformers 5.27 vereisen Python 3.11 of nieuwer. Voor de vastgepinde versies van NumPy 1.26, SciPy 1.13 en pandas 2.2.2 uit de cursus zijn geen kant-en-klare pakketten beschikbaar voor Python 3.13 of nieuwer, hoewel nieuwere TensorFlow-releases dit wel ondersteunen.
   ```bash
   python --version
   ```

### 3. Jupyter is niet geïnstalleerd

**Achtergrond:** Notebooks zijn een essentieel leermiddel.

**Symptomen:**
- Fout: `jupyter: command not found`
- Notebooks starten niet

**Mogelijke oorzaken:**
- Jupyter is niet geïnstalleerd

**Oplossingen:**
1. **Jupyter Notebook installeren.**  
   ```bash
   pip install notebook
   ```
   of, als je Anaconda gebruikt:
   ```bash
   conda install notebook
   ```
2. **Jupyter Notebook starten.**  
   ```bash
   jupyter notebook
   ```

### 4. Conflicten tussen versies van afhankelijkheden

**Achtergrond:** Projecten kunnen vastlopen als pakketversies niet overeenkomen.

**Symptomen:**
- Fouten of waarschuwingen over incompatibele versies

**Mogelijke oorzaken:**
- Verouderde of conflicterende Python-pakketten

**Oplossingen:**
1. **Installeren in een schone omgeving.**  
   Verwijder de oude venv/conda-omgeving en maak een nieuwe aan.
2. **Gebruik exacte versies.**  
   Voer altijd het volgende uit:
   ```bash
   pip install -r requirements.txt
   ```
   Als dit niet werkt, installeer dan de ontbrekende pakketten handmatig zoals beschreven in README.
3. **`No module named 'importlib_resources'` wanneer een notebook `tfds.load`.**
   `tensorflow-datasets` dit pakket importeert, maar het alleen declareert voor Python-versies lager dan 3.9. Zowel de bijgewerkte cursus- als NLP-vereisten voor TensorFlow vermelden het. Installeer die vereisten opnieuw of voer het volgende uit:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` wanneer je `tensorflow_datasets`.**
   importeert. Oudere cursusomgevingen gebruikten TensorFlow 2.17, waarbij protobuf lager dan 5 bleef en conflicteerde met de metadata van nieuwere TensorFlow Datasets-versies. Maak een nieuwe omgeving met de bijgewerkte `requirements.txt`, in plaats van alleen protobuf bij te werken. TensorFlow blijft nu op 2.21 om overeen te komen met de `tensorflow-text==2.21.1`van Binder; ook de afzonderlijke NLP-vereisten houden `tf-keras` op 2.21. Werk een van deze versies niet afzonderlijk bij naar 2.22.
5. **`ValueError: NoneType copy mode not allowed` bij het opslaan van een Keras-model.**
   Keras 3.16 geeft `copy=None` door aan NumPy bij het opslaan van gewichten, maar de NumPy 1.26-versie van de cursus ondersteunt die argumentwaarde niet. De vereisten pinnen Keras 3.15, waarmee modellen met NumPy 1.26 kunnen worden opgeslagen en opnieuw geladen. Installeer de bijgewerkte vereisten opnieuw in plaats van NumPy in een bestaande cursusomgeving te wijzigen.

---

## Configuratieproblemen

### 5. Omgevingsvariabelen zijn niet ingesteld

**Achtergrond:** Sommige modules vereisen mogelijk sleutels, tokens of configuratie-instellingen.

**Symptomen:**
- Fout: `KeyError` of waarschuwingen over ontbrekende configuratie

**Mogelijke oorzaken:**
- Vereiste omgevingsvariabelen zijn niet ingesteld

**Oplossingen:**
1. **Controleer op `.env.example` of vergelijkbare bestanden.**
2. **Maak een `.env` bestand en vul de vereiste waarden in.**
3. **Laad je terminal of IDE opnieuw nadat je de omgevingsvariabelen hebt ingesteld.**

---

## Notebooks uitvoeren

### 6. Notebook wil niet openen of uitvoeren

**Achtergrond:** Jupyter-notebooks moeten correct zijn ingesteld.

**Symptomen:**
- Notebook start niet
- Browser wordt niet automatisch geopend

**Mogelijke oorzaken:**
- Jupyter is niet geïnstalleerd
- Problemen met de browserconfiguratie

**Oplossingen:**
1. **Installeer Jupyter (zie de bovenstaande installatieproblemen).**
2. **Open notebooks handmatig.**
   - Kopieer de URL uit de terminal (bijvoorbeeld `http://localhost:8888/?token=...`) en plak deze in je browser.

### 7. Kernel loopt vast of bevriest

**Achtergrond:** Notebok-kernels kunnen crashen door beperkte bronnen of fouten in de code.

**Symptomen:**
- Kernel stopt of start herhaaldelijk opnieuw op
- Fouten wegens onvoldoende geheugen

**Mogelijke oorzaken:**
- Grote datasets
- Incompatibele code of pakketten

**Oplossingen:**
1. **Start de kernel opnieuw.**  
   Gebruik de knop "Kernel opnieuw starten" in Jupyter.
2. **Controleer het geheugengebruik.**  
   Sluit ongebruikte toepassingen.
3. **Voer notebooks uit op cloudplatforms.**  
   Gebruik [Google Colab](https://colab.research.google.com/) of [notebooks in Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Prestatieproblemen

### 8. Notebooks werken traag

**Achtergrond:** Sommige AI-taken vereisen veel geheugen en CPU-capaciteit.

**Symptomen:**
- Trage uitvoering
- De ventilator van de laptop maakt veel lawaai

**Mogelijke oorzaken:**
- Grote datasets of modellen
- Beperkte systeembronnen

**Oplossingen:**
1. **Gebruik een cloudplatform.**
   - Upload de notebook naar Colab of voer deze uit in notebooks van Azure Machine Learning.
2. **Verklein de dataset.**
   - Gebruik voorbeeldgegevens om te oefenen.
3. **Sluit onnodige programma's.**
   - Maak systeemgeheugen vrij.

### 9. Een TensorFlow-notebook lijkt vast te lopen bij een convolutie

**Achtergrond:** TensorFlow kan de oneDNN-bibliotheek van Intel gebruiken om sommige bewerkingen op een CPU te versnellen. Deze functie is standaard ingeschakeld en TensorFlow drukt bij het starten een regel af die begint met `oneDNN custom operations are on` wanneer het wordt gestart.

**Symptomen:**
- Een cel die een convolutioneel netwerk op de CPU uitvoert, bijvoorbeeld de eerste voorspelling van VGG16 in de `AdversarialCat_TF` notebook van de les over transfer learning, duurt vele minuten terwijl een of twee CPU-kernen druk bezig zijn
- Dezelfde cel is op een andere computer binnen enkele seconden klaar

**Mogelijke oorzaken:**
- Op de enige Windows-computer waarop we dit hebben gemeten, had TensorFlow 2.22.0 met de standaardinstelling 281 seconden nodig voor de eerste VGG16-voorspelling, en 0,5 seconden met oneDNN uitgeschakeld. We weten niet welke processors en TensorFlow-versies hierdoor worden getroffen, dus zie dit als iets om uit te proberen en niet als een vaste regel.
- Een trage eerste import of een model dat nog wordt gedownload. Dat is een ander probleem: wacht eerst tot het downloaden is voltooid.

**Oplossingen:**
1. **Stop de notebook en start de kernel opnieuw.**
2. **Schakel oneDNN uit voordat TensorFlow wordt geïmporteerd.** Zet deze regels in de eerste cel, vóór de eerste `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Als TensorFlow al in deze kernel is geïmporteerd, start de kernel dan eerst opnieuw, omdat de instelling maar één keer wordt uitgelezen.
3. **Laat het zo als je notebooks op normale snelheid werken.** Met de twee instellingen worden berekeningen in een andere volgorde uitgevoerd, waardoor de getallen die je ziet iets kunnen verschillen.

---

## Problemen met de website van het leerboek

### 10. Hoofdstuk wordt niet geladen

**Achtergrond:** Het online leerboek toont lessen en hoofdstukken.

**Symptomen:**
- Een hoofdstuk (bijvoorbeeld Transformers/BERT) ontbreekt of wordt niet geopend

**Bekend probleem:**  
- [Probleem #303](https://github.com/microsoft/AI-For-Beginners/issues/303): “18 Transformers. BERT. kan niet worden geopend op de website van het leerboek.” Dit wordt veroorzaakt door een bestandsnaamfout (`READMEtransformers.md` in plaats van `README.md`).

**Oplossingen:**
1. **Controleer op fouten bij het hernoemen van bestanden.**  
   Als je bijdraagt, zorg er dan voor dat de hoofdstukbestanden de naam hebben `README.md`.
2. **Ontbrekende bestanden melden.**  
   Open een GitHub-issue met de hoofdstuknaam en details over de fout.

---

## Problemen bij het bijdragen

### 11. PR niet geaccepteerd of builds mislukken

**Achtergrond:** Bijdragen moeten tests doorstaan en de richtlijnen volgen.

**Symptomen:**
- Pull request afgewezen
- CI/CD-pijplijnfouten

**Mogelijke oorzaken:**
- Tests die mislukken
- De coderingsstandaarden niet volgen

**Oplossingen:**
1. **Lees de richtlijnen voor bijdragen.**
   - Volg de [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Voer tests lokaal uit voordat je wijzigingen pusht.**
3. **Controleer de lintregels of opmaakvereisten.**

---

## Veelgestelde vragen

### Waar kan ik hulp vinden voor specifieke modules?
- Elke module heeft meestal een eigen README. Begin daar voor tips over de installatie en het gebruik.

### Hoe meld ik een bug of vraag ik een functie aan?
- [Open een GitHub-issue](https://github.com/microsoft/AI-For-Beginners/issues/new) met een duidelijke beschrijving en stappen om het probleem te reproduceren.

### Kan ik om hulp vragen als mijn probleem hier niet wordt vermeld?
- Ja! Zoek eerst naar bestaande issues. Als je je probleem niet vindt, maak dan een nieuw issue aan.

---

## Hulp krijgen

- **Bekijk issues:** [GitHub-issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **Stel vragen:** Gebruik GitHub Discussions of open een issue.
- **Community:** Bekijk de repositorylinks voor chat-/en forumopties.

---

_Laatst bijgewerkt: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->