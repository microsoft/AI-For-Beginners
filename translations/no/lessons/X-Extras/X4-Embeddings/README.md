# Sammenlign embedding-er med en lokal modell

Velkommen! Dette valgfrie tillegget hører sammen med [leksjon 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Her kan du prøve en **embeddingmodell** (en modell som gjør en setning om til en liste med tall) på din egen datamaskin ved hjelp av Foundry Local. Den nødvendige fremgangsmåten krever ingen konto, nøkkel eller betaling, og ingen modell lastes ned før du sier ja.

Du skal sammenligne to måter å måle hvor like to setninger er. Den første er en enkel **ordpose** som bare teller felles ord. Den andre er en ekte embeddingmodell. Begge skåres på de samme 20 oppdiktede spørsmålene om kursstøtte, slik at du selv kan se hvor hver av dem feiler.

Ingen av de andre leksjonene avhenger av denne, så du kan hoppe over den nå og komme tilbake når du vil.

## Dette skal du lære

* Hvordan du gjør tekst om til vektorer med en lokal embeddingmodell, og hvordan en vektor med 1024 tall ser ut
* Hvordan du måler likheten mellom to tekster med **cosinuslikhet**
* Hvordan du bygger en referansemodell med ordpose på noen få linjer Python, slik at embeddingmodellen har noe å sammenlignes med
* Hvordan du skårer en metode med **nærmeste nabo, utelat én om gangen**, og hvorfor en skår trenger en *nevner* («15 av 20», ikke en prosent uten videre)
* Hvordan du leser ett feil svar for hånd og avgjør hvem som gjorde feilen: metoden, etiketten eller dataene

## Noen få ord

| Ord | Hva det betyr her |
|---|---|
| embedding | en liste med tall som står for betydningen av en tekst, laget av en modell |
| vektor | en hvilken som helst liste med tall; her er det 1024 tall for embedding-en og 232 ordtellinger for ordposen |
| cosinuslikhet | et tall fra -1 til 1 som angir hvor mye to vektorer peker i samme retning; høyere betyr likere |
| ordpose | å telle hvor ofte hvert ord forekommer, og ignorere rekkefølgen |
| nærmeste nabo | det mest like *andre* elementet |
| utelat én om gangen | hvert spørsmål sammenlignes med de 19 andre, aldri med seg selv |
| fasitetikett | svaret vi bestemte var riktig før noen metode så spørsmålet |
| nevner | totalen som en skår regnes av: i «15 av 20» er nevneren 20 |
| alias | kortnavnet på en modell i Foundry Local-katalogen |

## Før du begynner

| Dette trenger du | Detaljer |
|---|---|
| Python | 3.11 til 3.14, intervallet som den låste SDK-en angir |
| Diskplass | omtrent 300 MB for Python-pakkene, pluss 495 MB for å laste ned modellen (den brukte 511 MB diskplass i kjøringen vår) |
| Minne | skriptet brukte omtrent 1,6 GB på det meste i kjøringen vår (1556 MB) |
| Tid | sett av noen minutter. I kjøringene våre tok det 32 til 53 sekunder å embedde de 36 setningene på CPU-en, og hele skriptet tok 37 til 58 sekunder med modellen allerede nedlastet |
| Konto, nøkkel eller betaling | ingen |
| Testet på | En bærbar PC med Windows 11 x64, der modellen kjører på CPU-en (se Plattformforskjeller) |

Hvis du ikke har satt opp Python for kurset ennå, kan du begynne med [Slik kjører du koden](../../0-course-setup/how-to-run.md).

## Installer

Åpne en terminal i denne mappen (`lessons/X-Extras/X4-Embeddings`) og opprett et **virtuelt miljø**, en privat mappe for pakker.

På Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

På macOS eller Linux (vi testet bare Windows-kommandoene):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` inneholder én linje: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Den `==` låser én versjon med hensikt: det er versjonen vi testet, og [leksjon X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) forklarer hvorfor en nyere versjon ikke automatisk er bedre. Vi testet ikke dette laboratoriet med SDK 2.5.0. Markøren `python_version < "3.15"` stanser pip på en Python-versjon som SDK-en ikke støtter, og skriptet stanser deretter med en tydelig melding. Pakken er `foundry-local-sdk`; en pakke som heter `foundry-local` er noe annet.

## Se før du laster ned

En modell er en stor fil, så dette laboratoriet laster den aldri ned uten at du vet det. Først kan du se hva katalogen tilbyr (dette laster ikke ned noe):

```powershell
python 01_compare_embeddings.py --list
```

*Eksempelkjøring 2026-12-12, bærbar PC med Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Bruk den mindre modellen. 8b-modellen er mer enn ti ganger større, og vi kjørte den ikke. Det finnes ingen standardalias med vilje: du velger modellen.

Kjør deretter skriptet med aliaset. Hvis modellen mangler og du ikke har samtykket, skriver det ut informasjonen, sier at ingenting ble lastet ned, og stanser med avslutningskode 2:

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

For å samtykke legger du til flagget. Nedlastingen skjer én gang:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### En merknad om kursets modellkontroll

Kurset har en [forhåndskontroll av modellen](../../../etc/model-preflight/README.md) som kontrollerer en modell før en leksjon bruker den. For `qwen3-embedding-0.6b` godtok den informasjonen fra katalogen (en CPU-variant, 495 MB, `apache-2.0`, en offentlig kilde), men de aktive testene vet bare hvordan de skal teste en chatmodell eller en modell for verktøykall. Den kunne ikke teste en embeddingmodell, og den laster aldri ned noe. Derfor er laboratoriet selv den aktive kontrollen for dette laboratoriet: dette skriptet avviser en modell der oppgaven ikke er `embeddings` eller lisensen ikke er `apache-2.0` eller `mit`, og vi kjørte det én gang med den ekte modellen (se Hva vi testet).

## Trinn 1: Gjett først

Åpne `support_questions.json`. Den inneholder 20 oppdiktede spørsmål, hvert med en fasitetikett: `setup`, `notebook`, `concept`, `ethics` eller `other`. For eksempel er «Hva er forskjellen mellom overtilpasning og undertilpasning?» `concept`.

Før du kjører noe, skriv ned et gjett: av 20, hvor mange spørsmål vil ha en nærmeste nabo med samme *samme* etikett, for ordposen og embeddingmodellen? Kjør deretter laboratoriet og sammenlign.

## Trinn 2: Kjør det

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skriptet gjør fem ting, i denne rekkefølgen:

1. skriver ut modellinformasjonen og kontrollerer den;
2. embedder de 20 spørsmålene og 16 setningene fra `pairs.json` i én forespørsel, og skriver ut formen og tiden;
3. lager en ordposevektor for de samme tekstene (et vokabular på 232 ord);
4. finner det mest like *andre* spørsmålet for hvert spørsmål med hver metode, og kontrollerer fasitetikettene;
5. skriver ut skåren for hver metode, tabellen over parene og spørsmålene som bør gjennomgås.

Nyttige alternativer: `--limit 10` bruker bare de første 10 spørsmålene (skåren regnes da av 10), og `--results-json out.json` lagrer skårene og tidene, men ikke vektorene.

*Eksempelkjøring (utdrag), bærbar PC med Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

I fire kjøringer på samme datamaskin var begge skårene like (7 av 20 og 15 av 20); bare tidene endret seg. Dette er **ett** lite eksperiment: se Ærlige begrensninger.

## Trinn 3: Samme betydning eller samme ord?

`pairs.json` har 8 oppdiktede setningspar. Fire har samme betydning og få felles ord (`same_meaning`), og fire har felles ord, men ulik betydning (`shared_words`). Skriptet skriver ut cosinuslikheten for hvert par med begge metodene:

| Par | Type | Ordpose | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

For de fire `same_meaning` parene ga embedding-en høyere verdi enn ordposen hver gang. For p05 og p06 ga ordposen den høyere verdien, selv om betydningene er ulike. Se nøye på p07 og p08: embedding-en skåret p07 til 0.964, som er høyt for et par vi merket som *ikke* å ha samme betydning. Dette er et resultat som er verdt å undersøke, ikke skjule: åpne `pairs.json` og avgjør om det er paret, etiketten vår eller modellen som tar feil. Merk også at cosinusverdier fra ulike modeller har forskjellige skalaer, så 0.6 fra én modell betyr ikke det samme som 0.6 fra en annen.

## Trinn 4: Undersøk én feil for hånd

I kjøringen vår hadde embeddingmetoden 5 feil: q03↔q04, q06, q08 og q10. For eksempel hadde q03 («Hva er forskjellen mellom overtilpasning og undertilpasning?», fasit `concept`) q04 («Hvordan kan et treningssett som underrepresenterer noen grupper føre til urettferdige resultater?», fasit `ethics`) som nærmeste nabo, med en cosinusverdi på 0.581, og q04 pekte tilbake på q03. Begge er spørsmål om hvordan en modell lærer av data, så en leser kan diskutere etikettene.

Velg én av dine egne feil, og still tre spørsmål: Er *modellen* feil, er *etiketten* diskutabel, eller er *dataene* for små til at metoden finner en bedre nabo? Skriv én setning for hvert spørsmål. Bare det første er en modellfeil.

## Slik leser du resultatet

* **En skår er et antall av en nevner.** «15 av 20» betyr at 15 av de 20 spørsmålene hadde en nærmeste nabo med samme etikett.
* **Hver `ERR` rad** viser spørsmålet, dets nærmeste nabo og cosinusverdien. Kontroller naboens fasitetikett.
* **Skriptet avslutter med en advarsel med vilje:** det er én kjøring på et lite datasett, og den viser ikke hvilken metode som er best.

## Øvelser

1. **Endre vokabularet.** I `embedding_tools.py`finn `tokenize` og få den til å utelate ordene `the`, `a`, `is`, `how` og `i`. Kjør frakoblingstestene og deretter laboratoriet. Endret skåren for ordposen seg? Oppgi den med nevneren.
2. **Skriv et nytt par.** Legg til et niende par i `pairs.json` som du forventer at ordposen skal klassifisere feil, og embedding-en riktig. Kjør laboratoriet. Stemte gjetningen din?
3. **Endre etiketten.** Kopier `support_questions.json` til en ny fil, endre én fasitetikett som du mener kan diskuteres, og kjør med `--questions your-file.json`. Hvordan endret skåren seg, og hva forteller det deg om en skår basert på 20 elementer?
4. **Bruk `--limit`.** Kjør med `--limit 10`. Hvorfor kan ikke en skår av 10 sammenlignes med en skår av 20?
5. **Prøv den andre modellen.** Hvis du har 5773 MB ledig diskplass, kjør `--list` og deretter 8b-aliaset med `--consent-download`. Sammenlign *typene* feil. Sammenlign aldri en vektor fra én modell med en vektor fra en annen.

## Ærlige begrensninger

* **20 spørsmål er altfor få til en referansetest.** Ett ekstra eller ett færre riktig svar endrer skåren med 5 prosentpoeng. Spørsmålene ble skrevet av de samme forfatterne som etikettene.
* **Én kjøring beviser ingenting om hvilken metode som er best.** Resultatet gjelder denne modellen, disse dataene og denne datamaskinen.
* **Ordposen her er den enklest mulige referansemodellen.** En bedre referansemodell (for eksempel en som vektlegger sjeldne ord) kunne gjort det bedre, og vi testet ikke en slik.
* **Vektorer fra ulike modeller kan ikke sammenlignes** med hverandre, fordi tallene betyr forskjellige ting.
* **Bare oppdiktede data.** Ikke lim inn ekte meldinger fra elever eller noe konfidensielt i en modell med mindre du har rett til det. Spørsmålene blir på datamaskinen din, fordi skriptet ikke bruker nettverkstilkobling til å bygge inn tekst. Nedlasting av modellen bruker nettverket, og SDK-en kan fortsatt kontakte nettverket for egne komponenter. Vi undersøkte ikke nettverkstrafikken.
* **Kontroller lisensen.** Laben godtar bare modeller der metadataene sier `apache-2.0` eller `mit`. Metadataene er utgiverens påstand.

## Kostnader og sikkerhet

| Element | Hva du kan forvente |
|---|---|
| Kostnad | ingen. Ingen konto, ingen nøkkel, ingen driftet tjeneste |
| Nedlasting | én gang, omtrent 495 MB for `qwen3-embedding-0.6b` (omtrent 511 MB på disk i vårt forsøk) |
| Minne | omtrent 1,6 GB på det meste i vårt forsøk |
| CPU-tid | 32 til 53 sekunder for å bygge inn 36 setninger i våre fire forsøk |
| Hvor modellen lagres | i en hurtigbuffermappe oppkalt etter laben: `.ai-for-beginners-x4` i brukermappen din når du ikke oppgir `--cache-dir` |
| Slik sletter du den | lukk alle programmer som bruker den, og slett deretter mappen. På Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. På macOS eller Linux: `rm -rf ~/.ai-for-beginners-x4`. Kontroller banen først, siden slettingen ikke kan angres |

## Feilsøking

| Det du ser | Hvorfor det skjer | Hva du kan gjøre |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Eller skriver pip ut `Ignoring foundry-local-sdk: markers ...` | Python-versjonen din er nyere enn det SDK-en støtter | Opprett et virtuelt miljø med Python 3.11 til 3.14, og installer på nytt |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK-en mangler i miljøet som kjører skriptet | Installer kravene i dette miljøet |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliaset er feilstavet, eller katalogen din inneholder det ikke | Kjør `--list` og kopier et alias derfra. Ingenting ble lastet ned |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Dette er samtykketrinnet, ikke en feil | Godta med `--consent-download` |
| `cached: False` selv om du allerede har lastet ned modellen | SDK-en søkte i en annen mappe | Legg til `--cache-dir <folder with your downloaded models>` |
| Kjøringen tar ett minutt eller mer | Det går sakte å bygge inn tekst på en CPU, og en travel datamaskin er enda tregere | Vent, og lukk programmer du ikke trenger |
| Poengsummene dine er forskjellige fra eksemplene | En annen SDK-versjon, modellfiler eller maskinvare | Sammenlign tallene *med nevnerne deres* og typene feil |

## Plattformforskjeller

Ifølge Microsofts dokumentasjon støtter Foundry Local Windows, macOS (Apple Silicon) og Linux. **Vi kjørte denne laben på en bærbar Windows 11 x64-datamaskin, med modellen på CPU-en.** Vi kjørte den ikke på macOS eller Linux, og vi brukte ikke GPU- eller NPU-varianter. Laben ber med hensikt om CPU-varianten, slik at alle elever får samme type kjøring.

Microsoft Learn-siden «Generate text embeddings with Foundry Local» viser en nyere måte å hente en innebygging på (en `embedding.dimensions` egenskap). Denne egenskapen finnes ikke i den låste SDK-versjonen 2.4.1, så denne laben dekoder råtallene selv, i `01_compare_embeddings.py`. Hvis du oppgraderer til en nyere SDK, kjør de frakoblede testene og laben på nytt.

## Hva vi testet, og hva vi ikke testet

| Hva | Hvordan | Status |
|---|---|---|
| Matematikk, bag of words, nærmeste nabo, poengberegning, formatering, SDK-adapteren med en falsk SDK, samtykkeflyten, dokumentene | De frakoblede testene, uten SDK og modell: `python -W error -m unittest discover -s tests`, på Windows 11 x64 | Kjørt: 70 tester bestått på Python 3.11.18, 3.12.16, 3.13.14 og 3.14.10 |
| Den ekte modellen | Skriptet, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: fire kjøringer, den første med nedlastingen | Kjørt |
| `--list`, det ukjente aliaset og samtykkegrenen (tom hurtigbuffermappe, ingenting lastet ned) | Python 3.13.14 | Kjørt |
| 8b-modellen | | **Ikke kjørt** |
| macOS, Linux, GPU og NPU | | **Ikke kjørt** |
| SDK 2.5.0 | | **Ikke kjørt** |
| bash-kommandoene i denne README-filen | | **Ikke kjørt** |
| Kursmaterialets forhåndskontroller på denne modellen | Katalogkontrollene besto; de aktive kontrollene gjelder ikke for en innebyggingsmodell (se merknaden ovenfor) | Delvis kjørt |

## Kjør de frakoblede testene

```powershell
python -W error -m unittest discover -s tests
```

De trenger verken SDK eller modell, og tar under ett sekund.

## Veien videre

Hvis du vil prøve en driftet modell i stedet, kan du se [tillegget om Microsoft Foundry](../X3-Foundry/README.md). Denne løsningen krever et Azure-abonnement og kan koste penger, og denne laben er ikke avhengig av den. Hvis du vil kjøre en liten chatmodell lokalt, kan du se [tillegget om Foundry Local](../X2-FoundryLocal/README.md).

## Filer i denne mappen

| Fil | Hva den er |
|---|---|
| `README.md` | Denne laben |
| `01_compare_embeddings.py` | Kommandolinjeskriptet og Foundry Local-adapteren |
| `embedding_tools.py` | Hjelpekoden: cosinus, bag of words, nærmeste nabo, poengberegning, formatering |
| `support_questions.json` | De 20 oppdiktede spørsmålene med fasitmerkene sine (samme fil som i X2) |
| `pairs.json` | De 8 oppdiktede setningsparene |
| `requirements.txt` | Den låste SDK-en |
| `tests/test_tools.py` | Frakoblede tester av hjelpekoden og dataene |
| `tests/test_lab.py` | Frakoblede tester av skriptet med en falsk SDK |
| `tests/test_docs.py` | Frakoblede tester som holder denne README-filen og koden synkronisert |

## Referanser

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Leksjon 14: Innebygginger](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->