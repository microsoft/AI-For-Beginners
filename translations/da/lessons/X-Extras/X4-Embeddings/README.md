# Sammenlign embeddings med en lokal model

Velkommen! Dette valgfrie tillæg hører sammen med [lektion 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Her kan du prøve en **embeddingmodel** (en model, der omdanner en sætning til en liste med tal) på din egen computer ved hjælp af Foundry Local. Den nødvendige fremgangsmåde kræver ingen konto, ingen nøgle og ingen betaling, og der downloades ingen model, før du siger ja.

Du skal sammenligne to måder at måle, hvor ens to sætninger er. Den første er en enkel **pose af ord** der kun tæller fælles ord. Den anden er en rigtig embeddingmodel. Begge vurderes på de samme 20 opdigtede spørgsmål om kursussupport, så du selv kan se, hvor hver metode kommer til kort.

Ingen af de andre lektioner afhænger af denne, så du kan springe den over nu og vende tilbage, når du har lyst.

## Det lærer du

* Hvordan du omdanner tekst til vektorer med en lokal embeddingmodel, og hvordan en vektor med 1024 tal ser ud
* Hvordan du måler ligheden mellem to tekster med **cosinuslighed**
* Hvordan du opbygger en baseline med en pose af ord på få linjer Python, så der er noget at sammenligne embeddingmodellen med
* Hvordan du vurderer en metode med **nærmeste nabo, leave-one-out**, og hvorfor en score skal have sin *nævner* (»15 af 20«, ikke blot en procentdel)
* Hvordan du manuelt gennemgår et forkert svar og afgør, hvem der lavede fejlen: metoden, etiketten eller dataene

## Nogle få ord

| Ord | Betydning her |
|---|---|
| embedding | en liste med tal, der repræsenterer betydningen af en tekst, og som er lavet af en model |
| vektor | en vilkårlig liste med tal; her 1024 tal for embeddingen og 232 ordtællinger for posen af ord |
| cosinuslighed | et tal fra -1 til 1, der angiver, hvor meget to vektorer peger i samme retning; højere betyder mere ens |
| pose af ord | optælling af, hvor ofte hvert ord forekommer, uden hensyn til rækkefølgen |
| nærmeste nabo | det mest lignende *andet* element |
| leave-one-out | hvert spørgsmål sammenlignes med de andre 19, aldrig med sig selv |
| facitetiket | det svar, vi besluttede var korrekt, før nogen metode så spørgsmålet |
| nævner | det samlede antal, en score beregnes ud fra: i »15 af 20« er nævneren 20 |
| alias | det korte navn på en model i Foundry Locals katalog |

## Før du går i gang

| Det skal du bruge | Detaljer |
|---|---|
| Python | 3.11 til 3.14, det interval, som den fastlåste SDK angiver |
| Diskplads | ca. 300 MB til Python-pakkerne plus 495 MB til at downloade modellen (den brugte 511 MB på disken i vores kørsel) |
| Hukommelse | scriptet brugte ca. 1,6 GB på sit højeste i vores kørsel (1556 MB) |
| Tid | Sæt nogle minutter af. I vores kørsler tog det 32 til 53 sekunder at embedde de 36 sætninger på CPU'en, og hele scriptet tog 37 til 58 sekunder, når modellen allerede var downloadet |
| Konto, nøgle eller betaling | ingen |
| Testet på | En Windows 11 x64-bærbar med modellen kørende på CPU'en (se Platform Differences) |

Hvis du endnu ikke har konfigureret Python til kurset, så begynd med [Sådan kører du koden](../../0-course-setup/how-to-run.md).

## Installation

Åbn en terminal i denne mappe (`lessons/X-Extras/X4-Embeddings`) og opret et **virtuelt miljø**, en privat mappe med pakker.

På Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

På macOS eller Linux (vi testede kun Windows-kommandoerne):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` indeholder én linje: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Den `==` fastlåser med vilje én version: det er den version, vi testede, og [lektion X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) forklarer, hvorfor en nyere version ikke automatisk er bedre. Vi afprøvede ikke dette laboratorieforsøg med SDK 2.5.0. Markøren `python_version < "3.15"` stopper pip på en Python-version, som SDK'en ikke understøtter, hvorefter scriptet stopper med en tydelig besked. Pakken er `foundry-local-sdk`; en pakke med navnet `foundry-local` er noget andet.

## Se, før du downloader

En model er en stor fil, så dette laboratorieforsøg downloader aldrig noget uden din viden. Se først, hvad dit katalog tilbyder (dette downloader ingenting):

```powershell
python 01_compare_embeddings.py --list
```

*Eksempelkørsel 2026-12-12, Windows 11 x64-bærbar, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Brug den mindre model. 8b-modellen er mere end ti gange større, og vi kørte den ikke. Der er med vilje ikke noget standardalias: du vælger modellen.

Kør derefter scriptet med aliaset. Hvis modellen mangler, og du ikke har accepteret det, udskriver scriptet oplysningerne, fortæller, at der ikke blev downloadet noget, og stopper med exitkode 2:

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

Tilføj flaget for at acceptere. Downloaden sker én gang:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### En bemærkning om kursets modelkontrol

Kurset har en [forhåndskontrol af modeller](../../../etc/model-preflight/README.md) der kontrollerer en model, før en lektion bruger den. For `qwen3-embedding-0.6b` accepterede den oplysningerne fra kataloget (en CPU-variant, 495 MB, `apache-2.0`, en offentlig kilde), men dens aktive sonderinger kan kun teste en chatmodel eller en model, der kan kalde værktøjer. Den kunne ikke undersøge en embeddingmodel, og den downloader aldrig noget. Derfor er laboratorieforsøget selv den aktive kontrol for denne øvelse: scriptet afviser en model, hvis opgave ikke er `embeddings` eller hvis licensen ikke er `apache-2.0` eller `mit`, og vi kørte det én gang med den rigtige model (se Hvad vi testede).

## Trin 1: Gæt først

Åbn `support_questions.json`. Den indeholder 20 opdigtede spørgsmål, hvert med en facitetiket: `setup`, `notebook`, `concept`, `ethics` eller `other`. For eksempel er »Hvad er forskellen på overfitting og underfitting?« `concept`.

Før du kører noget, skal du skrive et gæt ned: Ud af 20, hvor mange spørgsmål vil have en nærmeste nabo med samme *samme* etiket, for posen af ord og for embeddingmodellen? Kør derefter laboratorieforsøget, og sammenlign.

## Trin 2: Kør det

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Scriptet gør fem ting i denne rækkefølge:

1. udskriver modeloplysningerne og kontrollerer dem;
2. embedder de 20 spørgsmål og 16 sætninger fra `pairs.json` i én forespørgsel og udskriver dimensionerne og tiden;
3. opbygger en vektor med en pose af ord for de samme tekster (et ordforråd på 232 ord);
4. finder for hvert spørgsmål det mest lignende *andet* spørgsmål med hver metode og kontrollerer facitetiketterne;
5. udskriver hver metodes score, par-tabellen og de spørgsmål, der skal gennemgås.

Nyttige tilvalg: `--limit 10` bruger kun de første 10 spørgsmål (scoren beregnes så ud af 10), og `--results-json out.json` gemmer scorerne og tidsmålingerne uden vektorerne.

*Eksempelkørsel (uddrag), Windows 11 x64-bærbar, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

I fire kørsler på samme computer var begge scorer ens (7 af 20 og 15 af 20); det var kun tiderne, der ændrede sig. Dette er **et** lille eksperiment: se Ærlige begrænsninger.

## Trin 3: Samme betydning eller samme ord?

`pairs.json` indeholder 8 opdigtede sætningspar. Fire deler en betydning, men har få fælles ord (`same_meaning`), og fire deler ord, men ikke betydning (`shared_words`). Scriptet udskriver cosinusligheden for hvert par med begge metoder:

| Par | Type | Pose af ord | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

For de fire `same_meaning` par gav embeddingen hver gang en højere værdi end posen af ord. For p05 og p06 gav posen af ord den højere værdi, selvom betydningerne er forskellige. Se nøje på p07 og p08: embeddingen gav p07 scoren 0.964, hvilket er højt for et par, som vi har mærket som *ikke* med samme betydning. Det er et resultat, der er værd at læse, ikke at skjule: åbn `pairs.json` og afgør, om det er parret, vores etiket eller modellen, der tager fejl. Bemærk også, at cosinusværdier fra forskellige modeller bruger forskellige skalaer, så 0.6 fra én model betyder ikke det samme som 0.6 fra en anden.

## Trin 4: Gennemgå én fejl manuelt

I vores kørsel havde embeddingmetoden 5 fejl: q03↔q04, q06, q08 og q10. For eksempel havde q03 (»Hvad er forskellen på overfitting og underfitting?«, facitetiket `concept`) q04 (»Hvordan kan et træningssæt, der underrepræsenterer nogle grupper, føre til urimelige resultater?«, facitetiket `ethics`) som sin nærmeste nabo med en cosinusværdi på 0.581, og q04 pegede tilbage på q03. Begge spørgsmål handler om, hvordan en model lærer af data, så man kunne diskutere etiketterne.

Vælg en af dine egne fejl, og stil tre spørgsmål: Er *modellen* forkert, kan *etiketten* diskuteres, eller er *dataene* for få til, at metoden kan finde en bedre nabo? Skriv én sætning for hver. Kun det første er en modelfejl.

## Sådan læser du resultatet

* **En score er en optælling ud af en nævner.** »15 af 20« betyder, at 15 af de 20 spørgsmål havde en nærmeste nabo med samme etiket.
* **Hver `ERR` række** viser spørgsmålet, dets nærmeste nabo og cosinusværdien. Kontrollér naboens facitetiket.
* **Scriptet afslutter med en advarsel med vilje:** det er én kørsel på et lille datasæt, og den viser ikke, hvilken metode der er bedst.

## Øvelser

1. **Skift ordforrådet.** I `embedding_tools.py`skal du finde `tokenize` og få det til at fjerne ordene `the`, `a`, `is`, `how` og `i`. Kør offline-testene og derefter laboratorieforsøget. Ændrede scoren for posen af ord sig? Angiv den med dens nævner.
2. **Skriv et nyt par.** Tilføj et niende par til `pairs.json` som du forventer, at posen af ord vil klassificere forkert, og at embeddingen vil klassificere korrekt. Kør laboratorieforsøget. Var dit gæt rigtigt?
3. **Ændr etiketten.** Kopiér `support_questions.json` til en ny fil, ændr en facitetiket, som du mener kan diskuteres, og kør med `--questions your-file.json`. Hvordan ændrede scoren sig, og hvad fortæller det dig om en score baseret på 20 elementer?
4. **Brug `--limit`.** Kør med `--limit 10`. Hvorfor kan en score ud af 10 ikke sammenlignes med en score ud af 20?
5. **Prøv den anden model.** Hvis du har 5773 MB diskplads til rådighed, så kør `--list` og derefter 8b-aliaset med `--consent-download`. Sammenlign fejlens *typer* . Sammenlign aldrig en vektor fra én model med en vektor fra en anden.

## Ærlige begrænsninger

* **20 spørgsmål er alt for få til et benchmark.** Ét korrekt svar mere eller mindre ændrer scoren med 5 procentpoint. Spørgsmålene er skrevet af de samme forfattere som etiketterne.
* **Én kørsel beviser intet om, hvilken metode der er bedst.** Resultatet gælder for denne model, disse data og denne computer.
* **Posen af ord her er den enklest mulige baseline.** En bedre baseline (for eksempel en, der vægter sjældne ord) kunne klare sig bedre, og vi testede ikke en sådan.
* **Vektorer fra forskellige modeller kan ikke sammenlignes** med hinanden, fordi tallene betyder forskellige ting.
* **Kun opdigtede data.** Indsæt ikke rigtige beskeder fra elever eller fortrolige oplysninger i en model, medmindre du har tilladelse til det. Prompterne forbliver på din computer, fordi scriptet ikke bruger netværket til at indlejre tekst. Download af modellen bruger netværket, og SDK'et kan stadig kontakte netværket for sine egne komponenter. Vi undersøgte ikke netværkstrafikken.
* **Kontrollér licensen.** Laboratoriet accepterer kun modeller, hvis metadata angiver `apache-2.0` eller `mit`. Metadata er udgiverens påstand.

## Omkostninger og sikkerhed

| Element | Hvad du kan forvente |
|---|---|
| Pris | ingen. Ingen konto, ingen nøgle, ingen hostet tjeneste |
| Download | én gang, cirka 495 MB for `qwen3-embedding-0.6b` (cirka 511 MB på disken i vores kørsel) |
| Hukommelse | cirka 1,6 GB ved spidsbelastning i vores kørsel |
| CPU-tid | 32 til 53 sekunder til at indlejre 36 sætninger i vores fire kørsler |
| Hvor modellen gemmes | i en cachemappe, der er opkaldt efter laboratoriet: `.ai-for-beginners-x4` i din brugermappe, når du ikke angiver `--cache-dir` |
| Sådan sletter du den | luk alle programmer, der bruger den, og slet derefter mappen. På Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`På macOS eller Linux: `rm -rf ~/.ai-for-beginners-x4`. Kontrollér stien først, da sletningen ikke kan fortrydes |

## Fejlfinding

| Det, du ser | Hvorfor det sker | Hvad du skal gøre |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Eller viser pip `Ignoring foundry-local-sdk: markers ...` | Din Python-version er nyere end den, SDK'et understøtter | Opret et virtuelt miljø med Python 3.11 til 3.14, og installér igen |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK'et mangler i det miljø, der kører scriptet | Installér kravene i det pågældende miljø |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliasset er stavet forkert, eller kataloget indeholder det ikke | Kør `--list` og kopiér et alias fra listen. Intet blev downloadet |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Dette er samtykketrinnet, ikke en fejl | Acceptér med `--consent-download` |
| `cached: False` selvom du allerede har downloadet modellen | SDK'et søgte i en anden mappe | Tilføj `--cache-dir <folder with your downloaded models>` |
| Kørslen tager et minut eller mere | Indlejring på en CPU er langsom, og en belastet computer er endnu langsommere | Vent, og luk de programmer, du ikke har brug for |
| Dine resultater afviger fra eksemplerne | En anden SDK-version, modelfiler eller hardware | Sammenlign tallene *med deres nævnere* og typerne af fejl |

## Forskelle mellem platforme

Ifølge Microsofts dokumentation understøtter Foundry Local Windows, macOS (med Apple-silicium) og Linux. **Vi kørte dette laboratorium på en bærbar Windows 11 x64-computer med modellen på CPU'en.** Vi kørte det ikke på macOS eller Linux, og vi brugte ikke GPU- eller NPU-varianter. Laboratoriet anmoder med vilje om CPU-varianten, så alle elever får samme type kørsel.

Microsoft Learn-siden "Generér tekstindlejringer med Foundry Local" viser en nyere måde at hente en indlejring på (en `embedding.dimensions` egenskab). Denne egenskab findes ikke i den fastlåste SDK 2.4.1, så dette laboratorium afkoder selv råtallene i `01_compare_embeddings.py`. Hvis du opgraderer til en nyere SDK, skal du køre de offline tests og laboratoriet igen.

## Det, vi testede, og det, vi ikke testede

| Hvad | Hvordan | Status |
|---|---|---|
| Matematik, bag-of-words, nærmeste nabo, scoring, formatering, SDK-adapteren med en falsk SDK, samtykkeforløbet, dokumenterne | Offline testene, uden SDK og model: `python -W error -m unittest discover -s tests`, på Windows 11 x64 | Kørt: 70 tests bestod på Python 3.11.18, 3.12.16, 3.13.14 og 3.14.10 |
| Den rigtige model | Scriptet, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: fire kørsler, den første med download | Kørt |
| `--list`, det ukendte alias og samtykkegrenen (tom cachemappe, intet blev downloadet) | Python 3.13.14 | Kørt |
| 8b-modellen | | **Ikke kørt** |
| macOS, Linux, GPU og NPU | | **Ikke kørt** |
| SDK 2.5.0 | | **Ikke kørt** |
| bash-kommandoerne i denne README | | **Ikke kørt** |
| Kursets indledende test af denne model | Katalogkontrollerne bestod; de aktive test gælder ikke for en indlejringsmodel (se bemærkningen ovenfor) | Delvist kørt |

## Kør offline testene

```powershell
python -W error -m unittest discover -s tests
```

De kræver hverken SDK eller model og tager under et sekund.

## Hvad nu?

Hvis du vil prøve en hostet model i stedet, kan du se [Microsoft Foundry-tilføjelsen](../X3-Foundry/README.md). Denne løsning kræver et Azure-abonnement og kan koste penge, og dette laboratorium er ikke afhængigt af den. Se [Foundry Local-tilføjelsen](../X2-FoundryLocal/README.md).

## Filer i denne mappe

| Fil | Hvad den indeholder |
|---|---|
| `README.md` | Dette laboratorium |
| `01_compare_embeddings.py` | Kommandolinjescriptet og Foundry Local-adapteren |
| `embedding_tools.py` | Hjælpekoden: cosinus, bag-of-words, nærmeste nabo, scoring, formatering |
| `support_questions.json` | De 20 opdigtede spørgsmål med deres facitmærkater (samme fil som i X2) |
| `pairs.json` | De 8 opdigtede sætningspar |
| `requirements.txt` | Den fastlåste SDK |
| `tests/test_tools.py` | Offline tests af hjælpekoden og dataene |
| `tests/test_lab.py` | Offline tests af scriptet med en falsk SDK |
| `tests/test_docs.py` | Offline tests, der holder denne README og koden synkroniseret |

## Referencer

* [Generér tekstindlejringer med Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Hvad er Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Reference til Foundry Local SDK](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lektion 14: Tekstindlejringer](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->