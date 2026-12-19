# Vergelijk embeddings met een lokaal model

Welkom! Deze optionele extra hoort bij [les 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Hiermee kun je een **embeddingmodel** (een model dat een zin omzet in een lijst getallen) uitproberen op je eigen computer met Foundry Local. Voor de vereiste route heb je geen account, sleutel of betaling nodig, en er wordt pas een model gedownload nadat je daarvoor toestemming geeft.

Je vergelijkt twee manieren om te meten hoe vergelijkbaar twee zinnen zijn. De eerste is een eenvoudige **bag-of-words** waarbij alleen gedeelde woorden worden geteld. De tweede is een echt embeddingmodel. Beide worden beoordeeld aan de hand van dezelfde 20 verzonnen vragen voor cursusondersteuning, zodat je zelf kunt zien waar elke methode tekortschiet.

Geen van de andere lessen is afhankelijk van deze les, dus je kunt deze nu overslaan en ernaar terugkeren wanneer je wilt.

## Wat je leert

* Hoe je tekst omzet in vectoren met een lokaal embeddingmodel, en hoe een vector van 1024 getallen eruitziet
* Hoe je de overeenkomst tussen twee teksten meet met **cosinusovereenkomst**
* Hoe je in een paar regels Python een bag-of-words-baseline bouwt, zodat je iets hebt om het embeddingmodel mee te vergelijken
* Hoe je een methode beoordeelt met **nearest neighbour, leave one out**, en waarom een score een *noemer* ("15 van de 20", niet alleen een percentage)
* Hoe je met de hand één fout antwoord leest en bepaalt wie de fout heeft gemaakt: de methode, het label of de gegevens

## Een paar woorden

| Woord | Wat het hier betekent |
|---|---|
| embedding | een lijst getallen die de betekenis van een tekst weergeeft en door een model is gemaakt |
| vector | een willekeurige lijst getallen; hier 1024 getallen voor de embedding en 232 woordfrequenties voor de bag-of-words |
| cosinusovereenkomst | een getal van -1 tot 1 dat aangeeft hoe sterk twee vectoren in dezelfde richting wijzen; hoger betekent meer overeenkomst |
| bag of words | tellen hoe vaak elk woord voorkomt en de volgorde negeren |
| nearest neighbour | het meest vergelijkbare *andere* item |
| leave one out | elke vraag wordt vergeleken met de andere 19, nooit met zichzelf |
| gold label | het antwoord dat we als juist hebben vastgesteld voordat een methode de vraag zag |
| noemer | het totaal waar een score op gebaseerd is: bij "15 van de 20" is de noemer 20 |
| alias | de korte naam van een model in de Foundry Local-catalogus |

## Voordat je begint

| Wat je nodig hebt | Details |
|---|---|
| Python | 3.11 tot en met 3.14, het bereik dat de vastgepinde SDK aangeeft |
| Schijfruimte | ongeveer 300 MB voor de Python-pakketten, plus 495 MB om het model te downloaden (in onze uitvoering nam het 511 MB schijfruimte in beslag) |
| Geheugen | het script gebruikte tijdens onze uitvoering op zijn piek ongeveer 1,6 GB (1556 MB) |
| Tijd | reken op een paar minuten. In onze uitvoeringen duurde het omzetten van de 36 zinnen naar embeddings op de CPU 32 tot 53 seconden, en duurde het hele script 37 tot 58 seconden als het model al was gedownload |
| Account, sleutel of betaling | geen |
| Getest op | Een Windows 11 x64-laptop, met het model op de CPU (zie Platformverschillen) |

Als je Python voor de cursus nog niet hebt ingesteld, begin dan met [De code uitvoeren](../../0-course-setup/how-to-run.md).

## Installeren

Open een terminal in deze map (`lessons/X-Extras/X4-Embeddings`) en maak een **virtuele omgeving**, een aparte map met pakketten.

Op Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Op macOS of Linux (we hebben alleen de Windows-opdrachten getest):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` bevat één regel: `foundry-local-sdk==2.4.1; python_version < "3.15"`. De `==` legt met opzet één versie vast: dit is de versie die we hebben getest, en [les X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) legt uit waarom nieuwer niet automatisch beter is. We hebben dit practicum niet getest met SDK 2.5.0. De markering `python_version < "3.15"` houdt pip tegen op een Python-versie die de SDK niet ondersteunt, waarna het script stopt met een duidelijke melding. Het pakket is `foundry-local-sdk`; een pakket met de naam `foundry-local` is iets anders.

## Kijk voordat je downloadt

Een model is een groot bestand, dus dit practicum downloadt nooit stiekem een model. Kijk eerst wat je catalogus aanbiedt (dit downloadt niets):

```powershell
python 01_compare_embeddings.py --list
```

*Voorbeelduitvoering op 2026-12-12, Windows 11 x64-laptop, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Gebruik het kleinere model. Het 8b-model is meer dan tien keer zo groot en we hebben het niet uitgevoerd. Er is bewust geen standaardalias: jij kiest het model.

Voer het script daarna uit met de alias. Als het model ontbreekt en je geen toestemming hebt gegeven, worden de gegevens afgedrukt, wordt gemeld dat er niets is gedownload en stopt het script met exitcode 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Geef toestemming door de vlag toe te voegen. De download vindt één keer plaats:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Een opmerking over de modelcontrole van de cursus

De cursus heeft een [preflightcontrole van het model](../../../etc/model-preflight/README.md) die een model controleert voordat een les het gebruikt. Voor `qwen3-embedding-0.6b` werden de catalogusgegevens geaccepteerd (een CPU-variant van 495 MB, `apache-2.0`, een openbare bron), maar de live controles kunnen alleen een chatmodel of een model voor toolaanroepen testen. De controle kon een embeddingmodel niet testen en downloadt nooit iets. De live controle voor dit practicum is dus het practicum zelf: dit script weigert een model waarvan de taak niet `embeddings` is of waarvan de licentie niet `apache-2.0` of `mit`is, en we hebben het één keer uitgevoerd met het echte model (zie Wat we hebben getest).

## Stap 1: Doe eerst een voorspelling

Open `support_questions.json`. Het bevat 20 verzonnen vragen, elk met een gold label: `setup`, `notebook`, `concept`, `ethics` of `other`. Bijvoorbeeld: "Wat is het verschil tussen overfitting en underfitting?" is `concept`.

Schrijf voordat je iets uitvoert een schatting op: hoeveel van de 20 vragen hebben een nearest neighbour met hetzelfde *zelfde* label voor de bag-of-words-methode en voor het embeddingmodel? Voer daarna het practicum uit en vergelijk.

## Stap 2: Voer het uit

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Het script doet vijf dingen, in deze volgorde:

1. drukt de modelgegevens af en controleert ze;
2. zet de 20 vragen en 16 zinnen uit `pairs.json` met één verzoek om naar embeddings, en drukt de vorm en de tijd af;
3. bouwt een bag-of-words-vector voor dezelfde teksten (een woordenschat van 232 woorden);
4. zoekt voor elke vraag de meest vergelijkbare *andere* vraag met elke methode, en controleert de gold labels;
5. drukt de score van elke methode af, de tabel met paren en de vragen die je moet bekijken.

Handige opties: `--limit 10` gebruikt alleen de eerste 10 vragen (de score is dan op basis van 10), en `--results-json out.json` slaat de scores en tijden op, maar niet de vectoren.

*Voorbeelduitvoering (fragment), Windows 11 x64-laptop, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

In vier uitvoeringen op dezelfde computer waren beide scores gelijk (7 van de 20 en 15 van de 20); alleen de tijden veranderden. Dit is **één** klein experiment: zie Eerlijke beperkingen.

## Stap 3: Dezelfde betekenis of dezelfde woorden?

`pairs.json` bevat 8 verzonnen zinnenparen. Vier delen een betekenis, maar gebruiken weinig dezelfde woorden (`same_meaning`), en vier delen woorden, maar niet een betekenis (`shared_words`). Het script drukt voor beide methoden de cosinusovereenkomst van elk paar af:

| Paar | Type | Bag of words | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Voor de vier `same_meaning` paren gaf de embedding elke keer een hogere waarde dan bag of words. Voor p05 en p06 gaf bag of words de hogere waarde, hoewel de betekenissen verschillen. Bekijk p07 en p08 zorgvuldig: de embedding gaf p07 een score van 0.964, wat hoog is voor een paar dat we hebben gelabeld als *niet* een betekenis delen. Dat is een resultaat dat het waard is om te lezen, niet te verbergen: open `pairs.json` en bepaal of het paar, ons label of het model de fout heeft gemaakt. Houd er ook rekening mee dat cosinuswaarden van verschillende modellen verschillende schalen hebben, dus 0.6 van het ene model betekent niet hetzelfde als 0.6 van een ander model.

## Stap 4: Bekijk één fout met de hand

In onze uitvoering had de embeddingmethode 5 fouten: q03↔q04, q06, q08 en q10. Zo had q03 ("Wat is het verschil tussen overfitting en underfitting?", gold label `concept`) q04 als ("Hoe kan een trainingsset die sommige groepen ondervertegenwoordigt tot oneerlijke resultaten leiden?", gold label `ethics`) als nearest neighbour, met een cosinuswaarde van 0.581, en q04 verwees terug naar q03. Beide vragen gaan over hoe een model van gegevens leert, dus een lezer kan de labels ter discussie stellen.

Kies zelf één fout en stel drie vragen: is het *model* verkeerd, is het *label* discutabel, of zijn de *gegevens* te beperkt om de methode een betere buur te laten vinden? Schrijf voor elk één zin. Alleen het eerste is een modelfout.

## De uitvoer lezen

* **Een score is een aantal met een noemer.** "15 van de 20" betekent dat 15 van de 20 vragen een nearest neighbour met hetzelfde label hadden.
* **Elke `ERR` rij** toont de vraag, de nearest neighbour en de cosinuswaarde. Controleer het gold label van de buur.
* **Het script eindigt bewust met een waarschuwing:** het is één uitvoering op een kleine set en laat niet zien welke methode beter is.

## Oefeningen

1. **Verander de woordenschat.** Zoek in `embedding_tools.py`naar `tokenize` en zorg dat de woorden `the`, `a`, `is`, `how` en `i`worden weggelaten. Voer de offline tests uit en daarna het practicum. Is de bag-of-words-score veranderd? Vermeld de score met de noemer.
2. **Schrijf een nieuw paar.** Voeg een negende paar toe aan `pairs.json` waarvan je verwacht dat bag of words het fout heeft en de embedding het goed. Voer het practicum uit. Had je gelijk?
3. **Verander het label.** Kopieer `support_questions.json` naar een nieuw bestand, wijzig een gold label dat je discutabel vindt, en voer het uit met `--questions your-file.json`. Hoe veranderde de score, en wat zegt dat over een score op basis van 20 items?
4. **Gebruik `--limit`.** Voer het uit met `--limit 10`. Waarom is een score op basis van 10 niet vergelijkbaar met een score op basis van 20?
5. **Probeer het andere model.** Als je 5773 MB schijfruimte hebt, voer dan `--list` uit en daarna de 8b-alias met `--consent-download`. Vergelijk de *soorten* fouten. Vergelijk nooit een vector van het ene model met een vector van een ander model.

## Eerlijke beperkingen

* **20 vragen zijn veel te weinig voor een benchmark.** Eén goed antwoord meer of minder verandert de score met 5 procentpunten. Dezelfde auteurs hebben zowel de vragen als de labels geschreven.
* **Eén uitvoering bewijst niets over welke methode beter is.** Het resultaat geldt voor dit model, deze gegevens en deze computer.
* **De bag-of-words-methode hier is de eenvoudigst mogelijke baseline.** Een betere baseline (bijvoorbeeld een die zeldzame woorden zwaarder laat wegen) zou het beter kunnen doen, en we hebben er geen getest.
* **Vectoren van verschillende modellen zijn niet met elkaar te vergelijken** omdat de getallen verschillende dingen betekenen.
* **Alleen fictieve gegevens.** Plak geen berichten van echte cursisten of vertrouwelijke informatie in een model, tenzij je daartoe bevoegd bent. De prompts blijven op je computer, omdat het script geen netwerkverbinding gebruikt om tekst in te bedden. Voor het downloaden van het model is wel een netwerkverbinding nodig, en de SDK kan voor eigen onderdelen ook nog verbinding maken met het netwerk. We hebben het netwerkverkeer niet gecontroleerd.
* **Controleer de licentie.** Het lab accepteert alleen modellen waarvan de metadata aangeeft `apache-2.0` of `mit`. De metadata is een bewering van de uitgever.

## Kosten en veiligheid

| Onderdeel | Wat je kunt verwachten |
|---|---|
| Kosten | geen. Geen account, geen sleutel, geen gehoste service |
| Download | eenmalig, ongeveer 495 MB voor `qwen3-embedding-0.6b` (ongeveer 511 MB op schijf tijdens onze test) |
| Geheugen | ongeveer 1,6 GB op het piekmoment tijdens onze test |
| CPU-tijd | 32 tot 53 seconden om 36 zinnen in onze vier tests in te bedden |
| Waar het model is opgeslagen | in een cachemap met de naam van het lab: `.ai-for-beginners-x4` in je gebruikersmap, als je `--cache-dir` |
| Hoe je het verwijdert | sluit alle programma's die het gebruiken en verwijder daarna die map. Op Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Op macOS of Linux: `rm -rf ~/.ai-for-beginners-x4`. Controleer eerst het pad, want verwijderen kan niet ongedaan worden gemaakt |

## Problemen oplossen

| Wat je ziet | Waarom dit gebeurt | Wat je moet doen |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Of pip geeft het volgende weer `Ignoring foundry-local-sdk: markers ...` | Je Python-versie is nieuwer dan de SDK ondersteunt | Maak een virtuele omgeving met Python 3.11 tot en met 3.14 en installeer opnieuw |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | De SDK ontbreekt in de omgeving waarin het script wordt uitgevoerd | Installeer de vereisten in die omgeving |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | De alias is verkeerd gespeld, of staat niet in je catalogus | Voer `--list` uit en kopieer er een alias uit. Er is niets gedownload |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Dit is de toestemmingsstap, geen fout | Stem in met `--consent-download` |
| `cached: False` hoewel je het model al hebt gedownload | De SDK heeft in een andere map gezocht | Voeg `--cache-dir <folder with your downloaded models>` |
| De uitvoering duurt een minuut of langer | Inbedden op een CPU is traag, en een drukke computer is nog trager | Wacht en sluit programma's die je niet nodig hebt |
| Je scores wijken af van de voorbeelden | Een andere SDK-versie, modelbestanden of hardware | Vergelijk de getallen *met hun noemers* en de soorten fouten |

## Platformverschillen

Foundry Local ondersteunt volgens de documentatie van Microsoft Windows, macOS (Apple silicon) en Linux. **We hebben dit lab uitgevoerd op een Windows 11 x64-laptop, met het model op de CPU.** We hebben het niet uitgevoerd op macOS of Linux en hebben geen GPU- of NPU-varianten gebruikt. Het lab vraagt bewust om de CPU-variant, zodat elke cursist hetzelfde soort uitvoering krijgt.

Op de Microsoft Learn-pagina "Generate text embeddings with Foundry Local" staat een nieuwere manier om een embedding uit te lezen (een `embedding.dimensions` eigenschap). Die eigenschap bestaat niet in de vastgezette SDK 2.4.1, dus dit lab decodeert de ruwe getallen zelf, in `01_compare_embeddings.py`. Als je overstapt op een nieuwere SDK, voer dan de offline tests en het lab opnieuw uit.

## Wat we wel en niet hebben getest

| Wat | Hoe | Status |
|---|---|---|
| Wiskunde, bag-of-words, dichtstbijzijnde buur, scoring, opmaak, de SDK-adapter met een nep-SDK, de toestemmingsprocedure, de documenten | De offline tests, zonder SDK en zonder model: `python -W error -m unittest discover -s tests`, op Windows 11 x64 | Uitgevoerd: 70 tests geslaagd op Python 3.11.18, 3.12.16, 3.13.14 en 3.14.10 |
| Het echte model | Het script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: vier uitvoeringen, de eerste met de download | Uitgevoerd |
| `--list`, de onbekende alias en de toestemmingsvertakking (lege cachemap, er is niets gedownload) | Python 3.13.14 | Uitgevoerd |
| Het 8b-model | | **Niet uitgevoerd** |
| macOS, Linux, GPU en NPU | | **Niet uitgevoerd** |
| SDK 2.5.0 | | **Niet uitgevoerd** |
| De bash-opdrachten in deze README | | **Niet uitgevoerd** |
| De preflight-controles van de cursus voor dit model | De cataloguscontroles zijn geslaagd; de livecontroles zijn niet van toepassing op een embeddingmodel (zie de opmerking hierboven) | Gedeeltelijk uitgevoerd |

## De offline tests uitvoeren

```powershell
python -W error -m unittest discover -s tests
```

Ze hebben geen SDK of model nodig en duren minder dan een seconde.

## Volgende stappen

Als je in plaats daarvan een gehost model wilt proberen, bekijk dan de [extra over Microsoft Foundry](../X3-Foundry/README.md). Voor die route is een Azure-abonnement nodig en kunnen kosten in rekening worden gebracht; dit lab is er niet van afhankelijk. Zie de [extra over Foundry Local](../X2-FoundryLocal/README.md).

## Bestanden in deze map

| Bestand | Wat het is |
|---|---|
| `README.md` | Dit lab |
| `01_compare_embeddings.py` | Het opdrachtregelscript en de Foundry Local-adapter |
| `embedding_tools.py` | De hulpc code: cosinus, bag-of-words, dichtstbijzijnde buur, scoring, opmaak |
| `support_questions.json` | De 20 fictieve vragen met de juiste labels (hetzelfde bestand als in X2) |
| `pairs.json` | De 8 fictieve zinnenparen |
| `requirements.txt` | De vastgezette SDK |
| `tests/test_tools.py` | Offline tests van de hulpc code en de gegevens |
| `tests/test_lab.py` | Offline tests van het script, met een nep-SDK |
| `tests/test_docs.py` | Offline tests die deze README en de code op elkaar afgestemd houden |

## Referenties

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lesson 14: Embeddings](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->