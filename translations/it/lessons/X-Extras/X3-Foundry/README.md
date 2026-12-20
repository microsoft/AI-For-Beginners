# Usare Microsoft Foundry nel cloud (Extra facoltativo)

> **Convalidato dal vivo con un progetto Foundry e una distribuzione GlobalStandard gpt-5.4-mini, 11/12/2026**, solo con una distribuzione nativa. **Non convalidato dal vivo:** connessioni al progetto, altri modelli, Foundry User come unico ruolo, limiti HTTP 429, argomenti degli strumenti non validi e qualsiasi sistema diverso da Windows con Python 3.13 (vedi [Cosa abbiamo testato e cosa no](#what-we-tested-and-what-we-did-not)).
>
> **Questo extra richiede una sottoscrizione Azure e può comportare dei costi** (vedi [Costi](#cost)). Se non hai una sottoscrizione, inizia da [Foundry Local](../X2-FoundryLocal/README.md), che esegue un modello sul tuo computer senza bisogno di un account.

Benvenuto! Nella maggior parte del corso, il codice viene eseguito sul tuo computer. Questo extra facoltativo mostra cosa cambia quando il modello viene eseguito nel **cloud**, all'interno di un **progetto Microsoft Foundry** di cui sei proprietario tu o il tuo insegnante. Invierai una prima richiesta, scoprirai come i modelli raggiungono un progetto, creerai e chiamerai un piccolo **agente basato su prompt**, e poi eseguirai le stesse 20 domande di etichettatura attraverso due percorsi di **Microsoft Agent Framework**, per confrontarli usando una rubrica di valutazione fissa.

Nessuna delle altre lezioni dipende da questa, quindi puoi saltarla ora e tornare quando vuoi.

| Parte | File | Cosa farai |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Scoprire quale modello si cela dietro il nome della tua distribuzione, quindi inviare un breve prompt inventato |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Scoprire i due modi in cui un modello raggiunge un progetto ed elencare ciò che il progetto possiede (di sola lettura) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Creare un agente basato su prompt con versione e nome temporaneo, chiamarlo ed eliminarlo |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Eseguire le stesse domande e usare la stessa rubrica di valutazione attraverso due percorsi di Agent Framework, quindi confrontarli |
| 5 (facoltativa) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Eseguire le stesse domande con e senza una piccola **competenza dell'agente**, basata solo su testo e osservare quando il modello la carica |

## Cosa imparerai

* Che cosa sono un progetto Foundry, un endpoint di progetto e una distribuzione di modelli
* Come accedere con Microsoft Entra ID invece che con una chiave API e quale ruolo serve
* Come inviare una richiesta alla Responses API con Azure AI Projects SDK e verificare quale modello si cela davvero dietro il nome di una distribuzione
* La differenza tra una distribuzione nativa e una connessione di progetto a un modello in un'altra risorsa
* Come creare, chiamare ed eliminare un agente basato su prompt con versione
* In che modo un agente gestito dall'applicazione differisce da uno gestito dal servizio, usando lo stesso compito e la stessa rubrica di valutazione
* Come valutare le risposte con una rubrica fissa, indicare il denominatore e controllare manualmente un errore
* Che cos'è una competenza dell'agente, come raggiunge un modello passo dopo passo e come esaminarla prima di fidarsene (parte facoltativa 5)
* Quanto possono costare una prima richiesta, un'esecuzione di un agente e un'intera lezione, prima di eseguirli

## Che cos'è Microsoft Foundry?

**Microsoft Foundry** è la piattaforma cloud di Microsoft per creare app e agenti di IA. Organizza il lavoro in un **progetto**. Un progetto contiene le tue **distribuzioni di modelli**, i tuoi agenti e le connessioni ad altre risorse e ha un unico indirizzo web, l' **endpoint del progetto**. Il tuo codice accede con **Microsoft Entra ID**, il servizio di accesso che protegge il tuo account Azure; il servizio determina cosa può fare il tuo account tramite un **ruolo**.

Alcuni termini usati in questo extra:

| Termine | Significato in questo contesto |
|---|---|
| Progetto Foundry | un'area di lavoro nella tua sottoscrizione Azure che contiene distribuzioni, agenti e connessioni |
| endpoint del progetto | l'indirizzo web del progetto, nel formato `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Non è un segreto, ma non pubblicarlo |
| distribuzione di modelli | una copia con nome di un modello che il progetto può chiamare. Chi la crea sceglie il nome, quindi il nome della distribuzione è un soprannome, non la prova di quale sia il modello |
| Responses API | il formato di richiesta che gli script usano per inviare un prompt e ricevere una risposta. Su un endpoint di progetto è compatibile con la OpenAI Responses API |
| Microsoft Entra ID | il servizio di accesso di Microsoft. Accedi una volta con `az login`, e gli script riutilizzano quell'accesso. Non si usa alcuna chiave API |
| ruolo | un insieme di autorizzazioni in Azure. Il ruolo con privilegi minimi per questo extra è **Foundry User** (vedi [Il ruolo necessario](#the-role-you-need-foundry-user)) |
| token | una piccola porzione di testo, più o meno una parola breve o una parte di parola. I modelli leggono e scrivono token e il servizio di solito addebita i costi in base ai token |
| agente basato su prompt | un modello, istruzioni e strumenti facoltativi salvati nel progetto con un nome e un numero di versione |
| strumento | una normale funzione che il modello può *chiedere* al tuo codice di eseguire. In questo caso è una ricerca di sola lettura in una lezione del corso |
| Microsoft Agent Framework | la libreria open source di Microsoft per creare agenti in Python e .NET. Questo extra usa il suo pacchetto Python |

Nel tempo il nome Foundry è cambiato. Nelle pagine e negli screenshot meno recenti potresti trovare *Azure AI Foundry* o *Azure AI Studio*, e anche i ruoli sono stati rinominati. Nel portale Foundry è disponibile l'interruttore **New Foundry** . Assicurati che sia attivato, perché i passaggi seguenti fanno riferimento al nuovo portale.

## Foundry Local o un progetto Foundry ospitato?

Entrambi i percorsi usano la parola *Foundry*, ma indicano cose diverse. Foundry Local esegue un modello sul tuo computer. Un progetto Foundry ospitato lo esegue nel cloud.

| | Foundry Local ([l'altro extra](../X2-FoundryLocal/README.md)) | Progetto Foundry ospitato (questo extra) |
|---|---|---|
| Dove viene eseguito il modello | sul tuo computer | nel cloud, nell'area di Azure della tua distribuzione |
| Cosa serve | nessun account, chiave o pagamento | una sottoscrizione Azure, un progetto Foundry, una distribuzione di modelli e un ruolo |
| Costo | nessun costo per il servizio. Usa il processore e il disco del tuo computer | di solito si paga in base ai token, quindi ogni esecuzione ha un costo |
| Accesso | nessuno | Microsoft Entra ID (`az login`) |
| Quale modello | quello che scegli e scarichi | quello che si cela dietro il nome della tua distribuzione. Il nome non ne identifica il modello, quindi lo script 01 lo recupera per verificarlo |
| Dove finiscono i tuoi testi | i prompt e le risposte vengono elaborati sul tuo computer | i prompt vengono inviati al servizio. Usa solo dati inventati o per cui hai ottenuto il consenso |
| Chi mantiene disponibile il modello | tu, come file sul tuo disco | il servizio e il proprietario della distribuzione. I modelli vengono ritirati secondo un calendario pubblicato |
| Cosa può andare storto | un download di grandi dimensioni, un computer lento | problemi di accesso o di ruolo, limiti di quota (HTTP 429), una distribuzione mancante o ritirata, una fattura inaspettata |
| Ideale per | imparare senza un account | un progetto condiviso in classe, agenti archiviati dal servizio per te e fare pratica con le abitudini necessarie nei progetti reali |

Se è tutto nuovo per te, segui prima l' [extra Foundry Local](../X2-FoundryLocal/README.md) . È il primo passo: non richiede una sottoscrizione e insegna i concetti di valutazione riutilizzati in questo extra.

È anche possibile chiamare direttamente un modello ospitato tramite l'indirizzo della risorsa Azure che lo contiene, senza un progetto. Questo percorso non offre agenti, valutazioni o strumenti della piattaforma Foundry, quindi questo extra non lo usa e non lo abbiamo testato.

## Chi è responsabile di cosa?

Lo script 01 è il caso più semplice: il codice invia un prompt direttamente a una distribuzione nel tuo progetto e non viene salvato nulla, a parte la risposta (vedi [Costi](#cost)). Gli script 03 e 04 aggiungono gli *agenti*, e il termine *agente* può avere due significati diversi. Leggi questa tabella prima di eseguire lo script 04:

| | Percorso 1: gestito dall'applicazione (`Agent` + `FoundryChatClient`) | Percorso 2: gestito dal servizio (`FoundryAgent`) |
|---|---|---|
| Di cosa si tratta | un `Agent` oggetto che risiede nel processo Python e chiama la tua distribuzione | un client per un agente salvato nel progetto e associato a un nome e a un numero di versione |
| Chi possiede le istruzioni e la rubrica di valutazione | il tuo script | la versione dell'agente salvata (lo script 04 ne crea uno temporaneo usando lo stesso testo) |
| Chi dichiara lo strumento | il tuo script | la versione dell'agente salvata |
| Chi esegue la funzione | il tuo script | il tuo script. Il servizio non esegue mai `lookup_lesson`; chiede al tuo codice di eseguirla |
| Quale modello | la distribuzione indicata in `FOUNDRY_MODEL_DEPLOYMENT` | model (o la connessione) salvata nella versione dell'agente. Agent Framework non riceve impostazioni del modello per questo percorso |
| Cosa viene salvato nel progetto | le risposte, conservate per impostazione predefinita per 30 giorni | l'agente e le sue versioni, oltre alle risposte |
| Cosa devi ripulire | nulla di ciò che hai creato manualmente | l'agente temporaneo. Gli script lo eliminano in un blocco `finally` finally |
| Per cosa paghi | i token del modello | i token del modello (un'esecuzione dell'agente viene addebitata in base alle chiamate al modello più gli eventuali strumenti; questo extra non usa strumenti lato servizio) |

* **Ogni domanda inizia da zero** in entrambi i percorsi. All'interno di una domanda, la richiesta successiva a una chiamata dello strumento fa riferimento alla risposta precedente tramite il suo ID: entrambi i percorsi inviano `previous_response_id` per quella richiesta successiva. La nostra esecuzione dal vivo ha confermato che un servizio reale accetta questa richiesta successiva nello script 03 e in entrambi i percorsi dello script 04.
* Un agente `Agent` nel tuo processo Python **non è** un agente ospitato in Foundry. La distribuzione di un agente ospitato e la creazione di sistemi composti da più agenti esulano dall'ambito di questo extra.
* Gli script non usano la vecchia API Assistants (threads and runs) né funzionalità disponibili solo in anteprima.

## Prima di iniziare

In un corso, di solito è l'insegnante a preparare il progetto, la distribuzione e il ruolo. Se lavori da solo, la [guida rapida di Microsoft per configurare le risorse Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) spiega come fare.

| Cosa serve | Dettagli |
|---|---|
| Una sottoscrizione Azure | la tua, quella della scuola o quella dell'insegnante. Questo extra può comportare dei costi, quindi leggi prima la sezione [Costi](#cost) prima |
| Un progetto Foundry | creato nel portale Foundry su [ai.azure.com](https://ai.azure.com) con l'interruttore **New Foundry** attivato. Ti serve l'endpoint del progetto |
| Una distribuzione di modelli in quel progetto | una distribuzione con un modello che supporta la Responses API e le chiamate agli strumenti, in un'area in cui hai quota disponibile. Questo extra non consiglia un modello: chiedi all'insegnante quale distribuzione usare. Dovrebbe rimanere disponibile per almeno sei mesi dopo il corso, quindi controlla la data di ritiro |
| Accesso con Microsoft Entra | Azure CLI, dopo aver effettuato l'accesso con `az login` ([installala](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Un ruolo | **Foundry User** nel progetto o nella risorsa Foundry (vedi sotto) |
| Python | dalla versione 3.11 alla 3.14. Gli script si interrompono con un messaggio se la versione non rientra in questo intervallo. Per la nostra esecuzione dal vivo abbiamo usato Python 3.13.14 su Windows. I nostri test offline sono stati superati su Windows con Python 3.11, 3.12, 3.13 e 3.14 |
| Spazio su disco | circa 110 MB per i pacchetti Python |
| Durata | misurata una volta su Windows, quindi non garantita: lo script 01 ha impiegato circa 10 secondi, lo script 03 circa 24 (la creazione dell'agente ne ha richiesti circa 11), lo script 04 circa 36 `--limit 5` e lo script 04 completo circa 78. L'accesso può aggiungere circa un secondo mentre la libreria di accesso prova altre fonti di credenziali prima di usare la tua `az login` sessione. Il primo avvio di ogni script può richiedere più tempo perché Python carica pacchetti di grandi dimensioni (da 30 a 60 secondi in alcune delle nostre esecuzioni offline su un computer Windows impegnato) |

Se non hai ancora configurato Python per il corso, inizia da [Come eseguire il codice](../../0-course-setup/how-to-run.md).

### Il ruolo necessario: Foundry User

**Foundry User** è il ruolo con privilegi minimi consigliato da Microsoft Learn per chi crea e testa agenti e usa modelli distribuiti. Chiedi questo ruolo, non Owner o Contributor. **Non abbiamo verificato che Foundry User sia sufficiente (NON VERIFICATO):** l'account usato per la nostra esecuzione dal vivo aveva anche ruoli più ampi, quindi l'esecuzione non dimostra cosa si possa fare con il solo ruolo Foundry User.

* **Nome:** Foundry User si chiamava **Azure AI User** prima che Microsoft rinominasse i ruoli Foundry. Le autorizzazioni non sono cambiate. Durante la transizione, nelle pagine meno recenti e in alcuni punti del portale potrebbe ancora apparire il vecchio nome.
* **Ambito:** la pagina dei ruoli Microsoft dice di assegnarlo alla **risorsa Foundry**, e la panoramica dell'SDK dice di assegnarlo al **progetto Foundry**. Richiedilo per il progetto e, se l'accesso o le chiamate continuano a non funzionare, richiedilo per la risorsa. Non abbiamo verificato quale ambito sia sufficiente per ogni chiamata in questa esercitazione.
* **Cosa non può fare:** creare progetti o account, gestire le distribuzioni dei modelli o pubblicare agenti. Questa esercitazione non richiede nulla di tutto ciò.
* **Le ricerche in sola lettura:** gli script 01 e 04 leggono i dettagli della tua distribuzione e la parte 2 elenca le distribuzioni e le connessioni. Queste ricerche hanno funzionato nella nostra esecuzione dal vivo, ma l'account disponeva di ruoli più ampi, quindi non abbiamo verificato che Foundry User da solo consenta di leggerle. Se una ricerca viene rifiutata, lo script indica che l'identità del modello è `UNVERIFIED` e prosegue con la distribuzione che hai indicato. Non passa mai a un'altra.
* **Chi lo assegna:** il proprietario del progetto o della risorsa. Nel portale Foundry, un proprietario apre **Gestisci**, poi **Dettagli del progetto**, poi **Utenti**, poi **Aggiungi utente**.
* **Negli script:** Microsoft Learn consiglia di usare l'ID della definizione del ruolo invece del nome, durante la distribuzione della ridenominazione. Questa esercitazione non assegna ruoli nel codice, quindi non ha bisogno né dell'uno né dell'altro.

Gli script non usano mai una chiave API. Le chiavi saltano i controlli dei ruoli, quindi usiamo solo Microsoft Entra ID. La [pagina dei ruoli](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) contiene i dettagli.

### Area e quota

Una distribuzione si trova in un'unica area di Azure e non tutti i modelli sono disponibili in ogni area. Ogni distribuzione utilizza una **quota**: un limite impostato per sottoscrizione, area e modello, misurato in token al minuto. Se molti studenti condividono una distribuzione o esegui lo script 04 più volte di seguito, il servizio potrebbe rispondere con **HTTP 429** (troppe richieste). Lo script indica quindi "Limite di frequenza o di quota (HTTP 429)". Attendi un minuto e riprova, oppure chiedi al docente di aumentare la quota. Per un'esecuzione più contenuta, usa `python 04_agent_framework.py --limit 5`. Per visualizzare la quota potrebbe essere necessario un altro ruolo: chiedi al docente.

Leggi ulteriori informazioni nelle pagine Microsoft su [quote](https://learn.microsoft.com/azure/foundry/how-to/quota) e [disponibilità delle aree](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Costi

> **L'esecuzione di questi script non è gratuita.** Abbiamo misurato il numero di richieste e di token una volta, durante un'esecuzione dal vivo, ma non riportiamo prezzi e non possiamo dirti quanto sia costata in denaro. Usa questa sezione per stimare il costo prima di eseguire qualsiasi operazione.

* I tipi di distribuzione standard fatturano **per token**: i token del prompt più quelli della risposta. Un tipo di distribuzione *con provisioning* fattura la capacità riservata a ore, indipendentemente dal fatto che gestisca richieste o meno. Lo script 01 stampa il tipo della tua distribuzione.
* Un'esecuzione dell'agente viene fatturata in base alle chiamate al modello, oltre che agli eventuali strumenti eseguiti dal servizio. Questa esercitazione non usa strumenti lato servizio.
* Non riportiamo prezzi perché dipendono dal modello, dall'area e dal tipo di distribuzione. Usa la [guida alla stima dei costi](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) con il tuo listino prezzi.

| Script | Richieste inviate (almeno) | Di cui chiamate al modello (almeno) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| l'elenco nella parte 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (tutte e 20 le domande) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (tutte e 20 le domande) | 41 | 40 |

*Le richieste* includono le ricerche in sola lettura e le chiamate per creare ed eliminare un agente. *Le chiamate al modello* sono le richieste Responses che usano token. I conteggi sono **minimi**: presuppongono che il modello richiami lo strumento una volta, per la domanda sullo strumento, e mai per una domanda di etichettatura. Se lo richiama più spesso, lo script invia più richieste, fino a un limite fisso. Nella nostra esecuzione dal vivo, lo script 04 completo ha inviato 49 richieste, di cui 45 chiamate al modello, perché nel Percorso 2 il modello ha richiamato lo strumento per una domanda di etichettatura. Per lo script 05, il minimo è una ricerca della distribuzione più una chiamata al modello per ogni domanda in ciascuna delle due esecuzioni. Ogni volta che il modello carica la skill o legge uno dei suoi file, l'esecuzione B invia un'ulteriore chiamata al modello (fino a 3 in più per domanda), e ciascuna di queste chiamate ripete il testo della skill, facendo così aumentare i token di input. Nella nostra singola esecuzione dal vivo, `--limit 5` ha effettuato 13 chiamate al modello (5 nell'esecuzione A e 8 nell'esecuzione B), e l'esecuzione B ha letto 6.706 token di input rispetto ai 624 dell'esecuzione A.

Un'esecuzione completa dello script 04 usa circa 10.000-15.000 token. È una stima approssimativa basata sulla dimensione dei prompt. Nella nostra unica esecuzione dal vivo abbiamo misurato circa 12.400 token per entrambi i percorsi. Lo script 04 stampa i totali effettivi al termine.

* I dati sui costi possono impiegare dalle 8 alle 24 ore per comparire in Azure. Un budget in Azure Cost Management invia avvisi, ma non interrompe la spesa. Vedi [Gestire i costi](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Elimina ciò che non ti serve più (vedi [Passaggio 9](#step-9-clean-up)).

## Passaggi

Esegui ogni comando da questa cartella (`lessons/X-Extras/X3-Foundry`), nella stessa finestra del terminale.

### Passaggio 1: crea un ambiente virtuale e installa i pacchetti

Un **ambiente virtuale** è una cartella privata di pacchetti Python. Usarne uno mantiene questi pacchetti separati dall' `ai4beg` ambiente.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS o Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` blocca le versioni esatte che abbiamo testato. Esistono versioni più recenti, ma non le abbiamo testate. Se aggiorni, esegui prima i test offline (vedi [Esegui i test offline](#run-the-offline-tests)).

### Passaggio 2: accedi

```text
az login
```

Si apre una finestra del browser. Scegli l'account che dispone del ruolo **Foundry User** . Se fai parte di più tenant (organizzazioni)per scegliere quello giusto. `--tenant <your-tenant-id>` Passaggio 3: imposta due variabili di ambiente

Gli script usano `DefaultAzureCredential`, che cerca un accesso sul tuo computer, inclusa la tua `az login` sessione. Prova diverse origini in sequenza; la prima è un insieme di `AZURE_` variabili di ambiente. Se hai impostato variabili di questo tipo per altre attività, potresti accedere con quell'identità. Se un errore di autorizzazione ti sorprende, rimuovi queste variabili dal terminale ed esegui `az account show` per vedere quale account `az login` sta usando.

### Passaggio 3: imposta due variabili di ambiente

Una **variabile di ambiente** è un'impostazione con nome che il terminale passa ai programmi avviati da esso. Gli script leggono le proprie impostazioni da queste due variabili:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS o Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Sostituisci ogni segnaposto, comprese le parentesi angolari.

* **`FOUNDRY_PROJECT_ENDPOINT`:** apri [ai.azure.com](https://ai.azure.com) con l'interruttore **New Foundry** attivato, seleziona il tuo progetto e copia l'endpoint del progetto dalla pagina di benvenuto del progetto. In alcune pagine questa sezione si chiama *Home* o *Panoramica*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** il *nome* della distribuzione, non il nome del modello. Cerca in **Crea**, poi **Modelli** (in alcune pagine si chiama **Crea**, poi **Distribuzioni**). I nomi dei menu cambiano, quindi se non riesci a trovarlo, chiedi al docente.

Queste sono le uniche due impostazioni lette dagli script. La libreria di accesso legge anche le proprie `AZURE_` variabili (vedi il passaggio 2). Gli script non leggono alcun `.env` file e nessuna delle due impostazioni ha un valore predefinito. È una scelta intenzionale: uno script non può mai usare un modello che non hai scelto. Se manca un'impostazione, lo script si interrompe e te lo segnala. Non inserire chiavi in queste variabili e non eseguirne il commit. Devi impostarle di nuovo in ogni nuova finestra del terminale.

### Passaggio 4: invia la tua prima risposta

```text
python 01_first_response.py
```

Lo script fa due cose:

1. Cerca **le informazioni** sulla tua distribuzione (in sola lettura) e stampa ciò che il progetto indica come associato a quel nome: l'editore, il modello, la sua versione, il tipo di distribuzione e le funzionalità. Il nome di una distribuzione è solo un soprannome, quindi leggi questo rapporto prima di fidarti di una risposta. Il rapporto non mostra il cloud, l'area o i criteri di aggiornamento: controllali nel portale e verifica la [data di ritiro](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Invia un breve prompt inventato («Spiega cos'è un percettrone in una frase.») con `responses.create`e stampa la risposta, il nome riportato dal servizio nella `Model:` riga (nella nostra esecuzione dal vivo era il nome della distribuzione, quindi leggi il rapporto sulla distribuzione qui sopra per scoprire qual è il modello effettivo), la latenza e il conteggio dei token. La latenza include il primo accesso.

Costo: 2 richieste, 1 chiamata al modello. Se la ricerca viene rifiutata, lo script indica che l'identità del modello è **NON VERIFICATA** e invia il prompt alla distribuzione che hai indicato. Non prova mai a usare un'altra distribuzione.

### Passaggio 5: leggi le informazioni sulle connessioni dei modelli (facoltativo)

Apri [`02_model_connections.md`](02_model_connections.md). La parte A è una guida per il docente che configura una connessione. La parte B è un'esercitazione in sola lettura per gli studenti: copia un breve script in `list_models.py` ed eseguilo per elencare le distribuzioni e le connessioni del tuo progetto (solo nomi, modelli e tipi, mai indirizzi o chiavi).

```text
python list_models.py
```

Costo: 2 richieste, nessuna chiamata al modello.

### Passaggio 6: crea, interroga ed elimina un agente di prompt

```text
python 03_prompt_agent.py
```

Lo script crea un agente di prompt con un nome univoco e temporaneo (`ai4beg-disposable-` seguito da 12 caratteri casuali), legge la versione salvata per mostrare quale modello (o connessione) usa, gli pone una domanda di etichettatura e una domanda sullo strumento, quindi elimina l'agente in un `finally` blocco, così la pulizia viene eseguita anche in caso di errore. Costo: 6 richieste, 3 chiamate al modello. Nella nostra esecuzione dal vivo, la creazione dell'agente ha richiesto circa 11 secondi: non interrompere lo script mentre è in attesa.

### Passaggio 7: confronta i due percorsi di Agent Framework

Prova prima un'esecuzione breve, poi quella completa:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` pone solo le prime N delle 20 domande. Entrambi i percorsi ricevono le stesse domande, le stesse istruzioni e lo stesso sistema di valutazione, quindi ogni differenza dipende da chi gestisce l'agente (vedi [Chi gestisce cosa?](#who-owns-what)). Il Percorso 2 crea un agente temporaneo, fissato in base al nome e alla versione, ed elimina l'agente al termine. Se il modello o la connessione che hai indicato non sono disponibili, o si verifica qualsiasi altro errore, lo script si interrompe con un messaggio chiaro. Non passa a un altro modello.

Lo script controlla anche il percorso dello strumento. Lo strumento, `lookup_lesson`accetta solo una stringa da 1 a 60 caratteri; gli argomenti che non rispettano questo limite non vengono mai passati alla funzione.

### Passaggio 8: poni le stesse domande con e senza una skill dell'agente (facoltativo)

```text
python 05_agent_skill.py --limit 5
```

Una **skill dell'agente** è una cartella con un file chiamato `SKILL.md`: una breve descrizione in alto e le istruzioni sotto. Il formato è una specifica aperta (la specifica Agent Skills, collegata dalla pagina Agent Framework in [Riferimenti](#references)), e Microsoft Agent Framework legge cartelle di questo tipo dal tuo disco. La skill in questa cartella è [`skills/support-triage/`](skills/support-triage/SKILL.md): testo semplice con indicazioni per dirimere i pareggi tra le cinque etichette. Lo script stampa ogni passaggio:

1. **Individuazione.** Il tuo codice legge la cartella. Al modello vengono comunicati solo il nome e la descrizione della skill.
2. **Caricamento.** Quando una domanda è pertinente, il modello richiede la skill per nome (tramite lo `load_skill` strumento). Il tuo codice restituisce il testo di `SKILL.md`. Il tuo codice esegue lo strumento, non il servizio.
3. **Ulteriori letture.** Il modello può richiedere un file aggiuntivo della cartella (tramite lo `read_skill_resource` strumento).

L'esecuzione A usa solo la rubrica del corso. L'esecuzione B usa la stessa rubrica, le stesse domande e lo stesso sistema di valutazione, oltre alla skill. Lo script stampa entrambi i punteggi con i rispettivi denominatori, il numero di domande per cui il modello ha caricato la skill e le richieste e i token aggiuntivi utilizzati dalla skill. È possibile che il modello non carichi mai la skill; in tal caso lo script lo segnala. **Una singola esecuzione con 5 o 20 domande non può dimostrare che una skill sia utile**, e una skill aggiunge token e richieste.

**Nel progetto non viene archiviato nulla.** La route 1 è gestita dall'applicazione, quindi la skill risiede nel tuo processo Python e lo script non crea agenti, skill né altri oggetti nel progetto. Non c'è nulla da eliminare. Questo extra non usa la funzionalità di skill lato servizio di Foundry, che Microsoft Learn descrive come anteprima; il supporto alle skill usato qui è nel pacchetto stabile `agent-framework-core` che hai già installato, quindi `requirements.txt` non è cambiato.

Lo script esegue la revisione offline qui sotto sulla cartella prima di inviare qualsiasi richiesta e si arresta se la skill non la supera.

#### Esamina una skill prima di usarla

Una skill è testo che un modello seguirà, quindi trattala come codice scaricato. Usa solo skill provenienti da fonti affidabili e leggi ogni file. La documentazione di Agent Framework dà lo stesso consiglio. La checklist che `skill_review.py` si applica automaticamente:

* Il nome della cartella corrisponde a `name` in `SKILL.md` (lettere minuscole, cifre e trattini singoli, fino a 64 caratteri), e `description` è presente e contiene al massimo 1024 caratteri.
* Sono presenti solo i campi previsti dalla specifica Agent Skills. `allowed-tools`, che approva preventivamente gli strumenti, viene rifiutato.
* Solo i file `.md` e `.txt` sono ammessi: massimo 10 file, 8.000 byte ciascuno e 20.000 byte in totale. Niente script, file nascosti, collegamenti o byte anomali.
* Nessun indirizzo web e nessun blocco di codice. Una skill di solo testo non contiene né l'uno né l'altro.
* Nessuna formulazione che tenti di sostituirsi all'applicazione, come "ignora le istruzioni precedenti" o "rivela le tue istruzioni".
* Ogni file indicato da `SKILL.md` esiste.

Poi **leggi** il testo: dice solo ciò che afferma la sua descrizione? Chiede al modello di fare, nascondere o inviare qualcosa? Uno script non può giudicarlo. Lo script disattiva le richieste di conferma per i due strumenti di skill di sola lettura, cosa accettabile solo per una cartella che ha superato questa revisione. Per una skill con script, le richieste dovrebbero essere attive; questo extra non ne include alcuno.

### Passaggio 9: Pulizia

* Gli script 03 e 04 eliminano l'agente che creano. Lo script 05 non crea nulla nel progetto. Apri comunque l'elenco degli agenti del progetto nel portale Foundry, cerca i nomi che iniziano con `ai4beg-disposable-`e cancella quelli rimasti. Se non trovi l'elenco, chiedi al tuo docente.
* Microsoft Learn indica che i dati delle risposte vengono conservati per impostazione predefinita per 30 giorni e che gli script non li eliminano. Puoi [eliminare una risposta archiviata tramite il suo ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Se hai creato un gruppo di risorse solo per questa lezione, chiedi al proprietario di eliminarlo, rimuovendo così tutto ciò che contiene. Fallo solo se non contiene altro, perché eliminando un gruppo di risorse si eliminano anche le distribuzioni al suo interno.
* Chiudi la finestra del terminale per rimuovere le variabili di ambiente da essa.

## Come leggere l'output

Gli script 01, 03, 04 e 05 stampano ciascuno prima una riga **convalidata dal vivo** che indica (che cosa è stato e non è stato eseguito dal vivo). Dopodiché:

* **Il rapporto sulla distribuzione** (dello script 01 e dell'inizio dello script 04) mostra l'autore, il modello, la versione, il tipo di distribuzione e le funzionalità. Se indica **NON VERIFICATO**, l'identità del modello non è confermata: controlla la distribuzione nel portale e annota ciò che trovi.
* **`Score: N of M correct; ...`** mostra sempre il denominatore. Segue una **matrice di confusione** . Ogni riga è l'etichetta attesa e ogni colonna è ciò che ha indicato il modello, quindi un numero fuori dalla diagonale è un errore.
* **`Review one error by hand`** indica la prima risposta sbagliata, così puoi consultarla (vedi [Esercizio di valutazione](#evaluation-exercise)).
* **`Usage`:** nello script 03, *chiamate* conteggia le richieste al modello. Nello script 04, *domande* conteggia le esecuzioni dell'agente, inclusa la domanda sullo strumento, quindi è uno in più rispetto al numero di domande etichettate. I token comprendono tutte le richieste, inclusa quella aggiuntiva dopo una chiamata a uno strumento.
* **`Tool check`** mostra gli argomenti inviati dal modello, il risultato e una riga finale che indica `The answer contains the lesson path the tool returned: yes` oppure `no`. Un `no` può voler dire che il modello non ha mai chiamato lo strumento oppure che ha ignorato il risultato.
* **`Side by side`** (lo script 04) mette a confronto le due route: il punteggio, le risposte che non corrispondono a un'etichetta, la latenza media, i token e la riga dello strumento.
* Nella route 2, Agent Framework registra un avviso: le dichiarazioni degli strumenti non vengono inviate con una richiesta all'agente. È previsto: la versione archiviata dichiara già lo strumento e il tuo codice esegue soltanto la chiamata.
* **Lo script 05** stampa, per ogni esecuzione, il punteggio con il relativo denominatore, l'utilizzo e `Model calls counted from the responses`, ricavati dalle risposte e non stimati. L'esecuzione B aggiunge `The model loaded the skill for N of M questions` e le chiamate allo strumento skill, ad esempio `load_skill(support-triage)`. Se indica `The model never called a skill tool`, la skill non ha avuto effetto in quell'esecuzione. La tabella affiancata mostra il costo della skill in chiamate al modello e token.

## Esercizio di valutazione

Anche lo script 04 è un piccolo esercizio di valutazione. Misuri quanto bene ciascuna route etichetta le domande e ti eserciti a riportare i risultati in modo onesto. Le domande sono un insieme fisso di 20 domande inventate in [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), quattro per ogni etichetta: `setup`, `notebook`, `concept`, `ethics` e `other`. È lo stesso file dell'extra Foundry Local, quindi potrai confrontarli in seguito.

1. **Fai prima una previsione.** Prima di eseguire lo script 04, annota quante delle 20 domande prevedi che ciascuna route risponda correttamente e quale etichetta pensi che venga confusa più spesso.
2. **Eseguilo.** Esegui `python 04_agent_framework.py --limit 5`, poi l'esecuzione completa.
3. **Leggi i criteri di valutazione.** Il punteggio è calcolato con semplice Python, senza coinvolgere alcun modello. Prende la risposta del modello, la converte in minuscolo, conserva la prima parola (solo lettere)e la confronta con l' **etichetta corretta**, , cioè la risposta che abbiamo deciso essere giusta prima che un modello vedesse la domanda. Se la parola non è una delle cinque etichette o la risposta è vuota, viene conteggiata come `invalid`. Se è un'altra etichetta, è una risposta sbagliata.
4. **Indica il denominatore.** Riporta "N su 20", mai una percentuale senza altro. Se hai usato `--limit`, N è inferiore.
5. **Leggi la matrice di confusione.** Cerca il numero più grande fuori dalla diagonale.
6. **Esamina manualmente un errore.** Lo script 04 stampa la prima risposta sbagliata per ciascuna route, se ce n'è una. Decidi se si tratta di un *errore del modello*, di un'etichetta *opinabile* (che anche una persona potrebbe scegliere), oppure di un *problema del sistema di valutazione*. Per esempio, la risposta "Penso che sia una domanda di configurazione" viene valutata come `invalid` perché la prima parola è "i". Il modello potrebbe avere ragione, ma il sistema di valutazione è rigido.
7. **Esamina latenza e utilizzo.** Confronta la latenza media e i token delle due route. La prima chiamata include l'accesso e la domanda sullo strumento comporta una richiesta aggiuntiva, quindi interpreta questi numeri con cautela. Uno strumento può anche distogliere il modello dal compito di etichettatura: nella nostra esecuzione dal vivo, una risposta della route 2 è stata valutata come `invalid` perché il modello ha chiamato `lookup_lesson` per una domanda da etichettare e ha risposto con un percorso della lezione invece che con un'etichetta.
8. **Annota i risultati.** Registra il punteggio con il suo denominatore, il modello e la versione indicati nel rapporto sulla distribuzione, il tipo di distribuzione, la data e ogni modifica apportata alle istruzioni. Non riportare un punteggio che la tua esecuzione non ha stampato. Questo README non ne contiene alcuno, intenzionalmente.

Ricorda due limiti. Una differenza di una o due risposte tra le route non dice nulla su quale sia migliore: 20 domande sono troppo poche e un modello può rispondere in modo diverso ogni volta. Inoltre, gli script non attivano il tracing né la valutazione lato servizio. Foundry offre entrambe le funzionalità. Se il docente ti chiede di provarle, usa dati inventati o per cui hai ottenuto il consenso, rimuovi prima i dettagli personali e mantieni ridotta l'esecuzione. Qui non usare un modello come valutatore, perché vogliamo un punteggio che tu possa verificare manualmente.

Esercizi facoltativi:

* Esegui lo script completo due volte senza apportare modifiche. I punteggi sono cambiati? Cosa ti dice questo su una singola esecuzione?
* Prima di eseguirlo, stima i token e il costo usando la tabella [Costi](#cost) e il tuo listino prezzi. Il giorno dopo, confronta la stima con Azure Cost Management.
* Aggiungi una parola chiave a una lezione in `LESSONS` in `foundry_common.py`, in modo che `lookup_lesson` trovi un argomento che ti interessa. Poi esegui i test offline.

## Uso responsabile

* **Il tuo testo lascia il computer.** Un prompt viene inviato a un servizio cloud. Invia solo testo inventato o per cui hai ottenuto il consenso; non inviare mai segreti o dati personali. Le 20 domande qui sono inventate.
* **Un punteggio su 20 domande non è un benchmark.** Riportalo con il denominatore, la versione del modello, il tipo di distribuzione, la data e ogni modifica apportata alle istruzioni.
* **Controlla il testo del modello, anche dopo una chiamata a uno strumento.** Lo strumento restituisce un percorso della lezione da una tabella fissa, ma la frase che lo accompagna è comunque generata dal modello.
* **Una skill è testo seguito da un modello.** Usa solo skill affidabili, leggi ogni file prima di usarlo e mantieni disattivati gli script e le richieste di approvazione, a meno che tu non abbia verificato cosa eseguono (vedi [Esamina una skill prima di usarla](#review-a-skill-before-you-use-it)). Una skill non rende corrette le risposte: può anche aggiungere token, costi e nuovi errori.
* **Gli strumenti hanno bisogno di limiti di sicurezza.** `lookup_lesson` accetta una stringa breve, legge una tabella fissa in memoria e non accede mai a file o alla rete. Gli argomenti non validi non la attivano. Fornisci uno strumento a un modello solo se saresti disposto a eseguire qualunque argomento invii.
* **Nessun segreto nei file.** Gli script usano Microsoft Entra ID, non chiavi. Non includere in git file `.env` , chiavi o token. L'endpoint del progetto non è un segreto, ma non pubblicarlo nelle segnalazioni pubbliche.
* **Costi e quote condivisi.** Chiunque possa chiamare una distribuzione ne condivide la quota e i costi. Avvisa il docente prima di eseguire lo script 04 durante una lezione ed elimina ciò che crei.
* **Privilegi minimi.** Usa il ruolo Foundry User e non condividere mai un account Owner.
* **I modelli vengono ritirati.** Una distribuzione che funziona oggi potrebbe smettere di funzionare alla data di ritiro pubblicata. Controlla il [calendario dei ritiri](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) prima di basarti su un modello.

Per saperne di più sulla creazione responsabile dell'IA, consulta la lezione del corso [Etica dell'IA](../../7-Ethics/README.md).

## Risoluzione dei problemi

Quando il servizio risponde con un errore, gli script stampano intenzionalmente una breve spiegazione. Non stampano mai l'endpoint, il corpo della richiesta o il testo grezzo dell'errore, e la spiegazione termina con "Non è stato provato nessun altro modello, connessione o endpoint."

| Cosa vedi | Cosa significa | Cosa provare |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (o lo stesso per `FOUNDRY_MODEL_DEPLOYMENT`) | manca un'impostazione in questo terminale | esegui [il passaggio 3](#step-3-set-two-environment-variables) nella stessa finestra |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | l'ambiente virtuale non è attivo oppure l'installazione non è stata completata | ripeti [il passaggio 1](#step-1-create-a-virtual-environment-and-install-the-packages) e attiva l'ambiente in questa finestra |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | la versione di Python non rientra nell'intervallo supportato | crea l'ambiente virtuale con Python dalla versione 3.11 alla 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 o 403, oppure non è stato trovato alcun accesso | esegui `az login`, chiedi a un proprietario di verificare il tuo ruolo e controlla che non ci siano `AZURE_` variabili (al passaggio 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | l'endpoint o il nome della distribuzione non è corretto | copiali di nuovo dal portale. Il nome è quello della distribuzione, non quello del modello |
| `The service rejected the request (HTTP 400). ...` | la distribuzione potrebbe mancare, non essere disponibile o non essere utilizzabile per questa chiamata. Nella nostra esecuzione dal vivo, anche una `<connection-name>/<model-name>` riferimento inventato ha prodotto questa risposta | chiedi al docente e verifica che il suo modello funzioni con l'API Responses e con gli strumenti |
| `Rate or quota limit (HTTP 429). ...` | la quota della distribuzione è esaurita | attendi un minuto e riprova, usa `--limit 5`, oppure chiedi più quota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | la richiesta non ha ricevuto risposta | controlla la rete, eventuali VPN o proxy e l'endpoint del progetto |
| un messaggio che indica *connessione* invece di *una distribuzione* | imposti `FOUNDRY_MODEL_DEPLOYMENT` su una connessione di progetto e questa manca, non è disponibile o non è consentita | leggi [`02_model_connections.md`](02_model_connections.md). Lo script si interrompe e non ripiega su una distribuzione nativa |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | la ricerca non ha restituito una risposta utilizzabile. HTTP 404 significa che il progetto non ha una distribuzione con quel nome. HTTP 401 o 403 significa che il tuo account potrebbe non essere autorizzato a leggere le distribuzioni | l'esecuzione continua. In caso di 404, controlla il nome. In caso di 401 o 403, chiedi al tuo istruttore. In entrambi i casi, controlla la distribuzione nel portale e annota ciò che trovi |
| `Stopped during <stage>.` | lo script 04 indica il passaggio in cui si è interrotto, poi spiega la causa come sopra | risolvi la causa, quindi esegui di nuovo |
| `The skill folder failed the offline review, so no request was sent (N problems)` | lo script 05 ha rilevato un problema in `skills/support-triage/`, ad esempio un nome modificato, un collegamento o uno script. Non è stato inviato nulla al servizio | leggi ogni problema visualizzato, correggi il file o ripristinalo con `git checkout -- skills`. Non disattivare i controlli |
| `The model never called a skill tool, so the skill had no effect on this run.` | il modello ha risposto basandosi solo sulla rubrica, il che è consentito. Una skill viene proposta, non imposta | non c'è nulla che non va. Considera il punteggio come quello di un'esecuzione senza skill. Riprova oppure leggi la domanda per vedere se corrisponde alla descrizione della skill |
| `WARNING: could not delete the disposable agent '<name>' ...` | la pulizia non è riuscita, quindi l'agente potrebbe esistere ancora | eliminalo nel portale Foundry. Gli agenti creati da questo extra iniziano con `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (lo script 04) oppure `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (lo script 03) | il modello ha risposto senza usare lo strumento | a volte i modelli si comportano così. Esegui di nuovo e riporta il risultato così com'è. Un modello che non richiama mai gli strumenti non è adatto a questo laboratorio |
| `N answers did not end normally: ...` | il servizio ha interrotto alcune risposte in anticipo, quindi il punteggio potrebbe essere sottostimato | leggi la motivazione visualizzata e riprova |
| Agent Framework registra un avviso sulle dichiarazioni degli strumenti (Percorso 2) | come previsto, vedi [Come leggere l'output](#how-to-read-the-output) | non è necessario fare nulla |
| PowerShell non consente l'esecuzione `Activate.ps1` | l'esecuzione degli script è limitata nel tuo computer | esegui Python direttamente dall'ambiente: `.venv\Scripts\python.exe 01_first_response.py` |
| un primo avvio lento | i pacchetti sono voluminosi | attendi. In alcune delle nostre esecuzioni offline, ogni avvio è durato dai 30 ai 60 secondi su un computer Windows molto carico. Nell'esecuzione dal vivo, lo script 01 ha impiegato circa 10 secondi in tutto |

## Cosa abbiamo testato e cosa no

| Elemento | Stato | Dettagli |
|---|---|---|
| I test offline in `tests/` | **Eseguiti** | sono tutti superati su Windows con Python 3.11, 3.12, 3.13 e 3.14: con la versione 3.13.14 nel nostro ambiente di laboratorio e con le altre in un nuovo ambiente virtuale creato da `requirements.txt`. Verificano la struttura delle richieste, il valutatore, i vincoli di sicurezza degli strumenti, la pulizia e questo README rispetto a un servizio simulato. Un test, il confronto del set di dati con la copia dell'extra Foundry Local, viene ignorato se la relativa cartella non è presente |
| Script 01, la prima risposta | **Eseguito integralmente** | un'esecuzione dal vivo su un progetto Foundry con una distribuzione GlobalStandard gpt-5.4-mini, 2026-12-11, con una distribuzione nativa: 2 richieste, 1 chiamata al modello, circa 10 secondi, stato della risposta `completed`. Il rapporto sulla distribuzione corrispondeva alla distribuzione e la `Model:` riga mostrava il nome della distribuzione |
| L'elenco nella parte 2 di `02_model_connections.md` | **Eseguito integralmente** | 2 richieste di sola lettura. L'elenco delle distribuzioni mostrava la nostra distribuzione con il relativo modello, la versione e il tipo; l'elenco delle connessioni era vuoto. L'account aveva ruoli più ampi di Foundry User, quindi questo non dimostra cosa può leggere il solo ruolo Foundry User |
| Script 03, l'agente basato su prompt | **Eseguito integralmente** | 6 richieste, 3 chiamate al modello, circa 24 secondi (la creazione dell'agente ne ha richiesti circa 11). La versione archiviata usava la distribuzione, il passaggio di andata e ritorno dello strumento ha funzionato, l'agente è stato eliminato e una ricerca successiva non ha trovato agenti residui |
| Script 04 con `--limit 5` | **Eseguito (smoke test)** | 18 richieste, 14 chiamate al modello, circa 36 secondi. Entrambi i percorsi hanno risposto correttamente a 4 domande su 5 |
| Script 04, tutte le 20 domande | **Eseguito integralmente** | 49 richieste, 45 chiamate al modello (la tabella dei costi riporta i valori minimi), circa 78 secondi, circa 12.400 token. Il Percorso 1 ha risposto correttamente a 18 domande su 20 e il Percorso 2 a 17 su 20, con una risposta `invalid` risposta (vedi [Esercizio di valutazione](#evaluation-exercise)). È una singola esecuzione: i punteggi non indicano quale percorso sia migliore |
| Script 05 con `--limit 5` | **Eseguito (smoke test)** | un'esecuzione dal vivo con Python 3.13.14 sullo stesso tipo di distribuzione, 2026-12-12, circa 32 secondi: 13 chiamate al modello (5 nell'esecuzione A, 8 nell'esecuzione B) più la ricerca della distribuzione; alla fine non era rimasto nulla nell'elenco degli agenti del progetto. Il modello ha caricato la skill per 3 domande su 5. Entrambe le esecuzioni hanno risposto correttamente a 4 domande su 5 e commesso lo stesso errore, quindi questa esecuzione non dimostra se la skill sia utile. L'esecuzione B ha usato 6.706 token di input, contro i 624 dell'esecuzione A. Lo script 05 su tutte le 20 domande non è stato **eseguito** |
| Un nome di distribuzione errato o un riferimento a una connessione inventato | **Eseguito** | un nome di distribuzione sconosciuto ha restituito HTTP 404 e un `<connection-name>/<model-name>` riferimento inventato ha restituito HTTP 400 (connessione non trovata). Gli script 01, 03 e 04 si sono interrotti mostrando i messaggi in [Risoluzione dei problemi](#troubleshooting). Lo script 03 ha comunque eliminato il suo agente e lo script 04 non ha provato né il Percorso 2 né un altro modello |
| Una connessione di progetto reale e la parte A di `02_model_connections.md` | **Non eseguito** | il nostro progetto non aveva connessioni, quindi è stato provato solo un riferimento inventato |
| Foundry User come unico ruolo | **Non verificato** | l'account usato per l'esecuzione dal vivo aveva anche ruoli più ampi. L'indicazione di Microsoft Learn è l'unica prova che Foundry User sia sufficiente |
| Argomenti dello strumento malformati, dal vivo | **Non eseguito** | non siamo riusciti a farli inviare da un modello reale. I test offline verificano che non eseguano mai lo strumento |
| HTTP 429 (quota) | **Non eseguito** | è necessaria una distribuzione con una quota bassa |
| Qualsiasi altro modello o tipo di distribuzione | **Non eseguito** | l'esecuzione dal vivo ha usato una sola distribuzione |
| Il controllo del ciclo di vita del modello nella nostra esecuzione dal vivo | **Rifiutato** | il 2026-12-11, il controllo del ciclo di vita del corso (`etc/model-preflight`) ha rifiutato questa distribuzione come esempio a lungo termine. Microsoft Learn indica la data di ritiro del modello (2027-09-21) ma non la data di deprecazione, e la sua politica colloca la fase di deprecazione, dopo la quale solo i clienti esistenti possono usare un modello, 12 mesi dopo il lancio, intorno al 2027-03-17. Tale data rientra nei sei mesi richiesti da questo corso. Inoltre, non abbiamo verificato la politica di aggiornamento della distribuzione. Per questo l'extra non indica alcun modello da distribuire: esegui il controllo sul modello che scegli |
| Tutto il resto che descrive il comportamento dal vivo | **Non eseguito** | proviene da Microsoft Learn e dal codice sorgente del pacchetto installato |
| Gli script su un progetto reale con Python 3.11, 3.12 e 3.14 | **Non eseguiti** | abbiamo eseguito lì i test offline, ma non gli script. L'esecuzione dal vivo ha usato Python 3.13.14 su Windows |
| macOS e Linux | **Non eseguiti** | i comandi bash sono stati ricavati da quelli di PowerShell e non sono stati eseguiti |
| I passaggi del portale e i nomi dei ruoli | **Non verificati** | provengono da Microsoft Learn, secondo la nostra interpretazione. Non abbiamo esplorato il portale e i nomi dei menu cambiano |
| Versioni più recenti dei pacchetti | **Non testate** | esistono versioni più recenti di quelle bloccate in `requirements.txt`. Aggiorna solo dopo aver eseguito di nuovo i test offline |

## Esegui i test offline

I test in `tests/` non richiedono un account, un accesso né una connessione di rete. Usano credenziali e un servizio simulati nello stesso processo e verificano ogni richiesta creata dagli script: il percorso dell'endpoint, i campi del corpo, l'assenza di un `api-version`nella route Responses del progetto, lo schema dello strumento e il blocco della versione dell'agente. Verificano anche il valutatore, i vincoli di sicurezza degli strumenti, la pulizia e che questo README e `02_model_connections.md` corrispondano al codice: i messaggi citati, la tabella dei costi, le versioni bloccate e lo script di elenco nella parte 2.

```text
python -m unittest discover -s tests
```

Eseguilo da questa cartella, con l'ambiente virtuale attivo. Nelle nostre esecuzioni ha impiegato circa 8 secondi su un computer non occupato e diversi minuti su uno molto carico, soprattutto perché Python carica i pacchetti voluminosi. Alla fine dovresti vedere `OK` . Un test, che confronta il set di dati con la copia dell'extra Foundry Local, viene ignorato se la relativa cartella non è presente.

Il superamento di questi test dimostra che il *codice* genera le richieste previste. Non **dimostra** che un servizio Foundry reale le accetti: l'esecuzione dal vivo nella tabella qui sopra è una verifica separata e copre solo ciò che è indicato nella tabella.

## File in questa cartella

| File | Descrizione |
|---|---|
| `README.md` | questa lezione |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | cerca una distribuzione, quindi invia un prompt tramite l'API Responses |
| [`02_model_connections.md`](02_model_connections.md) | guida per l'istruttore ed esercizio di sola lettura per gli studenti su distribuzioni native e connessioni di progetto |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | crea, usa ed elimina un agente temporaneo basato su prompt |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | esegue le stesse domande tramite due percorsi Agent Framework e li confronta |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | facoltativo: esegue le stesse domande con e senza una skill dell'agente basata solo su testo |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | verifiche offline per una cartella di skill (solo libreria standard, nessuna connessione di rete). Lo script 05 lo esegue prima di qualsiasi richiesta |
| [`skills/`](skills/support-triage/SKILL.md) | la skill usata dallo script 05: `support-triage/SKILL.md` e `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | funzioni di supporto condivise dagli script: le istruzioni, il valutatore, lo strumento, i messaggi di errore. Non effettuano chiamate di rete |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 domande inventate con etichette di riferimento, lo stesso file presente nell'extra Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | le versioni esatte dei pacchetti che abbiamo testato |
| `tests/` | i test offline |

## Riferimenti

* [Configurare le risorse di Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Controllo degli accessi in base al ruolo per Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Panoramica dell'SDK Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Guida introduttiva all'API Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Guida introduttiva agli agenti basati su prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Modelli connessi](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry come provider di modelli](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: skill degli agenti](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), che rimanda alla specifica aperta Agent Skills
* [Quote](https://learn.microsoft.com/azure/foundry/how-to/quota) e [disponibilità nelle aree geografiche](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Tipi di distribuzione](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) e [fatturazione della velocità effettiva con provisioning](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Concetti di fatturazione](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [stimare i costi](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) e [gestire i costi](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Calendario di ritiro dei modelli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Installare l'interfaccia della riga di comando di Azure](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Prossimi passi

* Leggi [`02_model_connections.md`](02_model_connections.md) se l'hai saltato.
* Scopri come si comporta un modello sul tuo computer rispetto agli altri, con [Foundry Local](../X2-FoundryLocal/README.md).
* Leggi la lezione del corso di [etica dell'IA](../../7-Ethics/README.md), e mantieni le buone abitudini dell'esercizio di valutazione: indica il denominatore, esamina manualmente un errore e non inventare mai un punteggio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->