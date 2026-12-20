# Genkendelse af navngivne entiteter

Indtil nu har vi hovedsageligt fokuseret på én NLP-opgave – klassifikation. Der findes dog også andre NLP-opgaver, som kan løses med neurale netværk. En af disse opgaver er **[genkendelse af navngivne entiteter](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), som handler om at genkende bestemte entiteter i tekst, såsom steder, personnavne, dato- og tidsintervaller, kemiske formler osv.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Eksempel på brug af NER

Forestil dig, at du vil udvikle en naturlig sprog-chatbot, der minder om en stemmeassistent som Amazon Alexa. Intelligente chatbots fungerer ved at *forstå* hvad brugeren ønsker, ved at klassificere input-sætningen. Resultatet af denne klassifikation kaldes **intention**, som afgør, hvad en chatbot skal gøre.

<img alt="Bot NER" src="../../../../../translated_images/da/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Billede af forfatteren

En bruger kan dog angive nogle parametre som en del af sætningen. Når hun for eksempel spørger om vejret, kan hun angive et sted eller en dato. En bot skal kunne forstå disse entiteter og udfylde de tilsvarende parameterfelter, inden handlingen udføres. Det er netop her, NER kommer ind i billedet.

> ✅ Et andet eksempel er [analyse af videnskabelige medicinske artikler](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). En af de vigtigste ting, vi skal lede efter, er bestemte medicinske termer såsom sygdomme og medicinske stoffer. Et lille antal sygdomme kan sandsynligvis udtrækkes med søgning efter delstrenge, men mere komplekse entiteter, såsom kemiske forbindelser og lægemiddelnavne, kræver en mere avanceret tilgang.

## NER som tokenklassifikation

NER-modeller er grundlæggende **tokenklassifikationsmodeller**, fordi vi for hvert input-token skal afgøre, om det tilhører en entitet, og i så fald hvilken entitetsklasse det tilhører.

Se på følgende artikeltitel:

**Trikuspidalklapregurgitation** og **lithiumcarbonat** **toksicitet** hos et nyfødt spædbarn.

Entiteterne her er:

* Trikuspidalklapregurgitation er en sygdom (`DIS`)
* Lithiumcarbonat er et kemisk stof (`CHEM`)
* Toksicitet er også en sygdom (`DIS`)

