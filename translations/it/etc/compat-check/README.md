# Checker di compatibilità Python

Usa questa cartella per rispondere a una domanda prima di modificare una versione di Python nel
corso: **è possibile installare tutti i file dei requisiti di un profilo da wheel su
quel Python?**

Il checker interroga il resolver di pip. Non installa mai pacchetti e non compila
mai nulla dai sorgenti né esegue codice dei notebook. Un portatile con un solo Python
può quindi valutare Python 3.11, 3.12, 3.13, 3.14 e 3.15 su Windows e
Linux. La versione di Python di destinazione è solo un numero comunicato a pip.

> **Bozza per la revisione dei manutentori.** Nulla in questa cartella viene eseguito in CI. Il
> workflow in `ci-draft/` è tenuto fuori da `.github/` apposta.

## Contenuto di questa cartella

| Percorso | Scopo |
|---|---|
| `check_lane.py` | Il checker. Usa solo la libreria standard di Python. |
| `lanes.json` | Definizioni dei profili, insiemi di requisiti, piattaforme e lista dei fallimenti previsti. |
| `fixtures/` | Esecuzioni del resolver registrate, così i test e `--from-fixtures` funzionano offline. |
| `tests/` | Test unitari offline. Non avviano mai pip. |
| `ci-draft/lane-checks.yml` | Bozza di workflow GitHub Actions, non attivo. |

## Eseguire un profilo

1. Dalla radice del repository, crea un piccolo ambiente per il checker. Usa
   Python 3.10 o versioni successive: i test unitari funzionano con 3.10, 3.11, 3.12, 3.13, 3.14
   e 3.15; le versioni precedenti non sono state provate. Non è necessario che Python del profilo
   sia installato.

   ```powershell
   python -m venv .venv-compat
   ```

   Su Linux o macOS usa `python3 -m venv .venv-compat`, ed esegui
   `./.venv-compat/bin/python` ovunque i comandi qui sotto indichino
   `.\.venv-compat\Scripts\python.exe`. Il checker richiede a pip `--report`
   come opzione ed è stato testato solo con pip 26.1 e 26.3, quindi usa pip 26 o versioni successive.

2. Controlla un profilo o tutti:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Leggi la riga di stato per ciascun file dei requisiti (vedi la tabella qui sotto). Il
   codice di uscita è `0` se tutti i file vengono risolti o sono fallimenti previsti, `1`
   se il controllo di un profilo non è riuscito e `2` se c'è un problema con lo strumento,
   l'indice o `lanes.json`. Un `2` non è una prova relativa al profilo: eseguilo di nuovo.

pip legge l'indice dei pacchetti dalla **tua configurazione di pip**. Il checker
non accetta un'opzione per l'indice, non ne stampa mai l'indirizzo e non
lo scrive mai su un file. Non aggiungere a nessun
file di questa cartella un indirizzo dell'indice, un token o una credenziale.

## Leggere il risultato

| Stato | Significato |
|---|---|
| `RESOLVES` | pip ha trovato un wheel per ogni pacchetto per questa versione di Python e questa piattaforma. |
| `NO WHEEL FOR <platform>` | Almeno un requisito non ha un wheel installabile. Le righe che indicano gli impedimenti specificano il pacchetto, la versione e il motivo (per esempio `Requires-Python`, nessun wheel per questo tag oppure solo una release candidate). |
| `CONFLICT` | Ogni pacchetto ha un wheel, ma non è possibile soddisfare tutti i vincoli insieme. I pacchetti in conflitto sono indicati. |
| `EXPECTED-FAIL` | L'insieme fallisce come `lanes.json` previsto e viene stampato il motivo. |
| `UNEXPECTED-PASS` | Un insieme elencato come fallimento previsto ora viene risolto. Rimuovilo da `expected_fail` e festeggia. |
| `ERROR` | Si è verificato un problema con lo strumento o con l'indice (timeout, errore HTTP). Riprova. |

La tabella dei pacchetti elenca ogni pacchetto risolto, con la sua versione e il tag del wheel.
Un `*` indica un pacchetto specificato nel file dei requisiti. Gli altri sono stati
installati come dipendenze.

Un impedimento contrassegnato come `(needed by <package>)` è una dipendenza che pip ha risolto tramite
un altro pacchetto. La nota di pip sulle release ignorate non indica a quale progetto
appartiene ciascuna release, quindi il checker non usa quella nota per questo tipo di impedimento
né per alcun impedimento rilevato durante l'esecuzione con più requisiti. Segnala
`no-wheel` a meno che pip stesso non indichi che il pacchetto richiede una versione diversa di
Python. Il checker usa la nota solo quando interroga pip su un singolo requisito
da solo. Ecco perché `--no-diagnose`, che salta queste esecuzioni con un solo requisito,
mostra un pacchetto la cui release più recente richiede un'altra versione di Python come `no-wheel`.

Per avere il quadro completo per una versione di Python, controlla direttamente un file dei requisiti:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Per compilare una matrice con più versioni di Python e piattaforme (ci vuole un po';
`--record` salva ogni cella e `--reuse` salta le celle già salvate):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Usa `--list` per visualizzare tutti gli insiemi di requisiti, le piattaforme e i profili.

## Come funziona

Per ogni cella (un insieme di requisiti, una versione di Python, una piattaforma) il checker esegue

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

e legge il rapporto JSON dall'output di pip. Non viene installato nulla e il
rapporto (che contiene gli indirizzi di download) viene ripulito in memoria, quindi quegli
indirizzi non vengono mai scritti su un file.

