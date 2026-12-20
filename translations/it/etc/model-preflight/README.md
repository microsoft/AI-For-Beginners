# Verifiche preliminari dei modelli

Due brevi controlli che aiutano un collaboratore a dimostrare, con prove datate, che un
modello può essere usato in una lezione. Esegui un controllo prima che un esempio che dipende da un modello
venga unito o pubblicato e conserva il risultato con la pull request.

| Strumento | A quale domanda risponde | File |
|---|---|---|
| Verifica preliminare del ciclo di vita | Questo modello cloud, con questa precisa versione, area geografica e tipo di distribuzione, sarà ancora disponibile sei mesi di calendario dopo la data di revisione? | `lifecycle_preflight.py` |
| Verifica preliminare di Foundry Local | È possibile usare questo alias di Foundry Local in una lezione su una macchina con l'SDK fissato? | `foundry_local_preflight.py` |

Entrambi gli strumenti usano solo la libreria standard di Python. Ciascuno è un insieme di
funzioni che accettano una data di riferimento e dei dati e restituiscono una decisione con
le relative motivazioni, oltre a una semplice interfaccia a riga di comando. La verifica preliminare del ciclo di vita legge due file JSON
che fornisci e non effettua chiamate di rete. La verifica preliminare di Foundry Local legge
file di catalogo salvati; solo la `--live` sonda facoltativa usa l'SDK installato.
Nessuno dei due strumenti scarica un modello o avvia il servizio Foundry Local.

| Codice di uscita | Decisione | Significato |
|---|---|---|
| 0 | ACCETTATO | Tutti gli elementi hanno superato tutte le regole. |
| 1 | RIFIUTATO | Almeno una regola ha rifiutato un elemento. |
| 2 | NON ESEGUITO | Non è stato dimostrato nulla: mancavano dati, strumenti o accesso. Non si tratta di un errore né di un'approvazione. Anche una riga di comando non analizzabile restituisce il codice 2. |

Ogni strumento stampa il risultato JSON su stdout e un breve riepilogo su stderr. In
PowerShell, leggi il codice di uscita da `$LASTEXITCODE`. `--output PATH` scrive anche
il JSON in un file UTF-8.

Un risultato accettato è una registrazione datata, non una garanzia. I provider possono modificare una
pianificazione, anche con un ritiro d'emergenza. Esegui di nuovo la verifica preliminare
prima dell'unione e della pubblicazione, poi ogni mese e immediatamente
dopo un avviso relativo al ciclo di vita. Non esiste intenzionalmente un elenco di modelli «sicuri»: la
prova è la decisione. Le verifiche preliminari non controllano autorizzazioni, quote,
connessioni o supporto degli strumenti per una distribuzione cloud.

## Eseguire i test

Dalla radice del repository:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

I test non richiedono rete, una sottoscrizione Azure né Foundry Local. Usano
i file in `fixtures/` e doppi di test e falliscono se una verifica preliminare apre una
connessione di rete. Sono eseguiti correttamente con Python 3.10, 3.11, 3.12, 3.13, 3.14 e 3.15.2
(eseguiti solo su Windows, il 2026-12-12). Alcuni test scrivono cartelle temporanee `scratch-*`
accanto ai file di test e le rimuovono; elimina quelle rimaste dopo un'esecuzione
interrotta.

## Verifica preliminare del ciclo di vita

### Cosa decide

Per ogni esempio distribuito, la verifica preliminare prende la tupla di modello, versione esatta,
area geografica, tipo di distribuzione e criterio di aggiornamento e la confronta con un record del ciclo di vita.
Le dipendenze nascoste (un valutatore, un modello per strumenti, una definizione di agente o un
router) sono soggette alle stesse regole e una dipendenza che non le supera comporta il rifiuto dell'esempio. Un
nome di distribuzione o una variabile d'ambiente non identifica un modello: annota
a cosa corrisponde.

La data limite è la data di riferimento più sei mesi di calendario, limitata all'ultimo
giorno del mese: 2026-12-11 dà 2027-06-11 e 2026-08-31 dà 2027-02-28. Un
esempio viene accettato solo quando sia la deprecazione sia il ritiro sono
successivi alla data limite. Una tappa che coincide con la data limite comporta il rifiuto. Dopo il
ritiro, le richieste al modello restituiscono `410 Gone`.

