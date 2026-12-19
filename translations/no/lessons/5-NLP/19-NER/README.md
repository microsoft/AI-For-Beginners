# Gjenkjenning av navngitte enheter

Så langt har vi stort sett konsentrert oss om én NLP-oppgave – klassifisering. Det finnes imidlertid også andre NLP-oppgaver som kan utføres med nevrale nettverk. En av disse oppgavene er **[gjenkjenning av navngitte enheter](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), som handler om å gjenkjenne bestemte enheter i tekst, for eksempel steder, personnavn, tidsintervaller, kjemiske formler og så videre.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Eksempel på bruk av NER

Tenk deg at du vil utvikle en naturlig språk-chatbot, som en stemmeassistent som Amazon Alexa. Måten intelligente chatboter fungerer på, er å *forstå* hva brukeren ønsker, ved å klassifisere teksten i inndatasetningen. Resultatet av denne klassifiseringen kalles **intensjon**, som avgjør hva en chatbot skal gjøre.

<img alt="Bot NER" src="../../../../../translated_images/no/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Bilde av forfatteren

En bruker kan imidlertid oppgi noen parametere som en del av uttrykket. Når hun for eksempel spør om været, kan hun angi et sted eller en dato. En bot bør kunne forstå disse enhetene og fylle ut de tilsvarende parameterfeltene før handlingen utføres. Det er nettopp her NER kommer inn.

