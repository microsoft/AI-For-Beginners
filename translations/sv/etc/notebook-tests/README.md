# Reproducerbar körning av notebook-filer

Det här körverktyget hjälper bidragsgivare att visa vilka celler i en notebook-fil som faktiskt kördes, med
vilken källkodsversion och Python-miljö. Det sparar kopior av körda notebook-filer
och en JSON-rapport utan att ersätta källans notebook-filer.

En lyckad körning är inget bevis på modellens kvalitet. Granska lärandemålen,
utvärderingsmetoden och de uppmätta resultaten, liksom körningsrapporten.
Översättningsmappar undantas alltid.

## Förbered en isolerad miljö

Använd den Python-version som stöds av lektionen du granskar. En virtuell
miljö håller dess paket åtskilda från andra lektioner och från systemets
Python. Installera först lektionens kompatibla beroenden och därefter körverktygen
från den här mappen.

Till exempel från lagringsplatsens rot i PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Använd organisationens godkända paketkälla eller routningsomslag för installationer.
Lägg inte in interna URL:er till paketflöden eller autentiseringsuppgifter i requirements-filer.
Körverktyget installerar inte paket eller hämtar PR-kod åt dig.

Körverktygen innehåller inte PyTorch, TensorFlow, datauppsättningar eller modellvikter.
Använd en separat miljö för varje inkompatibel beroendestack. Blanda inte
TensorFlow- och PyTorch-miljöerna för lektioner bara för att köra alla testsviter i ett
kommando.

## Kör en hel notebook-fil

Granska först notebook-koden: när den körs kan den hämta data, skapa filer i
lektionskatalogen och komma åt din miljö. Körverktyget är ingen sandlåda.
Varje notebook-fil får en ny kärna som använder samma Python-körbara fil som startar
körverktyget, oavsett vilket kärnnamn som sparats i notebook-filen.

Källroten kan vara den här utcheckningen eller en separat utcheckning av den exakta PR-
versionen. Välj en ny evidenskatalog **utanför** den utcheckningen:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Använd `--notebook` mer än en gång för att köra flera notebook-filer. Alternativt väljer du
en fördefinierad testsvit:

| Testsvit | Källkodstäckning | Relaterad PR |
|---|---|---|
| `nlp` | Sju NLP-notebook-filer med PyTorch, inklusive GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introduktion till Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim-inbäddningar | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Dessa testsviter anger sökvägar, inte godkända eller sammanslagna implementationer. En notebook-fil
som saknas i den valda utcheckningen ger ett uttryckligt fel i stället för att hoppas över.
Rikta `--root` mot lämplig, granskad PR-utcheckning när du testar ett tillägg.
Behåll körskriptet från den här grenen och kör det mot den separata källan:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` är en gräns i sekunder **per cell**, inklusive tränings-/och nedladdnings-
celler. Ett fel eller en timeout gör att kommandot avslutas med en status som inte är noll och den
delvis körda notebook-filen bevaras. Befintliga evidenskataloger skrivs aldrig över.
Notebook-taggar som `skip-execution` eller `raises-exception` döljer inte fel.

## Tolka röktestresultat ärligt

En röktestkörning kör bara de första få icke-tomma kodcellerna. Den kan snabbt avslöja ett
import- eller konfigurationsfel, men visar inte att träning,
utvärdering eller senare övningar fungerar.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Rapporten anger `smoke_passed`, aldrig `passed`, även om notebook-filen är kortare
än röktestgränsen. En fullständig körning godtar aldrig `--max-cells`. Inget av körlägena
skriver tyst om modeller, minskar antalet epoker eller ersätter otillgängliga tillgångar.

## Tolka underlaget

Läs `report.json` tillsammans med de körda notebook-filerna under `notebooks/`.
Rapporterna innehåller Git-versionen och en flagga för lokala ändringar, SHA-256-hashar för källan, Python-
körbar fils/version, installerade paketversioner, begärt slumpfrö/enhet, cell-
antal, förfluten tid, beroendekonsistens och körningsfel.

Körverktyget rensar sparade utdata före körningen, kräver att `pip check` godkänns,
använder som standard CUDA-inställningar som visar CPU:n och initierar slumpgeneratorn i Python och alla installerade
NumPy- och/PyTorch-paket före varje notebook-fil. Använd `--device auto` för att behålla din
miljös GPU-synlighet och `--seed` för att ändra det initiala slumpfröet. Notebook-
kod kan åsidosätta dessa inställningar; dokumentera dess beteende. Enbart slumpfrön
garanterar inte identiska resultat mellan olika maskinvara, paketversioner eller datauppsättningar.

För reproducerbarhet använder du en ren utcheckning och behåller den kompatibla miljö-
specifikationen samt versionsförteckningen. En flagga för lokala ändringar varnar för att
enbart incheckningen inte räcker för att återskapa källan: bevara även den granskade patchen.
Paketförteckningar innehåller namn/och versioner, inte URL:er till privata register.
Körda utdata och felmeddelanden kan fortfarande innehålla känslig information;
granska artefakter innan du delar dem.

Använd följande ytterligare kontroller för de granskade bidragen:

| Område | Underlag att granska utöver lyckad körning |
|---|---|
| NLP-beroenden | Python-version som stöds, ren beroendelösning, faktiska modeller som används och eventuella utelämnade nedladdningar av förtränade vektorer. En modifierad eller ofullständig körning är inte en oförändrad fullständig körning. |
| DQN | Träning/belöningar vid utvärdering, antal episoder, slumpfrö och uppmätt CPU-körtid. Dra inte slutsatsen att träningen konvergerat bara för att inga undantag uppstod. |
| NER | Konsekvent hantering av ogiltiga/eller föräldralösa BIO-taggar mellan entitetsavkodaren och utvärderingen; ett litet uttryckligt exempel samt poäng på entitetsnivå för data som hållits utanför träningen. |
| Lightning | Faktiska anrop till tränings-, validerings- och testlooparna; loggarens/diagramutdata. `trainer.fit(...)` utövar inte testloopen. |
| Gensim | Artiklar med enbart okända ord, tom batchning och oberoende initiala inbäddningar för varje jämförelse. |

Körverktyget registrerar vad som hände; det intygar inte automatiskt att dessa
vetenskapliga kontroller är uppfyllda eller att kombinationer av paket som inte stöds är säkra.

## Testa körverktyget

Körverktygstesterna kör små, genererade notebook-filer i tillfälliga Git-lagringsplatser.
Ytterligare tester av lektionslogiken läser in faktiska definitioner från PyTorch-
introduktions- och genetiska algoritmer-notebook-filerna, med lättviktiga tensor-ersättningar
där det behövs. De kräver körverktygets beroenden, men inga ML-paket,
datauppsättningar eller modellnedladdningar.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testerna täcker bevarande av källan, val av tolks/arbetskatalog,
nya kärnor, synliga cellfel och timeouter, saknade notebook-filer, uttrycklig
rapportering av röktest, beroendekonflikter och undantagna sökvägar.
Lektionskontrollerna täcker parameter-/gradientuppdateringar, backtracking för N-drottningar och
utdata från PyTorch-segmenteringsmodellerna. För den sista kontrollen läser de
källkoden till notebook-filen och kontrollerar att modellerna returnerar råa poäng, vilket förlustfunktionen och
masktröskeln förutsätter. De visar inte att PyTorch körs i verkligheten eller att
träningen konvergerar.

NLP-hjälpfunktionerna och NER-regressionstesterna kräver dessutom NumPy från lektionens
beroenden, men inte PyTorch, TensorFlow, datauppsättningar eller modellnedladdningar:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Dessa läser in de faktiska hjälpfunktionerna och notebook-filens förberedelse-/och utvärderings-
celler. Lättviktiga ramverkssurrogat kontrollerar förlustvärden viktade efter antal exempel, okända
token, uppdelningar av meningar som hållits utanför träningen och utfyllnadsmasker; körning med hela ramverket
är fortfarande ett separat valideringssteg.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->