Lo strumento applica un criterio restrittivo in caso di dubbio. Esistono due tipi di rifiuto:

| Tipo | Quando | Cosa può fare il collaboratore |
|---|---|---|
| escluso | Le prove indicano che il modello non è adatto: fase di anteprima, legacy, in deprecazione, deprecato o ritirato; una tappa compresa nell'intervallo; oppure un criterio di aggiornamento o una distribuzione che può passare a un'altra versione. | Scegliere un altro modello. |
| non verificato | Le prove mancano, sono obsolete, contraddittorie o riguardano un'altra area geografica, un altro tipo di distribuzione o un'altra versione; oppure una data è solo un limite inferiore che non è successivo alla data limite. | Correggere le prove oppure proporre solo l'esercitazione locale. |

### Limiti inferiori e fasi

Un record può indicare una data come limite inferiore, cioè «non precedente a». Un limite
inferiore successivo alla data limite supera il controllo; uno coincidente o precedente non è verificato, perché
non è noto che la data effettiva sia successiva. I limiti inferiori sono consentiti solo quando il
record indica `cloud` è `public` e `fine_tuned` è `false`. La decisione di stabilire se un
editore rispetti un ciclo di vita eccezionale spetta al revisore, non allo
strumento.

Non dedurre un limite inferiore basandoti soltanto sui calcoli delle policy. La data di
ritiro pubblicata per `gpt-5.2` la versione `2025-12-11` è 2027-06-08, tre giorni prima della
data della versione più 18 mesi (2027-06-11), perciò una data calcolata in base alla
policy può essere successiva a quella effettiva. Indica un limite inferiore solo quando è
garantito da un documento e specifica tale documento nelle prove.

Solo `GenerallyAvailable` (o `GA`) viene superato. L'API Models può segnalare anche
`Stable`, che la verifica preliminare considera non verificato: conferma la fase nel programma di ritiro e registra
il ritiro `GenerallyAvailable` insieme alle prove.

### Input

Due file JSON. I dati di esempio in `fixtures/lifecycle/` mostrano tutti i campi.

L'inventario è un oggetto con un `samples` elenco (è accettato anche un elenco semplice), un elemento
per ogni esempio distribuito:

| Campo | Significato |
|---|---|
| `sample_path` | Il file del notebook, dello script o della lezione che usa il modello. |
| `publisher` | Facoltativo. L'editore del modello. |
| `model` | Il nome del modello assegnato dal provider. |
| `version` | La versione esatta sottoposta a revisione. `latest`, `default`, `auto` e un valore vuoto comportano il rifiuto. |
| `location` | L'area geografica Azure della distribuzione. |
| `deployment_type` | Lo SKU della distribuzione, ad esempio `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` è accettato anche). Un criterio che può spostare la distribuzione a un'altra versione comporta il rifiuto. |
| `resolved_version` | Facoltativo. La versione attualmente servita dalla distribuzione. Un valore diverso da `version` comporta il rifiuto in quanto alias modificato. |
| `dependencies` | Facoltativo. Dipendenze nascoste, ciascuna con un `role` e gli stessi campi della tupla, ad esempio un modello di valutazione. |

I dati sul ciclo di vita sono un oggetto con un `records` elenco (è accettato anche un elenco semplice)
e `authenticated`:

| Campo | Significato |
|---|---|
| `model`, `version`, `location`, `deployment_type` | La tupla descritta dal record. Un record relativo a un'altra area geografica o a un altro tipo di distribuzione non costituisce una prova per questo caso. |
| `cloud`, `fine_tuned` | Sono entrambi necessari per consentire un limite inferiore: `public` e `false`. |
| `stage` | `GenerallyAvailable` o `GA` supera il controllo. `Preview` e `Legacy` sono esclusi, così come `Deprecating`, `Deprecated` e `Retired`. |
| `deprecation_date`, `retirement_date` | Una data come `2027-06-08` oppure una data e un'ora. Un valore mancante o non valido non è verificato. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` quando la data è solo un limite inferiore. |
| `deprecation_evidence`, `retirement_evidence` | Testo che indica la provenienza di ciascuna data. Obbligatorio. |
| `sources` | Almeno una fonte: un collegamento alla documentazione o il comando eseguito. |
| `checked_utc` | La data UTC in cui sono stati letti i dati. Un controllo con una data anteriore di oltre un mese di calendario alla data di riferimento è obsoleto. |
| `authenticated` | Dichiarato autonomamente: la verifica preliminare non può controllarlo. `false` significa che i dati sono stati esportati senza autenticazione; non costituisce una prova e l'esecuzione è NON ESEGUITA. |