- **Perché è economico:** l'indice fornisce i metadati dei pacchetti, quindi pip non
  scarica wheel di grandi dimensioni per risolvere i requisiti.
- **Perché `--only-binary=:all:`:** il corso non dovrebbe compilare pacchetti sul
  portatile di chi apprende. Un pacchetto disponibile solo come sorgente è considerato «senza wheel».
- **Marker dell'ambiente:** il checker comunica a pip quali valori `sys_platform`,
  `os_name` e simili si applicano alla piattaforma di destinazione. È possibile sovrascrivere solo i marker
  elencati in `allowed_marker_overrides` .
- **Righe ignorate:** se il marker di una riga è falso per la versione di Python di destinazione (per
  esempio `foundry-local-sdk>=2.5.0; python_version < "3.15"` controllata con la versione 3.15),
  pip ignora la riga senza segnalare errori. Il checker stampa un `note:` per ogni
  riga ignorata, così un marker non può nascondere per sbaglio l'assenza di un wheel. Per fare in modo che
  pip segnali l'errore chiaramente, specifica un limite minimo semplice e non impostare il marker.
- **Individuare la causa:** quando un intero file non viene risolto, il checker verifica ciascun
  requisito singolarmente, rimuove quelli che non vengono risolti e risolve di nuovo gli altri.
  È così che una singola esecuzione del profilo può indicare più impedimenti (e come viene distinto un conflitto reale
  dall'assenza di un wheel).
- **Release candidate:** se è possibile installare solo una versione preliminare, lo stato
  è `NO WHEEL` a meno che l'insieme non richieda `pre` in `lanes.json`.

### Piattaforme

| Nome in `lanes.json` | Corrisponde a |
|---|---|
| `win_amd64` | Windows su x86-64. |
| `manylinux2014_x86_64` | Linux con il tag wheel comune più vecchio. |
| `manylinux_2_28_x86_64` | Linux con una versione attuale di glibc. Usa questa per i profili Linux: NumPy 2.3 e versioni successive pubblicano solo wheel `manylinux_2_27` e `manylinux_2_28` , quindi `manylinux2014_x86_64` restituisce falsi risultati «nessun wheel» per quei pacchetti. |
| `macosx_14_0_arm64` | macOS su Apple silicon. |

## Modificare un profilo

Tutto si trova in `lanes.json`.

1. Per aggiungere un insieme di requisiti, aggiungi una voce sotto `requirement_sets`. Indicalo
   a un file (`"file": "requirements.txt"`), a `pip:` elenco di un file conda
   (`"file": "environment.yml", "section": "pip"`)oppure elenca le righe direttamente
   (`"inline": ["numpy>=2"]`).
2. Per usarlo in un profilo, aggiungine il nome a `sets`del profilo. Questi insiemi devono essere risolvibili.
3. Per registrare un problema noto, sposta l'insieme in `expected_fail` con i
   pacchetti e una motivazione di almeno una frase:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Esegui di nuovo il profilo. Quando un impedimento viene risolto, vedrai `UNEXPECTED-PASS`,
   come segnale per aggiornare `lanes.json` e il piano.

## Registrare le esecuzioni per i test

I fixture contengono le risposte del resolver, con tutti gli indirizzi rimossi. Per ogni esecuzione di pip,
un fixture conserva le righe dei requisiti, il codice di uscita, il testo di errore di pip e
un rapporto ripulito: nome del pacchetto, versione, nome del file wheel e indicazione se è stato
richiesto, ritirato o limitato da `Requires-Python`. Non conserva mai un indirizzo di download
, un hash di file, l'indirizzo dell'indice o un percorso locale. Rigenerali
dopo aver modificato `lanes.json` o un file dei requisiti:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Riproduci senza pip né rete:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Un fixture è «obsoleto» quando sono cambiate le righe dei requisiti, la versione di Python, la
piattaforma o le sovrascritture dei marker. Invece di
fare ipotesi, il checker lo segnala.

## Eseguire i test

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

I test sono offline. Verificano anche che nessun file incluso contenga URL,
link di download, hash di file o percorsi locali.

## Cosa non può dirti il checker

- **Pacchetti conda.** `pytorch`, `torchvision` e `opencv` nei file conda
  non sono pacchetti pip e non vengono controllati. L'
  `conda-pins-proxy` insieme chiede a pip solo informazioni sugli stessi vincoli di versione
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` e così via). Le build conda
  sono separate, quindi considera quell'insieme un'indicazione, non una prova.
- **Se il codice funziona.** Un insieme risolto può comunque non funzionare all'importazione o durante l'esecuzione
  . Usa `etc/notebook-tests` per eseguire i notebook.
- **La realtà upstream.** Il risultato descrive l'indice dei pacchetti che pip è
  configurato per usare. Potrebbe esistere un wheel più recente su un altro indice e un indice
  potrebbe essere in ritardo rispetto al registro pubblico.
- **CI pubblico.** I runner ospitati da GitHub usano il registro pubblico. Un'esecuzione riuscita
  in quell'ambiente mostra cosa fornisce il registro pubblico. Non dimostra che l'indice
  sul tuo computer fornisca gli stessi file.
- **Pacchetti installati da Git.** Le righe dei requisiti con URL o percorsi vengono
  rifiutate apposta, così un file dei requisiti non può indirizzare il checker a un altro indice.

Se interrompi un'esecuzione prima del termine, elimina la cartella `.compat-check-work` che lascia
oppure scegli un'altra destinazione con `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->