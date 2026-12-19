# Herkenning van benoemde entiteiten

Tot nu toe hebben we ons vooral gericht op één NLP-taak: classificatie. Er zijn echter ook andere NLP-taken die met neurale netwerken kunnen worden uitgevoerd. Een van die taken is **[herkenning van benoemde entiteiten](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), waarbij specifieke entiteiten in tekst worden herkend, zoals plaatsen, persoonsnamen, datum- en tijdsintervallen, chemische formules enzovoort.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Voorbeeld van het gebruik van NER

Stel dat je een natuurlijke-taalchatbot wilt ontwikkelen, vergelijkbaar met een spraakassistent zoals Amazon Alexa. Intelligente chatbots werken door *te begrijpen* wat de gebruiker wil, door tekstclassificatie uit te voeren op de ingevoerde zin. Het resultaat van deze classificatie wordt de zogenaamde **intentie**, genoemd, die bepaalt wat een chatbot moet doen.

<img alt="Bot NER" src="../../../../../translated_images/nl/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Afbeelding door de auteur

Een gebruiker kan echter als onderdeel van de zin bepaalde parameters opgeven. Wanneer iemand bijvoorbeeld naar het weer vraagt, kan diegene een locatie of datum opgeven. Een bot moet die entiteiten kunnen begrijpen en de parameterplaatsen dienovereenkomstig invullen voordat de actie wordt uitgevoerd. Dat is precies waar NER van pas komt.