### Esecuzione

Passa `--reference-date` per mantenere invariato il risultato ogni giorno; omettilo
per usare la data odierna in UTC.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

L'inventario di regressione contiene `gpt-5.2` la versione `2025-12-11`, `gpt-4o-mini`
la versione `2024-07-18` e un modello Mistral la cui deprecazione compare solo in una nota a piè di pagina del
programma. In quella data, tutti e tre vengono rifiutati:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

I dati esportati senza autenticazione non costituiscono una prova. L'esecuzione è NON
ESEGUITA e non effettua chiamate di rete:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Per esaminare i tuoi esempi, indirizza lo stesso comando ai tuoi file:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Anche un inventario vuoto, un file mancante o illeggibile e un file del ciclo di vita senza
record sono considerati NON ESEGUITI, perché non è stato controllato nulla.

### Leggere il risultato

Ogni esempio riceve un record di revisione nell'elenco JSON `review_records` . Incolla
il record nella pull request.

| Campo del record di revisione | Chiave JSON |
|---|---|
| Percorso dell'esempio | `sample_path` |
| Modello e versione | `model`, `version` e `resolved_version` |
| Area geografica | `location` e `deployment_type` |
| Fase | `stage` |
| Prove per entrambe le tappe | `deprecation.evidence` e `retirement.evidence`, ciascuna con il relativo `date` e `basis` (`exact` o `lower_bound`) |
| Fonti | `sources` |
| Data di controllo UTC | `checked_utc` |
| Revisore | `reviewer` |
| Data limite | `cutoff` |
| Decisione | `decision`, `rejection_kind` e `reasons` |
| Prossima revisione | `next_review`: un mese dopo la data di riferimento, o prima se una tappa sta per entrare nell'intervallo. È prevista solo per un esempio accettato. |

La chiave di primo livello `network_calls` è sempre `0`. È una costante, non una
misurazione: i test di protezione verificano che nessuno dei due strumenti importi un modulo di rete
e che un'esecuzione non apra socket.

### Raccogliere i dati in sola lettura

Usa fonti in sola lettura e indicale in `sources`:

- Il programma di ritiro dei modelli e la policy di ritiro su Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  e
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- L'elenco dei modelli per area geografica (Models - List, API 2024-10-01), che riporta
  `lifecycleStatus` e `deprecation.inference`, la data di ritiro:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  La query di Azure CLI `az cognitiveservices model list --location <region>`
  legge i metadati dei modelli per area geografica. Il formato del relativo output non è stato verificato per
  questo strumento; copia quindi manualmente i valori nel JSON e indica il comando come
  fonte.

Secondo il riferimento delle autorizzazioni di Learn, per elencare i modelli è necessario
`Microsoft.CognitiveServices/locations/models/read` e per elencare le distribuzioni
è necessario `Microsoft.CognitiveServices/accounts/deployments/read`. Il ruolo predefinito
Reader dispone di `*/read` nel piano di controllo, quindi copre entrambe le operazioni. Queste informazioni provengono
dalla documentazione; non sono state verificate su una sottoscrizione.

Non inserire mai in questi file chiavi, token, ID tenant o sottoscrizione né endpoint.
I test esaminano i file di questa cartella alla ricerca di GUID, percorsi di risorse Azure e
nomi host di endpoint, token bearer, stringhe simili a chiavi e percorsi di profili utente,
ma non possono esaminare i tuoi file.

### Convalidare una distribuzione condivisa (docenti)

Una distribuzione condivisa è una distribuzione a cui una classe accede tramite una connessione di progetto o
un gateway. Questi passaggi leggono solo metadati:

1. Leggi il nome del modello, la versione e l'editore della distribuzione (`properties.model`),
   il relativo SKU (`sku.name`) e l'opzione di aggiornamento (`properties.versionUpgradeOption`).
   La documentazione di riferimento Deployments - List (API 2024-10-01) li descrive:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Il comando dell'interfaccia della riga di comando di Azure per elencare le distribuzioni non è stato verificato qui.