Bemærk, at én entitet kan strække sig over flere tokens. Og som i dette tilfælde skal vi skelne mellem to entiteter, der følger efter hinanden. Derfor bruger man ofte to klasser for hver entitet – én, der angiver entitetens første token (ofte bruges `B-` præfikset for **b**egyndelsen), og en anden for fortsættelsen af en entitet (`I-`, hvor **i**ndertoken). Vi bruger også `O` som klasse til at repræsentere alle **a**ndre tokens. Sådan en tagging af tokens kaldes [BIO-tagging](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (eller IOB). Når titlen er tagget, ser den sådan ud:

Token | Tag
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

### Læsning og skrivning af BIO-tags

Det `B-` præfiks gør det muligt at adskille to entiteter af samme type, der står lige ved siden af hinanden, fordi et nyt `B-` tag altid starter en ny entitet. Lad os se på et eksempel til generelle formål med person- (`PER`), organisations- (`ORG`) og sted- (`LOC`) entiteter:

Token | Tag | Kommentar
------|-----|--------
Angela | B-PER | en ny personentitet begynder her
Merkel | I-PER | ...og fortsætter
besøgte | O | hører ikke til nogen entitet
det | O |
United | B-ORG | en ny organisation begynder her
Nations | I-ORG | ...og fortsætter
i | O |
New | B-LOC | et nyt sted begynder her
York | I-LOC | ...og fortsætter
. | O |

Det er en enkel løkke at gå fra tags tilbage til entiteter: Start en ny entitet ved hver `B-X`, og udvid den ved hver `I-X` af samme type, og afslut den ved `O` (eller ved den næste entitet). En model kan producere et forældreløst `I-X`: et inside-tag uden en forudgående entitet af den type. Som i `seqeval`'s standardevaluering behandler vi det som begyndelsen på en ny entitet, også når entitetstypen ændrer sig:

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

Hvis vi kalder den på tabellen ovenfor, returnerer den `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

For `["met", "Angela", "Merkel", "."]` med tags `O I-PER I-PER O`returnerer afkoderen `[("PER", "Angela Merkel")]`. Sammenlignet med gold-tags `O B-PER I-PER O`, `seqeval` giver F1 = 1.0: Den returnerede entitet og den evaluerede entitet stemmer overens. Hvis `I-ORG` følger efter `I-PER`, starter den en organisation i stedet for at udvide personen.

Skemaet beskrevet ovenfor kaldes undertiden IOB2. Du kan også støde på *IOB1* (hvor `B-` kun bruges til at adskille to tilstødende entiteter af samme type) og *BIOES* (som tilføjer `E-` til **e**ndelsen af en entitet og `S-` til **s**ingle-token-entiteter). Idéerne er de samme; sørg blot for at bruge ét skema konsekvent til træning og evaluering.

Da vi skal opbygge en en-til-en-korrespondance mellem tokens og klasser, kan vi træne en **mange-til-mange** model med neurale netværk ud fra denne illustration:

![Billede, der viser almindelige mønstre for rekurrente neurale netværk.](../../../../../translated_images/da/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Billede fra [dette blogindlæg](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) af [Andrej Karpathy](http://karpathy.github.io/). NER-tokenklassifikationsmodeller svarer til netværksarkitekturen længst til højre på denne illustration.*

## Træning af NER-modeller

Da en NER-model grundlæggende er en tokenklassifikationsmodel, kan vi bruge RNN'er, som vi allerede kender, til denne opgave. I dette tilfælde returnerer hver blok i det rekurrente netværk et tag-id. Den [TensorFlow-notesbog](NER-TF.ipynb) viser, hvordan man træner en LSTM til tokenklassifikation.

### Finjustering af en forudtrænet transformer

LSTM'er er et godt udgangspunkt, men i praksis finjusterer de fleste moderne NER-systemer en forudtrænet transformer som [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (se [de foregående lektioner](../18-Transformers/README.md)). Den forudtrænede model har allerede en stor sprogforståelse, så et forholdsvis lille mærket datasæt og en beskeden mængde træning er nok. Fremgangsmåden er:

1. Tag en forudtrænet model, og tilføj et lille klassifikationslag oven på **hver** tokens outputvektor (i [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) biblioteket hedder dette `AutoModelForTokenClassification`). Antallet af outputklasser er `2 * (number of entity types) + 1`: en `B-` og en `I-` klasse for hver entitetstype, plus `O`.
2. Konvertér dit datasæt til ord med BIO-tags, og tokenisér det med tokeniseringen fra den forudtrænede model (mere om dette i næste afsnit).
3. Træn med det sædvanlige krydsentropitab beregnet for hvert token, og brug en lille læringsrate (omkring `2e-5` til `5e-5`) i nogle få epoker.
4. Evaluér modellen med metrikker på entitetsniveau (se nedenfor) på et hold-out-sæt, og kør den på dine egne sætninger.

### Subword-tokens og justering af labels

Der er én praktisk komplikation. Transformermodeller arbejder ikke med hele ord, men med **subword-tokens**: et sjældent ord opdeles i flere dele, og særlige tokens som `[CLS]` og `[SEP]` føjes til sætningen. Derfor svarer antallet af tokens ikke længere til antallet af labels på ordniveau! For eksempel opdeler en BERT-tokenizer til generelle formål ordet `Tricuspid` i `Tri`, `##cus` og `##pid` (præfikset markerer en fortsættelse af et ord `##` , så vi skal beslutte, hvad vi skal gøre med den ene label)der hører til det ord. `B-DIS` Tokenizeren hjælper os med dette: Den kan fortælle, hvilket oprindeligt ord hvert token stammer fra

i Hugging Face-tokenizers (`word_ids()` . Den mest almindelige strategi er:)giv ordets label til det

* første **subword-token;** giv specialværdien
* til alle andre tokens `-100` specialtokens og fortsættelsesdele (. Det er den værdi, som PyTorchs krydsentropitab ignorerer som standard, så disse positioner bidrager ikke til træningstabet og springes over under evalueringen.)Token

Ord | Label brugt til træning | special
------|------|------------------------
[CLS] | *(Tri)* | -100
Tricuspid | B-DIS | cus
##Tricuspid | pid | -100
##Tricuspid | valve | -100
valve | I-DIS | special
[SEP] | *(En anden mulighed er at give alle ordets dele en label og ændre)* | -100

til `B-DIS` for fortsættelsesdelene. Uanset hvad du vælger, aflæser du ved prædiktion tagget for det første subword som tagget for hele ordet. Den `I-DIS` eksempelnotesbog [viser, hvordan denne justering implementeres i praksis.](NER-PyTorch.ipynb) Evaluering af NER-modeller

## Hvordan ved vi, om en NER-model er god? Den første idé er at måle

tokenpræcision **procentdelen af tokens med det korrekte tag. Desværre er dette tal meget misvisende, fordi langt de fleste tokens i de fleste tekster er**: i det populære CoNLL-2003-datasæt er det mere end 80 % `O` (. En "model", der altid udsender)ville opnå høj præcision uden at finde en eneste entitet `O` Det, vi i virkeligheden interesserer os for, er, om vi fandt hele!

entiteter **Ved**. evaluering på entitetsniveau **tæller en forudsagt entitet kun som korrekt, hvis både dens grænser** og *dens type stemmer nøjagtigt overens med en faktisk* gold- (entitet. Derefter kan vi tælle:) Sande positive

* **TP (forudsagte entiteter, der stemmer nøjagtigt overens med en gold-entitet;)**: Falske positive
* **FP (forudsagte entiteter, der ikke stemmer overens med nogen gold-entitet;)**: Falske negative
* **FN (gold-entiteter, som modellen overså.)**: Ud fra disse beregner vi

præcision **= TP** TP + FP / (hvor mange af de fundne entiteter der er rigtige) (recall), **= TP** TP + FN / (hvor mange af de faktiske entiteter der blev fundet) (, og)F1 **som er deres harmoniske gennemsnit: 2**, præcision * recall * præcision + recall / (Lad os se, hvordan dette fungerer på en kort sætning:).

Token

Barack | Obama | was | born | in | Honolulu | Hawaii | , | Gold | .
------|--------|-------|-----|------|----|----------|---|--------|---
B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O | Forudsagt
O | B-PER | O | O | O | B-LOC | O | B-LOC | O | Modellen får 7 af 9 tokens rigtige

78 % tokenpræcision (. Gold-entiteterne er)PER `Barack Obama` (LOC), `Honolulu` (og) LOC `Hawaii` (. Modellen fandt)PER `Obama` (og), `Honolulu` . Kun de sidste to er nøjagtige match, så TP = 2, FP = 1 `Hawaii`, forkert grænse (`Obama`, FN = 1), og præcision = recall = F1 = 2 (`Barack Obama`)3 ≈ 0,67. En lidt forkert grænse tæller som en fuldstændig fejl, og derfor er resultater på entitetsniveau normalt lavere end tokenpræcision – og meget mere retvisende./Du behøver ikke selv at implementere dette:

biblioteket beregner præcision, recall og F1 på entitetsniveau ud fra lister med BIO-tags, både for hver entitetstype og samlet: [`seqeval`](https://github.com/chakki-works/seqeval) ✅ Hvis du har flere entitetstyper, kan du beregne gennemsnittet af scorerne for hver type på forskellige måder

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> mikro- (*gennemsnittet tæller alle entiteter samlet;* makro- *gennemsnittet giver alle typer samme vægt* . Hvilken ville du vælge, hvis én sjælden entitetstype er særlig vigtig for din anvendelse?)✍️ Eksempelnotesbøger: NER

## Fortsæt din læring i følgende notesbøger:

NER med TensorFlow

* [NER med TensorFlow](NER-TF.ipynb)
* [NER med PyTorch og Transformers](NER-PyTorch.ipynb) - finjustering af en lille forudtrænet transformer (DistilBERT) på et delmængde af CoNLL-2003

Til PyTorch-notesbogen skal du bruge Python 3.11 eller 3.12 i et separat miljø fra TensorFlow-lektionerne. Opret et miljø fra denne mappe med `python -m venv .venv` (kontrollér `python --version` først). Installer lektionspakkerne med kommandoen til dit operativsystem:

| Operativsystem | Installationskommando |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS eller Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Åbn notesbogen i VS Code eller din eksisterende Jupyter-installation, og vælg dette `.venv` miljøs kerne. Behold notesbogens arbejdsmappe i denne lektionsmappe. Den første celle i notesbogen kører også `%pip install -r requirements.txt`; der er ingen skjulte installationer uden versionslåsning. Internetadgang er nødvendig til de første downloads af pakker, datasæt og modeller. Standardeksperimentet bruger 2.000 træningssætninger i 3 epoker og 500 sætninger hver til validering og test.

Denne lektion låser NumPy 2 og PyArrow sammen, fordi de aktuelle PyArrow-hjul kræver NumPy 2. Installer ikke denne pakkeopsætning oven i kursets Gensim-miljø, som kræver NumPy 1.

**FULDT GENNEMFØRT, 2026-12-12:** alle 17 kodeceller blev kørt med standardindstillingerne i Linux Docker på en CPU med Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 og PyArrow 26.0.1. Notesbogen tog 630,29 sekunder (ca. 10,5 minutter), med to beregningstråde og en grænse på fire CPU'er for containeren. Præcisionen for valideringsentiteter/genkaldelse/F1 var 0,860/0.868/0,864; testens entitets-F1 var 0,829. Valideringens token-nøjagtighed var 97,7 % mod 83,6 % ved altid at forudsige `O`. Dette er resultaterne fra én seedet kørsel, ikke garanterede resultater eller en hardwarebenchmark. Eksemplet med den brugerdefinerede sætning klassificerede stadig fejlagtigt `Eiffel Tower` som en organisation.

Kør dekoderens regressionstests fra arkivets rodmappe med `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **FULDT GENNEMFØRT:** alle fire tests bestod i det samme miljø og kontrollerede både uddraget fra denne lektion og notesbogen i forhold til `seqeval`. Brug [notesbogens testværktøj](../../../etc/notebook-tests/README.md)til at gentage hele notesbogen med en gennemført kopi og en JSON-rapport; dens afhængigheder til kørsel er separate fra kravene til denne lektion. Træning på indbygget Windows, macOS og GPU er **IKKE KØRT**: denne kontrol brugte kun Linux Docker på CPU. TensorFlow-notesbogen og de valgfrie udfordringsvarianter blev ikke ændret eller kørt igen.

**Kontrol af open-weight-model, 2026-12-12.** Både modellen og tokenizeren indlæses `distilbert/distilbert-base-cased` ved revision `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, med safetensors-vægte. Den [udgiverens fastlåste modelkort](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) og [den aktuelle Transformers-dokumentation](https://huggingface.co/docs/transformers/model_doc/distilbert) beskriver understøttelse af tokenklassifikation. Udgiveren angiver ingen datoer for udfasning eller tilbagetrækning, så livscyklusdatoer og tilgængelighed i seks måneder er **IKKE BEKRÆFTET**. Dette er en lokal øvelse, ikke en godkendelse af en hostet models livscyklus. Datasættet er også fastlåst til revision `3a0c0677d3177b6122fceed3239dda7a5de6a514`; gennemgå dets [datasætkort og licens](https://huggingface.co/datasets/tomaarsen/conll2003) før anden brug.

> **Datasættet.** `NER-TF.ipynb` træner på Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Filen `ner_dataset.csv` findes ikke i dette arkiv: download den fra Kaggle, og placér den ved siden af notesbogen, før du kører den.

## Konklusion

En NER-model er en **tokenklassifikationsmodel**, hvilket betyder, at den kan bruges til tokenklassifikation. Det er en meget almindelig opgave inden for NLP, der hjælper med at genkende bestemte entiteter i tekst, herunder steder, navne, datoer og mere.

## 🚀 Udfordring

Gennemfør opgaven, der er linket nedenfor, for at træne en model til genkendelse af navngivne entiteter inden for medicin, og prøv den derefter på et andet datasæt.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Gennemgang og selvstudium

Læs blogindlægget [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) og følg afsnittet Further Reading i artiklen for at uddybe din viden.

## [Opgave](lab/README.md)

I opgaven til denne lektion skal du træne en model til genkendelse af medicinske entiteter. Du kan begynde med at træne en LSTM-model som beskrevet i denne lektion og derefter gå videre til at bruge BERT-transformermodellen. Læs [instruktionerne](lab/README.md) for at få alle detaljerne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->