# Connessioni ai modelli: distribuzione nativa o connessione a un altro modello?

> **Convalidato in tempo reale con un progetto Foundry dotato di una distribuzione GlobalStandard gpt-5.4-mini, 11/12/2026**, solo per la Parte B: lo script di elencazione è stato eseguito una volta per davvero. **Non convalidato in tempo reale:** Parte A (la guida per l'istruttore e i passaggi nel portale), una connessione reale al progetto e Foundry User come unico ruolo. Vedi [README.md](README.md) per l'intero approfondimento e la fine di questa guida per sapere cosa resta non verificato.

Benvenuti! Ogni laboratorio in questa cartella invia testo a un **modello** eseguito nel cloud. Il tuo codice non dice mai «usa questo file del modello». Indica qualcosa che esiste nel tuo progetto Foundry, e il progetto si occupa del resto. Questa guida spiega i due tipi di nomi che puoi usare e ti aiuta a decidere quale sia sicuro per una classe.

È divisa in due parti:

* **Parte A** è per l' *istruttore*: la persona che prepara il progetto Foundry e decide quali modelli può usare la classe.
* **Parte B** è per il *discente*: breve esercizio **in sola lettura** Elenca ciò che contiene il tuo progetto, così puoi distinguere i due tipi di nomi. Non modifica nulla.

Puoi leggere la Parte B senza svolgere la Parte A e non devi eseguire alcuno script per imparare da questa pagina.

## Due modi in cui un modello arriva al tuo codice

Ecco alcuni termini usati in questa guida:

| Termine | Significato in questa guida |
|---|---|
| **distribuzione** | una copia denominata e pronta all'uso di un modello nella risorsa Foundry del tuo progetto. Il tuo codice usa il *nome*, della distribuzione, scelto da qualcuno, non il nome del modello stesso |
| **connessione** | un collegamento salvato nel tuo progetto a qualcosa che si trova all'esterno, per esempio un modello già distribuito in un'altra risorsa Foundry, in una risorsa Azure OpenAI o dietro un gateway. Il progetto conserva l'indirizzo e i dati di accesso, così il tuo codice non |
| **ambito** | chi può usare una connessione: un solo progetto (*ambito del progetto*)oppure tutti i progetti nella stessa risorsa (*ambito della risorsa*) |
| **backend** | il servizio che esegue effettivamente il modello dietro un nome |
| **gateway** | un servizio posto davanti a uno o più backend che fornisce loro un unico indirizzo. Azure API Management è un esempio |
| **alias** | un nome assegnato da un gateway a un modello verso cui instrada le richieste. Dietro un alias, il gateway decide quale backend risponde |
| **identità gestita** | un'identità fornita da Azure al tuo progetto, che gli consente di chiamare altri servizi Azure senza password o chiave |
| **sola lettura** | legge le informazioni e non modifica nulla |

Questo approfondimento illustra due percorsi, affiancati:

| | Distribuzione nativa | Connessione al progetto |
|---|---|---|
| Che cos'è | un modello distribuito nella risorsa Foundry del tuo progetto | un collegamento a un modello già distribuito altrove |
| Cosa imposti in `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Per un gateway, `<model-name>` è l'alias selezionato per la connessione |
| `01_first_response.py` | cerca la distribuzione (in sola lettura), ne stampa il modello, la versione e il tipo di distribuzione, poi pone una domanda | stampa una nota, salta la ricerca e pone comunque la domanda. Se il servizio la rifiuta, lo script si arresta con quella risposta |
| `03_prompt_agent.py` e `04_agent_framework.py` | memorizza il nome nell'agente e lo rilegge: «usa la distribuzione del modello '...'» | memorizza il riferimento e lo rilegge: «usa la connessione al progetto '...'» (modello '...')" |
| Chi gestisce l'intero ciclo di vita del modello | il proprietario della tua risorsa Foundry | il proprietario della destinazione, che può essere un'altra persona o un altro team |
| Cosa può cambiare senza che tu faccia nulla | la quota e la data di ritiro del modello | queste due cose, oltre a una chiave ruotata, un'autorizzazione revocata, una distribuzione eliminata o un alias che ora punta a un altro modello |

Learn chiama il secondo percorso *modello connesso* (in precedenza lo chiamava *modello connesso dall'amministratore*). Esistono altri tipi di connessioni, per esempio quelle a un servizio di ricerca, ma non riguardano questa guida.

## Parte A: guida per l'istruttore

Leggi questa parte prima di chiedere a una classe di usare una connessione. Se ti interessa solo il percorso nativo, passa alla Parte B.

### A1. Inizia con la distribuzione nativa

Usa una distribuzione nativa, salvo che tu abbia un motivo per non farlo. Una connessione vale il lavoro aggiuntivo quando il modello che ti serve è *già* distribuito altrove, per esempio in una risorsa Azure OpenAI già gestita dalla tua organizzazione o dietro un gateway controllato dalla tua organizzazione. Una distribuzione nativa è più semplice e puoi gestirne l'intero ciclo di vita.

### A2. Crea la connessione (Solo per gli istruttori)

**Lo script di un discente non deve mai creare o modificare una connessione**, e un notebook usato in classe non deve mai configurare un'infrastruttura condivisa. Le connessioni spettano alle persone che gestiscono il progetto e la destinazione. Creane una nel portale Foundry (i nomi dei menu cambiano: se sono diversi, segui la pagina Learn nelle Riferimenti):

1. Accedi a <https://ai.azure.com> e assicurati che l'interruttore **New Foundry** sia attivato.
2. Apri il progetto e scegli **Connessioni**. (**Modelli > Connessioni** mostra le connessioni ai modelli.)
3. Scegli **Aggiungi connessione**, poi **Modello**.
4. Scegli l'origine. Per una classe, **Microsoft Foundry**, **Azure OpenAI** e **AI Gateway** sono le origini trattate in questa guida. L'origine **OpenAI** — un indirizzo compatibile con OpenAI più una chiave — (e l'origine) Serverless Model **in anteprima (non sono selezioni predefinite in questa guida.)** Scegli l'
5. ambito minimo **Usa l'**. ambito del progetto *così che solo il progetto della classe possa usare la connessione. Una connessione con*, ambito della risorsa *è disponibile a tutti i progetti in quella risorsa, che potrebbero includere altre classi.* Seleziona
6. solo i modelli o gli alias necessari alla classe **Learn richiede «almeno un modello o un alias che supporti il protocollo e gli strumenti dell'agente». Per questo approfondimento, ciò significa il protocollo Responses e le chiamate.** di funzioni (come strumenti.) Concedi all'identità gestita del progetto l'accesso alla destinazione. Chiedi al proprietario della destinazione il
7. ruolo con privilegi minimi che consenta solo di chiamare il modello **mai Owner o Contributor. La pagina Learn non specifica un ruolo per questo passaggio, quindi nemmeno questa guida lo fa.**, Se puoi scegliere, preferisci Microsoft Entra ID

l'identità gestita del progetto (a una chiave. Una chiave aggira i controlli dei ruoli ed è un altro segreto da proteggere. Se la connessione contiene una chiave, lasciala lì: non copiarla in uno script, in un notebook, in un) file o in questo repository. `.env` A3. Decidi se accettarla

### Verifica ogni riga. Se anche una sola verifica non va a buon fine,

rifiuta la connessione **Verifica**.

| Rifiutala quando | Come verificarlo | Ambito |
|---|---|---|
| è più ampio di quello della classe | una connessione con ambito della risorsa, utilizzabile da altri progetti nella risorsa (oppure si trova in un progetto diverso da quello dei discenti)il portale mostra l'ambito. Apri la connessione dal progetto dei discenti | Destinazione |
| il progetto non può raggiungere la destinazione oppure il proprietario della destinazione non ha concesso l'accesso all'identità gestita | il prompt di test in A4 non riesce e restituisce un messaggio di accesso, autorizzazione o risorsa non trovata. Non «risolvere» il problema con una chiave che non ti è stata fornita | Protocollo |
| il modello o l'alias selezionato non supporta il protocollo | Responses **usato dai laboratori o non supporta le chiamate agli strumenti** La verifica di Learn: invia un prompt di base, poi prova le chiamate agli strumenti | A4 (. Per un gateway, l'URL di base termina con), senza il nome della distribuzione nel percorso e senza `/openai/v1`Backend `api-version` |
| non riesci a identificare il modello, la versione e l'area geografica effettivi che si trovano dietro, oppure il proprietario non si impegna a mantenerlo disponibile per almeno sei mesi dopo la lezione | chiedilo per iscritto al proprietario della destinazione. Un alias o una chiave ruotata possono cambiare il modello che risponde senza alcuna modifica al tuo progetto | Instradamento |
| il gateway sceglie il backend al posto tuo | instradamento opaco (oppure passa a un altro modello quando uno non funziona) chiedi le regole di instradamento. Se non puoi escludere uno dei backend possibili, rifiuta la connessione | Valutatore |
| un | valutatore basato su un modello **modello che assegna un punteggio alle risposte di un altro modello** (che aggiungi all'esercizio di valutazione viene raggiunto tramite una connessione che non supera queste verifiche) il punteggio di questo approfondimento è calcolato con semplice Python | corrispondenza esatta (e non richiede alcun valutatore. Se ne aggiungi uno, deve restare disponibile per gli stessi sei mesi del modello che valuta) Funzionalità |
| un passaggio del laboratorio richiede memoria dell'agente, guardrail, Foundry IQ, ottimizzazione degli agenti, generazione di dati sintetici, audio in tempo reale o un modello di visione per le decisioni | Learn indica che queste funzionalità non sono supportate con i modelli connessi. Non includerle nella lezione | Una connessione riuscita, da sola, non equivale all'approvazione del modello |

> **Una connessione dimostra che il progetto può raggiungere qualcosa. Non indica quale modello risponde, se esisterà ancora tra sei mesi, chi lo paga o quale quota si applica. Questa guida non ha verificato come viene addebitato l'uso di un modello connesso, quindi chiedilo al proprietario della destinazione..** A4. Prova separatamente un prompt e poi lo strumento

### Imposta le due variabili di ambiente come descritto in

README.md [, al passaggio 3, ma usa il riferimento alla connessione come modello:](README.md)Esamina l'output in due parti separate:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Un prompt

1. **La riga.** indica che l'agente ha memorizzato il tuo riferimento e che il progetto glielo ha restituito. Le righe successive mostrano la domanda con etichetta, per esempio `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` . Questa è una domanda a cui ha risposto un modello tramite la connessione. `The agent answered 'setup', which counts as: setup`Il contratto dello strumento
2. **Le righe.** e `Tool call: lookup_lesson(...)` mostrano che il modello ha richiesto la funzione, il tuo codice ha controllato gli argomenti e l'ha eseguita, e il modello ha usato il risultato. Un modello può rispondere a un prompt semplice ma non riuscire a usare gli strumenti, quindi si tratta di una verifica separata. `The answer contains the lesson path the tool returned: yes` Se una delle due parti non riesce, la connessione non è pronta per la classe. Lo script invia circa tre richieste al modello. Per le stesse due verifiche, Learn suggerisce anche Agent Playground nel portale.

A5. Se qualcosa non funziona, fermati

### Gli script stampano un breve messaggio e si arrestano. Il messaggio termina con «Non è stato provato nessun altro modello, connessione o endpoint». Fai lo stesso: correggi la connessione oppure scegli un altro percorso approvato e informa i discenti. Non:

indirizzare uno script all'indirizzo del backend, perché così si aggirano il gateway e tutti i controlli che applica;

* copiare una chiave dalla destinazione in uno script, un notebook o una variabile di ambiente;
* inoltrare il token di accesso personale di un discente a un modello connesso o a un gateway
* Learn lo sconsiglia per gli strumenti che agiscono per conto di un utente, e nessuno degli script qui presenti lo fa (lasciare che il codice provi di nascosto un modello diverso quando uno non funziona.);
* Non è stato verificato cosa restituisca il servizio reale per una connessione eliminata o non raggiungibile. Gli script rispondono ai codici 400, 401, 403, 404 e 429 con un suggerimento specifico; per qualsiasi altro stato HTTP, mostrano «Il servizio ha risposto con HTTP ...» seguito dalla stessa frase conclusiva.

A6. Gateway e modelli forniti dall'utente: solo estensioni per gli istruttori

### Un gateway o

l'uso di un modello fornito dall'utente **che usa un modello ospitato da qualcun altro** (, non fanno parte del percorso dei discenti. Se ne aggiungi uno:)Verifica ogni backend

* **che il gateway potrebbe usare: il modello, la versione e l'area geografica, se supporta il protocollo Responses e le chiamate agli strumenti. Rifiuta l'instradamento opaco, il failover automatico e qualsiasi alias che non puoi associare a un backend identificato.** Invia l'indirizzo runtime completo del gateway, mai quello del backend. Per Responses, Learn dice di usare un URL di base che termina con
* , senza il nome della distribuzione nel percorso e senza `/openai/v1`Tieni fuori dalla classe le connessioni `api-version`.
* Serverless Model **, che sono in anteprima, a meno che il tuo team non abbia accettato questo rischio.** Non basare le attività del laboratorio su funzionalità non supportate dai modelli connessi
* vedi l'ultima riga della sezione A3 (A7. Cosa annotare).

### Conserva una breve registrazione

al di fuori del repository **della data, del nome del progetto**: non del suo endpoint (, del nome, dell'origine e dell'ambito della connessione, del proprietario della destinazione, del modello backend, della versione e dell'area geografica)come dichiarati dal proprietario *della data di ritiro, del protocollo verificato, dell'output di*, e di ciò che non hai verificato. Non annotare mai chiavi, token, endpoint, ID tenant o ID sottoscrizione, né messaggi reali dei discenti. `03_prompt_agent.py`Parte B: esercitazione per i discenti

## Sola lettura (In questa esercitazione elenchi ciò che contiene il tuo progetto e individui quali modelli sono)

nativi *e quali sono raggiunti tramite una* connessione *Ti serve la configurazione descritta in*. README.md [, ai passaggi da 1 a 3](README.md)i pacchetti, l'accesso e le variabili di ambiente (. Questo script legge soltanto), quindi funziona anche prima che tu abbia scelto una distribuzione. `FOUNDRY_PROJECT_ENDPOINT`B1. Salva lo script

### B1. Salva lo script

Salvalo come `list_models.py` in questa cartella, accanto a `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

In parole semplici, lo script accede con `DefaultAzureCredential` (la tua `az login` sessione), apre il tuo progetto ed effettua due **di lettura** richieste, una per i deployment e una per le connessioni. Ogni elenco si trova nel proprio `try`, quindi, se non hai l’autorizzazione per uno degli elenchi, puoi comunque vedere l’altro. Stampa i nomi e i tipi delle connessioni e *nient’altro su di esse*: l’indirizzo, le credenziali e i metadati di una connessione possono contenere segreti, e lo script non chiede mai al servizio le credenziali.

Abbiamo eseguito questo script una volta su un progetto reale. Ha inviato due `GET` richieste `GET` e ha stampato entrambi gli elenchi. Anche i test offline lo eseguono su un servizio simulato e verificano che invii solo

### B2. Eseguilo

```powershell
python list_models.py
```

L’output qui sotto proviene dal servizio simulato offline in `tests/`. I nomi sono inventati per il test e non provengono da un progetto reale. Nella nostra esecuzione dal vivo, l’elenco reale aveva le stesse colonne: un deployment nativo con il relativo modello, la versione e il `GlobalStandard` tipo, e un elenco di connessioni vuoto.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Leggi l’output

* **nome** è ciò che il tuo codice inserisce in `FOUNDRY_MODEL_DEPLOYMENT` per un deployment nativo.
* **modello** e **versione** indicano ciò che il tuo progetto dichiara essere associato a quel nome. `not reported` significa che il progetto non ha fornito questa informazione, il che non equivale a «niente».
* **tipo di deployment** indica come viene ospitato e fatturato il deployment. `Standard` e `GlobalStandard` sono esempi.
* **connessione** è `none (native)` per un deployment nativo. Un nome indica che il deployment passa attraverso quella connessione.
* **Le connessioni** mostrano solo un nome e un tipo. L’elenco non mostra quali modelli espone una connessione. Chiedi al tuo istruttore oppure apri **Modelli > Connessioni** nel portale.

Due risultati sono validi e non sono errori:

* `could not list: Sign-in or permission problem ...` significa che il tuo ruolo potrebbe non consentirti di leggere quell’elenco. Scrivi «non autorizzato» nella tabella qui sotto e prosegui. (Nella nostra esecuzione dal vivo entrambi gli elenchi erano accessibili, ma l’account aveva ruoli più ampi di Foundry User, quindi NON È VERIFICATO quali ruoli possano elencare i deployment o le connessioni.)
* Un elenco di connessioni vuoto significa che il tuo progetto non ha connessioni.

Ogni errore del servizio spiegato da questi script termina con la frase `No other model, connection or endpoint was tried.` Alcuni di quei messaggi menzionano `FOUNDRY_MODEL_DEPLOYMENT`, elemento che questo script non usa. Ignora quella parte in questo caso.

### B4. Compila la tabella e rispondi

Copia questa tabella e compila una riga per ogni deployment che hai visto:

| Nome | Nativo o connesso? | Cosa inserirei in `FOUNDRY_MODEL_DEPLOYMENT` | Chi è il proprietario del modello? |
|---|---|---|---|
| | | | |

Poi rispondi con parole tue:

1. Quali deployment sono nativi e come fai a capirlo?
2. Qualche deployment indica una connessione? Cosa ti dice questo su dove viene eseguito il suo modello?
3. Per ciascuno dei due percorsi, quale stringa esatta imposteresti in `FOUNDRY_MODEL_DEPLOYMENT`, e dove troveresti ciascuna parte?
4. Chi è il proprietario del modello dietro una connessione? Indica due cose che potrebbe fare senza che tu te ne accorga.

### B5. Fai una previsione, non eseguire

Imposti `FOUNDRY_MODEL_DEPLOYMENT` su un riferimento a una connessione e poi esegui `01_first_response.py`. Cosa stampa lo script *prima* di inviare il prompt? Quale richiesta **non** invia? Cosa succede se il servizio rifiuta il riferimento? Scrivi la tua previsione, poi confrontala con le risposte.

### Soluzioni per gli istruttori

| Domanda | Risposta |
|---|---|
| B4.1 | Le righe in cui la colonna della connessione riporta `none (native)` |
| B4.2 | Un nome di connessione indica che il deployment passa attraverso quella connessione, quindi il modello viene eseguito nella destinazione, non nella tua risorsa. Un risultato vuoto non dimostra nulla: non abbiamo verificato che il servizio elenchi in questo modo i modelli connessi |
| B4.3 | Nativo: `<your-deployment-name>`. Connessione: `<connection-name>/<model-name>`. Il nome del modello, o l’alias del gateway, si ottiene dall’istruttore oppure da **Modelli > Connessioni** nel portale, perché l’elenco non lo mostra |
| B4.4 | Il proprietario della destinazione. Potrebbe eliminare il deployment, ruotare una chiave, revocare l’accesso del progetto, spostare un alias su un altro modello o ritirare il modello. Una richiesta rifiutata viene segnalata come errore, ma non lo è un alias che punta silenziosamente a un altro modello: ecco perché A3 richiede di ottenere per iscritto informazioni sul backend |
| B5 | Stampa la nota «`FOUNDRY_MODEL_DEPLOYMENT` looks like a project connection ('<connection-name>/<model-name>'), non un nome di deployment, quindi questo script non lo cerca ...». Invia **nessuna** ricerca di deployment. Poi invia il prompt usando il riferimento come modello. Se il servizio lo rifiuta, lo script stampa l’errore spiegato, si interrompe e indica che non è stato provato nessun altro modello, connessione o endpoint. Nella nostra esecuzione dal vivo, un riferimento inventato è stato rifiutato con HTTP 400 (connection not found), il che mostra che il servizio interpreta la parte prima della barra come nome di una connessione. Una connessione reale non è stata testata |

## Cosa non è stato verificato in questa guida

| Non verificato | Perché è importante |
|---|---|
| Che la route Responses sull’endpoint del progetto accetti un riferimento `<connection-name>/<model-name>` quando la si chiama direttamente (`01_first_response.py`) | il nostro progetto non aveva connessioni. Un riferimento inventato è stato interpretato come nome di una connessione e rifiutato (HTTP 400), sia tramite questa route diretta, sia quando è stato invocato un agente (`03_prompt_agent.py`). `03_prompt_agent.py` e `04_agent_framework.py` memorizzare il riferimento in un agente, che è l’uso documentato |
| Che un deployment che passa attraverso una connessione riporti il nome della connessione nell’elenco | l’SDK ha un campo `connection_name` , ma l’elenco reale che abbiamo visto non conteneva deployment connessi |
| Il codice di stato effettivo per una connessione eliminata o irraggiungibile | una connessione inventata ha restituito HTTP 400. Per una connessione reale eliminata o non raggiungibile, gli script la gestiscono in modo sicuro, ma il messaggio preciso potrebbe essere diverso |
| Quali ruoli possono elencare deployment e connessioni | La parte B potrebbe mostrare `could not list` |
| Come viene fatturato l’utilizzo di un modello connesso e quale quota si applica | chiedilo al proprietario della destinazione |
| Quale ruolo la destinazione deve concedere all’identità gestita del progetto | la pagina Learn non ne indica uno |

## Riferimenti

* [Modelli connessi per gli agenti (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Controllo degli accessi in base al ruolo per Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Pianificazione del ritiro dei modelli (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Quale SDK ed endpoint usare (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Torna al README del materiale extra](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->