> ✅ Et annet eksempel er [analyse av vitenskapelige medisinske artikler](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Noe av det viktigste vi må lete etter, er bestemte medisinske termer, som sykdommer og medisinske stoffer. Et lite antall sykdommer kan sannsynligvis hentes ut ved hjelp av delstrengsøk, men mer komplekse enheter, som kjemiske forbindelser og legemiddelnavn, krever en mer avansert tilnærming.

## NER som tokenklassifisering

NER-modeller er i hovedsak **tokenklassifiseringsmodeller**, fordi vi for hvert token i inndataene må avgjøre om det tilhører en enhet eller ikke, og i så fall hvilken enhetsklasse det tilhører.

Se på følgende artikkeltittel:

**Trikuspidalklaffregurgitasjon** og **litiumkarbonat** **toksisitet** hos et nyfødt barn.

Enhetene her er:

* Trikuspidalklaffregurgitasjon er en sykdom (`DIS`)
* Litiumkarbonat er et kjemisk stoff (`CHEM`)
* Toksisitet er også en sykdom (`DIS`)

Legg merke til at én enhet kan omfatte flere token. Og, som i dette tilfellet, må vi skille mellom to enheter som følger etter hverandre. Derfor er det vanlig å bruke to klasser for hver enhet – én som angir det første tokenet i enheten (ofte brukes `B-` prefikset for **b**egynnelse), og en annen for fortsettelsen av en enhet (`I-`, for **i**ndre token). Vi bruker også `O` som klasse for å representere alle **a**ndre token. Slik tokenmerking kalles [BIO-merking](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (eller IOB). Når tittelen er merket, ser den slik ut:

Token | Tagg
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

### Lese og skrive BIO-tagger

Det `B-` prefikset som gjør at vi kan skille mellom to enheter av samme type som står ved siden av hverandre, fordi en ny `B-` tagg alltid starter en ny enhet. La oss se på et generelt eksempel med personer (`PER`), organisasjoner (`ORG`) og steder (`LOC`) som enheter:

Token | Tagg | Kommentar
------|-----|--------
Angela | B-PER | en ny person-enhet begynner her
Merkel | I-PER | ...og fortsetter
visited | O | tilhører ingen enhet
the | O |
United | B-ORG | en ny organisasjon begynner her
Nations | I-ORG | ...og fortsetter
in | O |
New | B-LOC | et nytt sted begynner her
York | I-LOC | ...og fortsetter
. | O |

Det er enkelt å gå fra tagger tilbake til enheter med en løkke: start en ny enhet for hver `B-X`, utvid den for hver `I-X` av samme type, og avslutt den ved `O` (eller ved neste enhet). En modell kan produsere en foreldreløs `I-X`: en innvendig tagg uten en foregående enhet av den typen. I likhet med standardevalueringen i `seqeval`behandler vi den som begynnelsen på en ny enhet, også når enhetstypen endres:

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

Kalles den på tabellen ovenfor, returnerer den `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

For `["met", "Angela", "Merkel", "."]` med taggene `O I-PER I-PER O`returnerer dekoderen `[("PER", "Angela Merkel")]`. Sammenlignet med gulltaggene `O B-PER I-PER O`, `seqeval` gir F1 = 1.0: den returnerte enheten og den evaluerte enheten stemmer overens. Hvis `I-ORG` følger etter `I-PER`, starter den en organisasjon i stedet for å utvide personen.

Skjemaet som er beskrevet ovenfor, kalles noen ganger IOB2. Du kan også støte på *IOB1* (der `B-` bare brukes til å skille mellom to tilstøtende enheter av samme type) og *BIOES* (som legger til `E-` for **s**lutten av en enhet og `S-` for **en**tokensenheter). Prinsippene er de samme; pass bare på å bruke ett skjema konsekvent under trening og evaluering.

Siden vi må bygge en en-til-en-korrespondanse mellom token og klasser, kan vi trene en høyremost **mange-til-mange** nevralt nettverk fra dette bildet:

![Bilde som viser vanlige mønstre for tilbakevendende nevrale nettverk.](../../../../../translated_images/no/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Bilde fra [dette blogginnlegget](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) av [Andrej Karpathy](http://karpathy.github.io/). NER-tokenklassifiseringsmodeller tilsvarer nettverksarkitekturen helt til høyre i dette bildet.*

## Trening av NER-modeller

Siden en NER-modell i hovedsak er en tokenklassifiseringsmodell, kan vi bruke RNN-er som vi allerede kjenner, til denne oppgaven. I dette tilfellet returnerer hver blokk i det tilbakevendende nettverket en tagg-ID. Den [TensorFlow-notatboken](NER-TF.ipynb) viser hvordan man trener en LSTM for tokenklassifisering.

### Finjustering av en forhåndstrent transformer

LSTM-er er et godt utgangspunkt, men i praksis finjusterer de fleste moderne NER-systemer en forhåndstrent transformer, for eksempel [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (se [de forrige leksjonene](../18-Transformers/README.md)). Den forhåndstrente modellen «kjenner» allerede mye til språket, så et forholdsvis lite merket datasett og en moderat mengde trening er nok. Oppskriften er:

1. Ta en forhåndstrent modell og legg et lite klassifiseringslag oppå **hvert** utdatavektor for tokenet (i [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) biblioteket er dette `AutoModelForTokenClassification`). Antallet utdataklasser er `2 * (number of entity types) + 1`: en `B-` og en `I-` klasse for hver enhetstype, pluss `O`.
2. Konverter datasettet til ord med BIO-tagger, og tokeniser det med tokenisereren til den forhåndstrente modellen (mer om dette i neste del).
3. Tren med det vanlige kryssentropitapet beregnet for hvert token, med en liten læringsrate (omtrent `2e-5` til `5e-5`) i noen få epoker.
4. Evaluer modellen med måltall på enhetsnivå (se nedenfor) på et holdt-utenfor-sett, og kjør den på dine egne setninger.

### Undertoken og justering av etiketter

Det finnes én praktisk komplikasjon. Transformermodeller arbeider ikke med hele ord, men med **undertoken**: et sjeldent ord deles opp i flere deler, og spesialtoken som `[CLS]` og `[SEP]` legges til setningen. Dermed stemmer ikke lenger antallet token overens med antallet etiketter på ordnivå! For eksempel deler en generell BERT-tokeniserer opp ordet `Tricuspid` i `Tri`, `##cus` og `##pid` (prefikset `##` markerer at ordet fortsetter), så vi må avgjøre hva vi skal gjøre med den ene etiketten `B-DIS` som hører til dette ordet.

Tokenisereren hjelper oss med dette: den kan fortelle oss hvilket opprinnelig ord hvert token kom fra (`word_ids()` i Hugging Face-tokeniserere). Den vanligste strategien er:

* gi ordets etikett til det **første** undertokenet;
* gi spesialverdien `-100` til alle andre token (spesialtoken og fortsettelsesdeler). Dette er verdien som PyTorchs kryssentropitap ignorerer som standard, så disse posisjonene bidrar ikke til treningstapet og hoppes over under evalueringen.

Token | Ord | Etikett brukt under trening
------|------|------------------------
[CLS] | *(spesial)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(spesial)* | -100

Et annet alternativ er å merke alle delene av ordet og endre `B-DIS` til `I-DIS` for fortsettelsesdelene. Uansett hva du velger, leser du ved prediksjon taggen til det første undertokenet som taggen for hele ordet. Den [eksempelnotatboken](NER-PyTorch.ipynb) viser hvordan denne justeringen implementeres i praksis.

## Evaluering av NER-modeller

Hvordan vet vi om en NER-modell er god? Den første ideen er å måle **token-nøyaktighet**: andelen token med riktig tagg. Dessverre er dette tallet svært misvisende, fordi det store flertallet av token i de fleste tekster er `O` (i det populære CoNLL-2003-datasettet er andelen over 80 %). En «modell» som alltid gir `O` ville oppnå høy nøyaktighet uten å finne én eneste enhet!

Det vi egentlig bryr oss om, er om vi fant hele **enheter**. I **evaluering på enhetsnivå** regnes en predikert enhet som korrekt bare dersom både grensene *og* typen stemmer nøyaktig med en ekte (gullmerket) enhet. Deretter kan vi telle:

* **Sant positive (TP)**: predikerte enheter som stemmer nøyaktig overens med en gullmerket enhet;
* **Falskt positive (FP)**: predikerte enheter som ikke stemmer overens med noen gullmerket enhet;
* **Falskt negative (FN)**: gullmerkede enheter som modellen overså.

Ut fra disse beregner vi **presisjon** = TP / (TP + FP) (hvor mange av de funne enhetene som er riktige), **gjenfinning** = TP / (TP + FN) (hvor mange av de ekte enhetene som ble funnet), og **F1**, som er det harmoniske gjennomsnittet: 2 * presisjon * gjenfinning / (presisjon + gjenfinning).

La oss se hvordan dette fungerer på en kort setning:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Gullmerket | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Predikert | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Modellen får 7 av 9 token riktig (78 % token-nøyaktighet). Gull-enhetene er `Barack Obama` (PER), `Honolulu` (LOC) og `Hawaii` (LOC). Modellen fant `Obama` (PER), `Honolulu` og `Hawaii`. Bare de to siste er helt riktige treff, så TP = 2, FP = 1 (`Obama`, feil grense), FN = 1 (`Barack Obama`), og presisjon = gjenfinning = F1 = 2/3 ≈ 0,67. En litt feil grense regnes som en fullstendig bom, og derfor er resultatene på enhetsnivå vanligvis lavere enn token-nøyaktigheten – og langt mer ærlige.

Du trenger ikke å implementere dette selv: [`seqeval`](https://github.com/chakki-works/seqeval) biblioteket beregner presisjon, gjenfinning og F1 på enhetsnivå fra lister med BIO-tagger, både per enhetstype og samlet:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Hvis du har flere enhetstyper, kan du beregne gjennomsnittet av resultatene for hver type på ulike måter (*mikro* gjennomsnitt teller alle enheter samlet; *makro* gjennomsnitt gir alle typer samme vekt). Hvilket ville du sett på hvis én sjelden enhetstype er særlig viktig for bruksområdet ditt?

## ✍️ Eksempelnotatbøker: NER

Fortsett læringen i følgende notatbøker:

* [NER med TensorFlow](NER-TF.ipynb)
* [NER med PyTorch og Transformers](NER-PyTorch.ipynb) – finjustering av en liten forhåndstrent transformer (DistilBERT) på et delsett av CoNLL-2003

For PyTorch-notatboken bruker du Python 3.11 eller 3.12 i et separat miljø, atskilt fra TensorFlow-leksjonene. Opprett et miljø fra denne mappen med `python -m venv .venv` (sjekk `python --version` først). Installer pakkene for leksjonen med kommandoen som passer til operativsystemet ditt:

| Operativsystem | Installasjonskommando |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS eller Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Åpne notatboken i VS Code eller den eksisterende Jupyter-installasjonen din, og velg kjernen for `.venv` dette miljøet. La notatbokens arbeidskatalog være denne leksjonsmappen. Den første cellen i notatboken kjører også `%pip install -r requirements.txt`; det finnes ingen skjulte installasjoner uten versjonslås. Internett-tilgang kreves for de første nedlastingene av pakker, datasett og modeller. Standardeksperimentet bruker 2 000 treningssetninger i 3 epoker og 500 setninger hver til validering og testing.

Denne leksjonen låser NumPy 2 og PyArrow til kompatible versjoner, fordi de nåværende PyArrow-hjulene krever NumPy 2. Ikke installer denne pakken over Gensim-miljøet for kurset, som trenger NumPy 1.

**EXECUTED-FULL, 2026-12-12:** alle 17 kodecellene ble kjørt med standardinnstillingene i Linux Docker på en CPU, med Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 og PyArrow 26.0.1. Notatboken brukte 630.29 sekunder (omtrent 10,5 minutter), med to beregningstråder og en grense på fire CPU-er i containeren. Presisjonen for entiteter i valideringen/gjenfinningen/og F1 var 0.860/0.868/0.864; F1 for testenheter var 0.829. Nøyaktigheten for valideringstokener var 97.7 %, mot 83.6 % ved alltid å predikere `O`. Dette er resultatene fra én kjøring med fast seed, ikke garanterte poengsummer eller en maskinvarebenchmark. Eksempelet med den egendefinerte setningen klassifiserte fortsatt `Eiffel Tower` som en organisasjon.

Kjør regresjonstestene for dekoderen fra rotmappen til repositoriet med `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** alle fire testene besto i det samme miljøet. De kontrollerer både kodeutdraget i denne leksjonen og notatboken mot `seqeval`. Bruk [notatbokens testverktøy](../../../etc/notebook-tests/README.md)for å gjenta hele notatboken med en kjørt kopi og en JSON-rapport; avhengighetene for kjøringen er separate fra kravene for denne leksjonen. Trening på opprinnelig Windows, macOS og GPU er **IKKE KJØRT**: denne kontrollen ble kun utført på Linux Docker CPU. TensorFlow-notatboken og de valgfrie utfordringsvariantene ble ikke endret eller kjørt på nytt.

**Kontroll av modellen med åpne vekter, 2026-12-12.** Både modellen og tokenizeren lastes inn `distilbert/distilbert-base-cased` ved revisjon `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, med safetensors-vekter. Den [fastlåste modellbeskrivelsen fra utgiveren](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) og [den gjeldende Transformers-dokumentasjonen](https://huggingface.co/docs/transformers/model_doc/distilbert) beskriver støtte for tokenklassifisering. Utgiveren oppgir ingen datoer for avvikling eller utfasing, så datoene for livssyklusen og tilgjengeligheten i seks måneder er **UBEKREFTET**. Dette er en lokal øvelse, ikke en godkjenning av livssyklusen til en driftet modell. Datasettet er også låst til revisjon `3a0c0677d3177b6122fceed3239dda7a5de6a514`; se gjennom [datasettbeskrivelsen og lisensen](https://huggingface.co/datasets/tomaarsen/conll2003) før annen bruk.

> **Datasett.** `NER-TF.ipynb` trenes på Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Filen `ner_dataset.csv` finnes ikke i dette repositoriet: last den ned fra Kaggle og legg den ved siden av notatboken før du kjører den.

## Konklusjon

En NER-modell er en **tokenklassifiseringsmodell**, som betyr at den kan brukes til å utføre tokenklassifisering. Dette er en svært vanlig oppgave innen NLP, som hjelper med å gjenkjenne bestemte entiteter i tekst, blant annet steder, navn, datoer og mer.

## 🚀 Utfordring

Fullfør oppgaven nedenfor for å trene en modell for gjenkjenning av navngitte entiteter innen medisinske termer, og prøv den deretter på et annet datasett.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Repetisjon og selvstudium

Les blogginnlegget [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) og følg delen «Further Reading» i artikkelen for å utdype kunnskapen din.

## [Oppgave](lab/README.md)

I oppgaven for denne leksjonen skal du trene en modell for gjenkjenning av medisinske entiteter. Du kan begynne med å trene en LSTM-modell som beskrevet i denne leksjonen, og deretter gå videre til å bruke BERT-transformermodellen. Les [instruksjonene](lab/README.md) for å få alle detaljene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->