2. Scrivi una voce di inventario. `deployment_type` è il nome dello SKU. Inserisci la
   versione che hai esaminato in `version` e la versione attualmente usata dalla distribuzione
   in `resolved_version`; le versioni non corrispondenti vengono rifiutate. La politica di aggiornamento deve essere
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` e
   `OnceCurrentVersionExpired` può spostare la distribuzione a un'altra versione, mentre
   una distribuzione senza una versione esplicita ne ottiene una predefinita che può cambiare.
3. Elenca le dipendenze nascoste (valutatori, modelli di strumenti, definizioni di agenti,
   router) come `dependencies`.
4. Quando una connessione di progetto o un gateway si trova davanti al modello, controlla
   entrambi i lati e la versione effettiva del backend. Una connessione funzionante non equivale all'
   approvazione del modello.
5. Esegui di nuovo il controllo preliminare dopo ogni modifica a versione, area o SKU, dopo un
   avviso del provider e ogni mese.

## Controllo preliminare di Foundry Local

### Cosa verifica

I controlli vengono eseguiti in questo ordine. Python e l'SDK provengono dall'ambiente, i
controlli del catalogo da due file di catalogo salvati e la verifica da un'esecuzione effettiva:

1. Python è dalla versione 3.11 alla 3.14, l'intervallo dell'SDK fissato.
2. La versione installata di `foundry-local-sdk` corrisponde esattamente alla versione fissata.
3. L'alias è nel catalogo. Non viene sostituito con nessun altro modello.
4. L'alias e la relativa variante CPU provengono dalla `Public` fonte con licenza
   `apache-2.0` o `MIT` e la variante CPU indica una dimensione di download. La
   dimensione viene riportata affinché chi apprende possa conoscerla prima di qualsiasi download.
5. Una lezione sugli agenti richiede che il flag di chiamata degli strumenti del catalogo sia true. Un flag false
   e un flag non riportato dal catalogo rendono entrambi il modello non idoneo.
6. La verifica ha esito positivo. L'idoneità di un modello dipende da ciò che fa, non da un flag: un modello
   può riportare il flag come true e fallire comunque il ciclo completo degli strumenti. Una lezione di chat
   richiede una risposta breve, mentre una lezione sugli agenti richiede un ciclo completo degli strumenti.

Senza `--live` non è possibile eseguire la verifica, quindi il risultato migliore è NOT EXECUTED
(`probe_not_run`, oppure `sdk_not_installed` se manca l'SDK). Solo una verifica
superata dà esito ACCEPTED. Un rifiuto prevale sempre su una motivazione NOT EXECUTED, ed entrambi
vengono elencati.

In questo caso un alias mancante comporta un rifiuto. In una lezione, risolvi l'alias nel codice al
momento dell'esecuzione e salta l'operazione con un messaggio chiaro; non sostituirlo mai con un altro modello.

### Salva il catalogo

Lo strumento legge il catalogo da due file salvati dall'interfaccia della riga di comando di Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

La prima esecuzione di tale interfaccia avvia il servizio Foundry Local e potrebbe scaricare
provider di esecuzione. Il controllo preliminare non esegue mai l'interfaccia. Windows PowerShell 5.1
scrive in UTF-16 quando si reindirizza l'output con `>`; lo strumento legge solo UTF-8 e segnala un errore
`catalog_unreadable` anziché fare supposizioni.

### Eseguilo

Una lezione sugli agenti con un alias il cui flag nel catalogo è false:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

La data del controllo è la data odierna in UTC. Questa macchina non ha Foundry Local, quindi
il rifiuto viene elencato accanto alla motivazione NOT EXECUTED. Un alias che supera
tutti i controlli del catalogo su una macchina senza Foundry Local dà NOT EXECUTED, che
non è mai un errore e non comporta mai un download:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python e l'SDK

| Python | SDK installato | Risultato |
|---|---|---|
| dalla versione 3.11 alla 3.14 | `foundry-local-sdk` 2.4.1 | Continua con i controlli del catalogo. |
| dalla versione 3.11 alla 3.14 | Qualsiasi altra versione | REJECTED, `sdk_outside_pin`. |
| dalla versione 3.11 alla 3.14 | Nessuno | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 o versioni successive, oppure inferiori alla 3.11 | Qualsiasi | REJECTED, `python_version_unsupported`. |

Fissa la versione dell'SDK nei requisiti di una lezione in questo modo:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

I pacchetti wheel 2.4.1 e 2.5.0 dichiarano `Requires-Python: <3.15,>=3.11`. Senza l'indicatore
pip su Python 3.15 risolve silenziosamente alla vecchia linea 1.2.x (È stato rilevato
1.2.4) anziché un errore. Con l'indicatore, pip genera un errore chiaro. Non eseguire mai
`pip install foundry-local`: quel nome è un segnaposto di terze parti non correlato.
Installa dal repository di pacchetti approvato dalla tua organizzazione. Il controllo preliminare è
più rigoroso di quello di pip `==`: una versione pre-release, post-release o locale come
`2.4.1+cpu` non è `sdk_outside_pin`.

I test rapidi registrati al momento della scelta della versione fissata hanno mostrato che il flusso
dello strumento meteo ufficiale rispondeva correttamente con `qwen2.5-0.5b` con SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
e 2.4.1, mentre l'SDK 2.5.0 lo rifiutava. Esegui la verifica effettiva prima di modificare la
versione fissata.

### Verifica effettiva

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Con `--live` e senza file di catalogo, gli elenchi degli alias e delle varianti provengono dall'SDK
installato. Se sono presenti entrambi i file di catalogo, il catalogo viene fornito dai file e l'SDK
viene usato solo per la verifica. `--cache-dir` indirizza l'SDK a una cache dei modelli.

- La variante deve essere già nella cache locale. Una variante non memorizzata nella cache viene
  saltata (con esito NOT EXECUTED, `probe_skipped`) e non viene mai scaricata.
- Una lezione di chat ha esito positivo con una risposta da 1 a 40 parole.
- Una lezione sugli agenti supera il ciclo completo con uno strumento di sola lettura,
  `lookup_course_topic`: il modello deve chiamare lo strumento, usare il nome corretto e
  argomenti validi; la ricerca deve trovare l'argomento e la risposta finale deve
  usare il risultato.
- Il testo dell'errore di verifica viene troncato a 500 caratteri. Potrebbe contenere percorsi locali, quindi
  leggilo prima di condividerlo.
- Il controllo preliminare non chiama mai le funzioni dell'SDK che scaricano un modello o i
  provider di esecuzione, registrano un modello o avviano un servizio Web. Un test fallisce se
  uno di questi nomi compare nel codice.
- Il percorso effettivo non è stato eseguito con un SDK reale. Vedi la fine di questo file.

### Ciclo di vita dei modelli locali

Non è stata trovata alcuna politica di ciclo di vita o di ritiro di Foundry Local. Registra "nessun avviso
trovato", insieme alla data e alle fonti consultate, nella richiesta pull e
controlla di nuovo prima della pubblicazione e ogni mese. Il controllo preliminare non può farlo
al posto tuo. Può solo rilevare che un alias non è più nel catalogo (`alias_missing`).

Un alias `phi-3` aggiunge l'avviso `older_family`: preferisci una famiglia più recente nei nuovi
esempi. È una preferenza per mantenere l'attualità, non un avviso di ritiro, e un avviso
non modifica mai la decisione.

## Regole e relativi test

Ogni regola, motivazione NOT EXECUTED e avviso ha un test denominato `test_` e il relativo
codice. Un test di controllo in `tests/test_guards.py` fallisce quando queste tabelle e il
codice non corrispondono.

### Regole del ciclo di vita

| Regola | Tipo | Significato | Test |
|---|---|---|---|
| `inventory_incomplete` | non verificato | Manca il percorso di esempio, il modello, la località o il tipo di distribuzione. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | non verificato | La versione è vuota, latest, default o auto, anziché la versione esatta esaminata. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | escluso | La versione risolta per la distribuzione è diversa da quella esaminata. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | escluso | La politica di aggiornamento può spostare la distribuzione a un'altra versione. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | non verificato | Non è registrata alcuna politica di aggiornamento. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | non verificato | Non esiste un record del ciclo di vita per il modello e la versione. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | non verificato | I record riguardano un'altra località, quindi per questa non è documentato nulla. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | non verificato | I record riguardano un altro tipo di distribuzione, quindi per questa non è documentato nulla. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | non verificato | Due record per la stessa combinazione non concordano sulla fase o sulle date. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | escluso | La fase è un'anteprima. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | escluso | La fase è legacy. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | escluso | La fase è in fase di deprecazione, deprecata o ritirata. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | non verificato | La fase non è a disponibilità generale né una di quelle note al controllo preliminare (per esempio, Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | non verificato | La data di deprecazione manca o non è una data valida. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | non verificato | La data di ritiro manca o non è una data valida. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | escluso | La deprecazione avviene entro o prima della data limite (non verificato quando la data è un limite inferiore). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | escluso | Il ritiro avviene entro o prima della data limite (non verificato quando la data è un limite inferiore). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | non verificato | Un limite inferiore è valido solo per il cloud pubblico e per un modello non sottoposto a fine-tuning. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | non verificato | Una tappa fondamentale non ha un testo che indichi la fonte della relativa data. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | non verificato | Il record non elenca alcuna fonte. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | non verificato | La data del controllo UTC manca, non è una data valida o è successiva alla data di riferimento. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | non verificato | Il controllo risale a più di un mese di calendario prima della data di riferimento. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | escluso, oppure non verificato quando la dipendenza | nascosta (valutatore, modello di strumento, definizione di agente, router) non ha superato le stesse regole. | `LifecycleRuleTests.test_ineligible_dependency` |

### Ciclo di vita: NOT EXECUTED

| Motivo | Tipo | Significato | Test |
|---|---|---|---|
| `no_inventory` | non eseguito | L'inventario non elenca alcun esempio distribuito, quindi non è stato controllato nulla. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | non eseguito | Non ci sono record del ciclo di vita, quindi non è possibile documentare nulla. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | non eseguito | I dati del ciclo di vita sono stati esportati senza autenticarsi; non costituiscono una prova. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | non eseguito | Manca un file di dati, non è un JSON UTF-8 o ha una struttura errata. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Regole di Foundry Local

| Regola | Tipo | Significato | Test |
|---|---|---|---|
| `python_version_unsupported` | rifiutato | Python è al di fuori dell'intervallo da 3.11 a 3.14 previsto per l'SDK fissato. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | rifiutato | foundry-local-sdk installato non corrisponde esattamente alla versione fissata. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | rifiutato | L'alias non è nel catalogo. Non viene sostituito con nessun altro modello. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | rifiutato | Il record dell'alias o la relativa variante CPU non proviene dalla fonte Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | rifiutato | La licenza manca o non è apache-2.0 o MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | rifiutato | L'alias non ha una variante CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | rifiutato | La variante CPU non indica una dimensione di download. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | rifiutato | Una lezione con agente richiede l'uso di strumenti e il flag del catalogo è false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | rifiutato | Una lezione con agente richiede l'uso di strumenti e il catalogo non contiene il flag. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | rifiutato | La verifica è stata eseguita e il modello non l'ha superata, qualunque sia il valore del flag. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NON ESEGUITO

| Motivo | Tipo | Significato | Test |
|---|---|---|---|
| `sdk_not_installed` | non eseguito | foundry-local-sdk non è installato, quindi Foundry Local non è disponibile qui. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | non eseguito | Non sono stati forniti dati del catalogo. Passa entrambi i file del catalogo oppure usa --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | non eseguito | Manca un file del catalogo, non è un JSON UTF-8 oppure ha una struttura errata. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | non eseguito | Non è stata richiesta alcuna verifica dal vivo. Passa --live con la variante memorizzata nella cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | non eseguito | La variante non è nella cache locale dei modelli; questa verifica preliminare non scarica nulla. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | non eseguito | Non è stato possibile aprire il runtime dal vivo. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: avvisi

| Avviso | Tipo | Significato | Test |
|---|---|---|---|
| `older_family` | avviso | La famiglia phi-3 è più datata; per i nuovi esempi è preferibile una famiglia più recente. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | avviso | La verifica è terminata, ma la chiusura dell'SDK non è riuscita. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Altri casi e relativi test

| Caso | Test |
|---|---|
| Una tupla idonea e comprovata, con entrambe le tappe successive, viene accettata | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Una tappa che coincide con la data limite viene rifiutata | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Un limite inferiore un giorno dopo la data limite viene accettato | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Se una delle tappe ricade nella finestra, il campione viene rifiutato | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| La data limite è fissata all'ultimo giorno del mese | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versione 2025-12-11 con ritiro il 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versione 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Una deprecazione indicata solo in una nota a piè di pagina | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Ogni fixture di rifiuto attiva la propria regola | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Un valutatore già deprecato rifiuta il campione | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Un'esportazione non autenticata è NON ESEGUITO | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Ogni esito del ciclo di vita riporta zero chiamate di rete | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Una lezione di chat viene accettata solo dopo aver superato una verifica | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Una lezione con agente viene accettata solo dopo un round trip degli strumenti riuscito | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Un computer senza Foundry Local riporta NON ESEGUITO e non viene aperto nulla | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Un'esecuzione dal vivo non tocca una variante non memorizzata nella cache | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixture

Tutte le fixture sono JSON offline con un `description`. Nessuna contiene un tenant,
un abbonamento, un nome di distribuzione, una chiave o un endpoint.

| Fixture | Contenuto |
|---|---|
| `lifecycle/records.json` | Record del ciclo di vita. I `gpt-5.2`, `gpt-4o-mini` e `mistral-document-ai-2512` record contengono valori letti dall'elenco regionale dei modelli e dal calendario dei ritiri il 2026-12-11 (la `gpt-5.2` deprecazione è un limite inferiore). Ogni `example-*` record è SINTETICO. |
| `lifecycle/records_unauthenticated.json` | Un'esportazione tentata senza autenticarsi. |
| `lifecycle/inventory_eligible.json` | Campioni SINTETICI accettati il 2026-12-11. |
| `lifecycle/inventory_regression.json` | I tre campioni di regressione, tutti rifiutati il 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Campioni SINTETICI che attivano ciascuno una regola. |
| `lifecycle/inventory_empty.json` | Nessun campione: NON ESEGUITO. |
| `foundry_local/aliases.json` | La struttura di `foundry model list -o json`: nove record copiati da un'esportazione reale e tre record SINTETICI `example-*` per le regole relative a origine, licenza e dimensione. |
| `foundry_local/variants.json` | La struttura di `foundry model list --variants -o json`, con la stessa suddivisione tra dati reali e SINTETICI. |
| `foundry_local/environments.json` | Combinazioni specifiche di Python e SDK, tra cui Python 3.15 e gli SDK 2.5.0 e 1.2.4. Sono descrizioni, non interpreti reali. |
| `foundry_local/probe_results.json` | Risultati delle verifiche usati come sostituti di test. I due errori sono registrati con l'SDK 2.5.0; gli stati di superamento e di variante non memorizzata nella cache sono costruiti. |

I percorsi negli inventari sono segnaposto, non file presenti in questo repository.
Le date nei record reali sono state lette il 2026-12-11 e diventeranno obsolete: aggiornale
dalle fonti prima di basarci una nuova decisione.

## Cosa non è stato verificato

- La verifica dal vivo di Foundry Local non è stata eseguita con un SDK reale. I test
  la esercitano solo tramite un SDK fittizio (`tests/_fake_sdk.py`).
- Non è stato verificato se inizializzare l'SDK o elencarne il catalogo generi
  richieste di rete. Considera `--live` come potenzialmente dipendente dalla rete.
- Non è stata verificata la corrispondenza tra il catalogo dell'SDK e la `Public` fonte. In un'esecuzione
  registrata, l'SDK ha elencato 52 alias, mentre la CLI ne ha elencati 53, senza
  `deepseek-r1-1.5b`. Un catalogo dal vivo riporta quell'alias come `alias_missing` e un'esportazione della
  CLI come `no_cpu_variant`. Entrambi rifiutano.
- I formati di output di `az cognitiveservices model list` e di un comando che
  elenca le distribuzioni non sono verificati.
- Gli errori registrati usano l'SDK 2.5.0, non la versione 2.4.1 fissata. La
  `lookup_course_topic` verifica non è stata eseguita sulla versione 2.4.1.
- Si presume una variante CPU per alias: la prima nell'elenco.
- Una data e un'ora senza fuso orario sono interpretate come UTC.
- I test di protezione sono campanelli d'allarme, non prove. Esaminano importazioni e nomi e
  non possono dimostrare che nessun percorso del codice raggiunga la rete.
- I test sono stati eseguiti solo su Windows, con Python dalla versione 3.10 alla 3.15.2. Il caso di Python 3.15
  della verifica preliminare di Foundry Local è controllato con un ambiente descritto,
  non con un SDK su un interprete reale di Python 3.15, perché l'SDK fissato non
  supporta Python 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->