> ✅ Een ander voorbeeld is [het analyseren van wetenschappelijke medische artikelen](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Een van de belangrijkste dingen waar we naar moeten zoeken, zijn specifieke medische termen, zoals ziekten en medische stoffen. Een klein aantal ziekten kan waarschijnlijk met zoeken op deelreeksen worden gevonden, maar voor complexere entiteiten, zoals chemische verbindingen en medicijnnamen, is een complexere aanpak nodig.

## NER als tokenclassificatie

NER-modellen zijn in wezen **tokenclassificatiemodellen**, omdat we voor elk invoertoken moeten bepalen of het bij een entiteit hoort en, zo ja, tot welke entiteitsklasse het behoort.

Bekijk de volgende titel van een artikel:

**Regurgitatie van de tricuspidalisklep** en **lithiumcarbonaat** **toxiciteit** bij een pasgeboren baby.

De entiteiten zijn hier:

* Regurgitatie van de tricuspidalisklep is een ziekte (`DIS`)
* Lithiumcarbonaat is een chemische stof (`CHEM`)
* Toxiciteit is ook een ziekte (`DIS`)

Merk op dat één entiteit meerdere tokens kan beslaan. En, zoals in dit geval, moeten we onderscheid maken tussen twee opeenvolgende entiteiten. Daarom worden voor elke entiteit vaak twee klassen gebruikt: één die het eerste token van de entiteit aangeeft (vaak wordt het `B-` voorvoegsel gebruikt, voor **b**eginning (begin),)en een andere voor de voortzetting van een entiteit (`I-`voor **i**nner token (token binnen een entiteit)). We gebruiken ook `O` als klasse voor alle **o**verige tokens. Deze manier van tokens labelen heet [BIO-labeling](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (of IOB). Na het labelen ziet onze titel er als volgt uit:

Token | Label
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### BIO-labels lezen en schrijven

Het `B-` voorvoegsel is wat ons in staat stelt om twee entiteiten van hetzelfde type te onderscheiden die naast elkaar staan, omdat een nieuw `B-` label altijd een nieuwe entiteit begint. Laten we een algemeen voorbeeld bekijken met persoons-, organisatie- (`PER`)en locatie- (`ORG`) entiteiten: (`LOC`) entiteiten:

Token | Label | Opmerking
------|-----|--------
Angela | B-PER | hier begint een nieuwe persoonsentiteit
Merkel | I-PER | ...en gaat verder
bezocht | O | hoort niet bij een entiteit
de | O |
United | B-ORG | hier begint een nieuwe organisatie
Nations | I-ORG | ...en gaat verder
in | O |
New | B-LOC | hier begint een nieuwe locatie
York | I-LOC | ...en gaat verder
. | O |

Van labels teruggaan naar entiteiten is een eenvoudige lus: begin een nieuwe entiteit bij elke `B-X`, breid die uit bij elke `I-X` van hetzelfde type en sluit die af bij `O` (of bij de volgende entiteit). Een model kan een verweesd label opleveren `I-X`: een binnentag zonder voorafgaande entiteit van dat type. Net als bij de standaardbeoordeling van `seqeval`behandelen we die als het begin van een nieuwe entiteit, ook wanneer het entiteitstype verandert:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Als je dit op de bovenstaande tabel toepast, krijg je `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Voor `["met", "Angela", "Merkel", "."]` met labels `O I-PER I-PER O`geeft de decoder terug `[("PER", "Angela Merkel")]`. Vergeleken met de gouden labels `O B-PER I-PER O`, `seqeval` levert een F1-score van 1,0 op: de geretourneerde entiteit en de beoordeelde entiteit komen overeen. Als `I-ORG` volgt `I-PER`, begint die een organisatie in plaats van de persoon voort te zetten.

Het hierboven beschreven schema wordt soms IOB2 genoemd. Je kunt ook *IOB1* (tegenkomen, waarbij `B-` alleen wordt gebruikt om twee aangrenzende entiteiten van hetzelfde type van elkaar te scheiden) en *BIOES* (dat `E-` toevoegt voor het **e**inde van een entiteit en `S-` voor **e**ntiteiten van één token). De ideeën zijn hetzelfde; zorg er gewoon voor dat je tijdens training en evaluatie consequent hetzelfde schema gebruikt.

Omdat we een één-op-éénrelatie tussen tokens en klassen moeten opbouwen, kunnen we een rechtszijdig **many-to-many** neuraal netwerkmodel trainen op basis van deze afbeelding:

![Afbeelding met veelgebruikte terugkerende-neurale-netwerkpatronen.](../../../../../translated_images/nl/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Afbeelding uit [dit blogbericht](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) van [Andrej Karpathy](http://karpathy.github.io/). NER-tokenclassificatiemodellen komen overeen met de meest rechtse netwerkarchitectuur in deze afbeelding.*

## NER-modellen trainen

Omdat een NER-model in wezen een tokenclassificatiemodel is, kunnen we voor deze taak RNN's gebruiken waarmee we al vertrouwd zijn. In dit geval levert elk blok van het terugkerende netwerk een label-ID op. Het [TensorFlow-notebook](NER-TF.ipynb) laat zien hoe je een LSTM voor tokenclassificatie traint.

### Een vooraf getrainde transformer verfijnen

LSTM's zijn een goed beginpunt, maar in de praktijk verfijnen de meeste moderne NER-systemen een vooraf getrainde transformer, zoals [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (zie de [vorige lessen](../18-Transformers/README.md)). Het vooraf getrainde model heeft al veel kennis van de taal, dus een relatief kleine gelabelde dataset en een bescheiden hoeveelheid training zijn voldoende. De aanpak is als volgt:

1. Neem een vooraf getraind model en plaats daar bovenop een kleine classificatielaag voor **elke** uitvoervector van een token (in de [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) bibliotheek is dit `AutoModelForTokenClassification`). Het aantal uitvoerklassen is `2 * (number of entity types) + 1`: één `B-` en één `I-` klasse voor elk entiteitstype, plus `O`.
2. Zet je dataset om in woorden met BIO-labels en tokeniseer deze met de tokenizer van het vooraf getrainde model (hierover meer in de volgende sectie).
3. Train met de gebruikelijke cross-entropieverliesfunctie, berekend voor elk token, en gebruik een kleine leersnelheid (ongeveer `2e-5` tot `5e-5`) gedurende enkele epochs.
4. Evalueer het model met metrieken op entiteitsniveau (zie hieronder) op een achtergehouden dataset en voer het uit op je eigen zinnen.

### Subwoordtokens en labeluitlijning

Er is één praktische complicatie. Transformermodellen werken niet met hele woorden, maar met **subwoordtokens**: : een zeldzaam woord wordt opgesplitst in meerdere delen en speciale tokens zoals `[CLS]` en `[SEP]` worden aan de zin toegevoegd. Daardoor komt het aantal tokens niet langer overeen met het aantal labels op woordniveau! Een algemene BERT-tokenizer splitst bijvoorbeeld het woord `Tricuspid` op in `Tri`, `##cus` en `##pid` (het `##` voorvoegsel markeert dat een woord wordt voortgezet), dus moeten we bepalen wat we met het ene label moeten doen `B-DIS` dat bij dat woord hoort.

De tokenizer helpt ons hierbij: die kan aangeven van welk oorspronkelijk woord elk token afkomstig is (`word_ids()` in Hugging Face-tokenizers). De meest gebruikelijke strategie is:

* geef het label van het woord aan het **eerste** subwoordtoken;
* geef de speciale waarde `-100` aan alle andere tokens (speciale tokens en voortzettingsdelen). Dit is de waarde die de cross-entropieverliesfunctie van PyTorch standaard negeert, zodat deze posities niet bijdragen aan het trainingsverlies en tijdens de evaluatie worden overgeslagen.

Token | Woord | Gebruikt label voor training
------|------|------------------------
[CLS] | *(speciaal)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(speciaal)* | -100

Een andere mogelijkheid is om alle woorddelen te labelen en `B-DIS` te veranderen in `I-DIS` voor de voortzettingsdelen. Welke optie je ook kiest, bij het voorspellen lees je het label van het eerste subwoord als het label van het hele woord. Het [voorbeeldnotebook](NER-PyTorch.ipynb) laat zien hoe je deze uitlijning in de praktijk implementeert.

## NER-modellen evalueren

Hoe weten we of een NER-model goed is? Het eerste idee is om **tokennauwkeurigheid**: te meten: het percentage tokens met het juiste label. Dit getal is helaas erg misleidend, omdat in de meeste teksten verreweg de meeste tokens `O` (zijn; in de populaire dataset CoNLL-2003 is dat meer dan 80%). Een 'model' dat altijd `O` uitvoert, zou een hoge nauwkeurigheid behalen zonder ook maar één entiteit te vinden!

Wat ons echt interesseert, is of we volledige **entiteiten**. hebben gevonden. Bij **evaluatie op entiteitsniveau** telt een voorspelde entiteit alleen als correct als zowel de grenzen *als* het type exact overeenkomen met een echte (gouden) entiteit. Vervolgens kunnen we het volgende tellen:

* **Waar-positieven (TP)**: voorspelde entiteiten die exact overeenkomen met een gouden entiteit;
* **Vals-positieven (FP)**: voorspelde entiteiten die met geen enkele gouden entiteit overeenkomen;
* **Vals-negatieven (FN)**: gouden entiteiten die het model heeft gemist.

Hieruit berekenen we **precisie** = TP / (TP + FP) (hoeveel van de gevonden entiteiten juist zijn), **recall** = TP / (TP + FN) (hoeveel van de echte entiteiten zijn gevonden), en **F1**, , het harmonisch gemiddelde daarvan: 2 * precisie * recall / (precisie + recall).

Laten we bekijken hoe dit werkt voor een korte zin:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Goud | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Voorspeld | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Het model heeft 7 van de 9 tokens goed (78% tokennauwkeurigheid). De gouden entiteiten zijn `Barack Obama` (PER), `Honolulu` (LOC) en `Hawaii` (LOC). Het model heeft `Obama` (PER), `Honolulu` en `Hawaii`gevonden. Alleen de laatste twee zijn exacte overeenkomsten, dus TP = 2, FP = 1 (`Obama`, onjuiste grens), FN = 1 (`Barack Obama`), en precisie = recall = F1 = 2/3 ≈ 0,67. Een grens die er net naast zit, telt als een volledige misser. Daarom zijn scores op entiteitsniveau meestal lager dan tokennauwkeurigheid, maar veel eerlijker.

Je hoeft dit niet zelf te implementeren: de [`seqeval`](https://github.com/chakki-works/seqeval) bibliotheek berekent precisie, recall en F1 op entiteitsniveau uit lijsten met BIO-labels, zowel per entiteitstype als in totaal:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Als je meerdere entiteitstypen hebt, kun je de scores per type op verschillende manieren middelen (*micro* gemiddelde telt alle entiteiten samen; *macro* gemiddelde geeft elk type hetzelfde gewicht). Welke zou je gebruiken als één zeldzaam entiteitstype bijzonder belangrijk is voor je toepassing?

## ✍️ Voorbeeldnotebooks: NER

Ga verder met leren in de volgende notebooks:

* [NER met TensorFlow](NER-TF.ipynb)
* [NER met PyTorch en Transformers](NER-PyTorch.ipynb) - een kleine vooraf getrainde transformer finetunen (DistilBERT) op een subset van CoNLL-2003

Gebruik voor het PyTorch-notebook Python 3.11 of 3.12 in een aparte omgeving, los van de TensorFlow-lessen. Maak vanuit deze map een omgeving met `python -m venv .venv` (controleer `python --version` eerst). Installeer de lespakketten met de opdracht voor jouw besturingssysteem:

| Besturingssysteem | Installatieopdracht |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS of Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Open het notebook in VS Code of je bestaande Jupyter-installatie en selecteer de kernel van deze `.venv` omgeving. Houd de werkmap van het notebook in deze lesmap. De eerste notebookcel voert ook `%pip install -r requirements.txt`uit; er zijn geen verborgen installaties zonder vastgezette versies. Internettoegang is nodig voor de eerste downloads van pakketten, datasets en modellen. Het standaardexperiment gebruikt 2.000 trainingszinnen gedurende 3 epochs en 500 zinnen voor zowel validatie als testen.

In deze les worden NumPy 2 en PyArrow samen vastgezet, omdat de huidige PyArrow-wheels NumPy 2 nodig hebben. Installeer deze stack niet over de Gensim-omgeving van de cursus heen, die NumPy 1 nodig heeft.

**VOLLEDIG UITGEVOERD, 2026-12-12:** alle 17 codecellen zijn met de standaardinstellingen uitgevoerd in Linux Docker op een CPU, met Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 en PyArrow 26.0.1. Het notebook duurde 630,29 seconden (ongeveer 10,5 minuten), met twee rekenthreads en een containerlimiet van vier CPU's. De precisie van de validatie-entiteiten/recall/F1 waren 0,860/0.868/0,864; de F1-score van de testentiteiten was 0,829. De nauwkeurigheid van de validatietokens was 97,7%, tegenover 83,6% wanneer altijd `O`. Dit zijn de resultaten van één run met een vaste seed, geen gegarandeerde scores of hardwarebenchmark. Het voorbeeld met de aangepaste zin classificeerde nog steeds `Eiffel Tower` als een organisatie.

Voer vanuit de hoofdmap van de repository de regressietests voor de decoder uit met `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **VOLLEDIG UITGEVOERD:** alle vier tests zijn geslaagd in dezelfde omgeving. Daarbij zijn zowel het codefragment van deze les als het notebook gecontroleerd tegen `seqeval`. Gebruik de [notebook-harnas](../../../etc/notebook-tests/README.md)om het volledige notebook opnieuw uit te voeren en een uitgevoerde kopie met een JSON-rapport te maken; de uitvoeringsafhankelijkheden ervan staan los van de vereisten voor deze les. Training op native Windows, macOS en GPU is **NIET UITGEVOERD**: deze controle is alleen uitgevoerd op een Linux Docker-CPU. Het TensorFlow-notebook en de optionele challengevarianten zijn niet gewijzigd of opnieuw uitgevoerd.

**Controle van open-gewichtenmodel, 2026-12-12.** Model en tokenizer worden beide geladen `distilbert/distilbert-base-cased` bij revisie `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, met safetensors-gewichten. De [vastgezette modelkaart van de uitgever](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) en de [huidige Transformers-documentatie](https://huggingface.co/docs/transformers/model_doc/distilbert) beschrijven ondersteuning voor tokenclassificatie. De uitgever vermeldt geen datums voor veroudering of uitfasering, dus de levenscyclusdatums en beschikbaarheid over zes maanden zijn **NIET GECONTROLEERD**. Dit is een lokale oefening, geen goedkeuring voor de levenscyclus van een gehost model. Ook de dataset is vastgezet op revisie `3a0c0677d3177b6122fceed3239dda7a5de6a514`; bekijk de [datasetkaart en licentie](https://huggingface.co/datasets/tomaarsen/conll2003) voordat je deze op andere manieren gebruikt.

> **Dataset.** `NER-TF.ipynb` wordt getraind op de Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Het bestand `ner_dataset.csv` staat niet in deze repository: download het van Kaggle en plaats het naast het notebook voordat je het uitvoert.

## Conclusie

Een NER-model is een **tokenclassificatiemodel**, wat betekent dat het kan worden gebruikt voor tokenclassificatie. Dit is een veelvovoorkomende taak in NLP, waarbij specifieke entiteiten in tekst worden herkend, zoals plaatsen, namen, datums en meer.

## 🚀 Uitdaging

Voer de opdracht uit die hieronder is gekoppeld om een model voor herkenning van benoemde entiteiten voor medische termen te trainen en probeer het daarna uit op een andere dataset.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Herhaling en zelfstudie

Lees de blog [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) en volg de sectie Further Reading in dat artikel om je kennis te verdiepen.

## [Opdracht](lab/README.md)

Voor de opdracht bij deze les train je een model voor herkenning van medische entiteiten. Je kunt beginnen met het trainen van een LSTM-model zoals beschreven in deze les en daarna verdergaan met het BERT-transformermodel. Lees [de instructies](lab/README.md) voor alle details.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->