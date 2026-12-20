# Esegui un modello linguistico di piccole dimensioni sul tuo computer con Foundry Local

Benvenuto! Questo approfondimento facoltativo mostra come eseguire un **modello linguistico** (un programma che legge e scrive testo) interamente **sul tuo computer**. Il percorso richiesto non necessita di account, chiavi o pagamenti e non viene scaricato alcun modello finché non dai il consenso.

Assegnerai al modello due piccoli compiti. Per prima cosa, classificherà 20 domande inventate di supporto ai corsi in cinque categorie e tu **valuterai** le sue risposte usando semplici regole Python. Poi risponderà a una domanda chiedendo a una piccola funzione di ricerca in sola lettura (un **strumento**) che le indichi quale lezione tratta un argomento. Un modello molto piccolo commette parecchi errori, ed è proprio questo il senso della lezione: misurerai gli errori, ne esaminerai alcuni manualmente e deciderai fino a che punto puoi fidarti del modello.

Nessuna delle altre lezioni dipende da questa, quindi puoi saltarla e tornarci quando vuoi.

## Cosa imparerai

* Cos'è Foundry Local e come eseguire un modello con il suo SDK Python
* Come vedere i dettagli di un modello (dimensioni, licenza, dispositivo) *prima* di accettarne il download
* Come inviare un messaggio di chat e leggere la risposta, il conteggio dei token e i tempi
* Come valutare un modello su 20 domande etichettate e perché un punteggio deve indicarne il *denominatore* («6 su 20», non solo una percentuale)
* Come esaminare manualmente una risposta errata e decidere se si tratta di un errore del modello, di un'etichetta discutibile o di un problema del sistema di valutazione
* Come un modello può chiamare uno strumento in sicurezza: controllare gli argomenti, eseguire una funzione in sola lettura e rinviare il risultato

## Cos'è Foundry Local?

**Foundry Local** è un runtime Microsoft per eseguire modelli di IA sul tuo dispositivo. Fornisce un **SDK** (kit di sviluppo software: un pacchetto che consente al tuo codice di usarlo), un catalogo di modelli preparati per i computer di uso comune e l'uso automatico dell'hardware, con la CPU come alternativa. Ogni modello può essere disponibile in diverse *varianti*. Una variante è una versione di un modello creata per un tipo specifico di hardware: il processore (CPU)una scheda grafica (GPU) o un'unità di elaborazione neurale (NPU). In questa lezione viene sempre richiesta la variante per CPU, così ogni partecipante ottiene un'esecuzione dello stesso tipo.

Con l'SDK, il modello viene eseguito **all'interno del tuo programma Python**, quindi non devi avviare un server separato. Foundry Local offre anche uno strumento da riga di comando (ancora in anteprima) e un server web locale facoltativo. Questa lezione non usa né l'uno né l'altro.

È privato? La documentazione di Microsoft afferma che le richieste e le risposte vengono elaborate sul dispositivo e che Foundry Local può comunque usare la rete per scaricare modelli e componenti e per la diagnostica facoltativa. Non è necessario un abbonamento Azure. L'esecuzione locale mantiene il testo sul tuo computer, ma non rende un modello corretto o innocuo: prima di usare un modello su qualcosa di reale, leggi la sezione sull'uso responsabile.

Ecco alcuni termini usati in questa lezione:

| Termine | Significato in questo contesto |
|---|---|
| modello | il grande file di numeri che trasforma il testo in una risposta |
| alias | il nome breve di un modello nel catalogo, ad esempio `qwen2.5-0.5b` (il `0.5b` significa circa mezzo miliardo di numeri modificabili, una quantità minima rispetto ai modelli alla base dei servizi di chat ospitati) |
| token | una piccola porzione di testo, all'incirca una parola breve o una parte di una parola |
| etichetta di riferimento | la risposta che abbiamo stabilito essere corretta *prima che* un modello vedesse la domanda |
| denominatore | il totale rispetto al quale si calcola un punteggio: in «6 su 20», il denominatore è 20 |
| strumento | una normale funzione che il modello può *chiedere* al tuo codice di eseguire |

## Prima di iniziare

| Cosa serve | Dettagli |
|---|---|
| Python | dalla versione 3.11 alla 3.14, l'intervallo dichiarato dall'SDK fissato. Abbiamo eseguito la lezione con il modello reale su Python 3.13.14 e i test unitari su tutte le versioni dell'intervallo (vedi [Cosa abbiamo testato e cosa no](#what-we-tested-and-what-we-did-not)) |
| Spazio su disco | circa 300 MB per i pacchetti Python, più 822 MB per il modello che abbiamo testato, una volta accettato il download |
| Memoria | nelle nostre esecuzioni, lo script ha usato al massimo circa 1,6 GB |
| Tempo | considera qualche minuto. Nelle nostre esecuzioni, l'avvio dell'SDK ha richiesto da 20 a 36 secondi e l'intera lezione 97 secondi (la nostra esecuzione più veloce dello script) fino a 213 secondi (l'esecuzione del notebook) su un computer occupato |
| Account, chiave o pagamento | nessuno |
| Testato su | Un portatile Windows 11 x64, con il modello eseguito sulla CPU (vedi Differenze tra piattaforme) |

Se non hai ancora configurato Python per il corso, inizia da [Come eseguire il codice](../../0-course-setup/how-to-run.md).

## Installazione

Apri un terminale in questa cartella (`lessons/X-Extras/X2-FoundryLocal`) e crea un **ambiente virtuale**. È una cartella privata per i pacchetti, così questa lezione non modifica gli altri ambienti Python.

Su Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Su macOS o Linux (abbiamo testato solo i comandi per Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` deve visualizzare una versione compresa tra la 3.11 e la 3.14. Se usi invece l'ambiente conda del corso, esegui `python --version` lì, perché questo SDK non si installa sulle versioni precedenti o successive. `pip install -r requirements.txt` poi installa l'SDK e i suoi requisiti: è l'unico passaggio di installazione. Non è necessario installare lo strumento Foundry Local da riga di comando.

Lo script non richiede altro. Per eseguire il **notebook** da un nuovo ambiente virtuale, anche quell'ambiente deve avere un kernel per notebook: esegui `pip install ipykernel` lì (abbiamo eseguito il notebook con `ipykernel` 7.4.0)oppure usa l'ambiente conda del corso, che lo include già.

### Perché proprio questa versione dell'SDK?

`requirements.txt` contiene una sola riga: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** fissa intenzionalmente una versione. Abbiamo scelto la versione più recente che ha superato i nostri controlli, non la più recente disponibile: l'11/12/2026, la versione 2.5.0 era la più recente nell'indice dei pacchetti che abbiamo usato. In un piccolo test degli strumenti, non incluso in questa cartella (uno strumento meteo, seguito da una seconda richiesta che invia nuovamente il risultato dello strumento), la versione 2.4.1 ha usato il risultato nella risposta, mentre la 2.5.0 ha effettuato la stessa chiamata allo strumento e poi ha risposto: «Mi dispiace, ma non posso aiutarti con questa richiesta». Abbiamo eseguito quel test con la 2.4.1 e la 2.5.0 l'11/12/2026. Anche le verifiche precedenti con le versioni 2.2.1, 2.3.0, 2.3.1 e 2.4.0 hanno fornito una risposta corretta, ma non le abbiamo ripetute. La chat normale funzionava con la 2.5.0. Il test ha usato un modello molto piccolo, quindi non possiamo dire se i modelli più grandi siano interessati; inoltre non abbiamo eseguito lo script di questa lezione con la 2.5.0. Fissiamo la versione 2.4.1. Se in seguito vuoi usare un SDK più recente, esegui nuovamente i test unitari e il passaggio relativo agli strumenti prima di fidarti dei risultati.
* **`; python_version < "3.15"`** è un *marcatore*. Indica a pip di usare questa riga solo con versioni di Python precedenti alla 3.15, perché i metadati dell'SDK dichiarano il supporto per Python dalla versione 3.11 alla 3.14. Con Python 3.15, pip visualizza `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` e non installa nulla; lo script quindi si interrompe con un messaggio chiaro (vedi Risoluzione dei problemi).
* Il pacchetto si chiama **`foundry-local-sdk`**. Un pacchetto chiamato `foundry-local` (senza `-sdk`) non è questo SDK, quindi non installarlo.

### Verifica l'installazione (Nessun modello viene scaricato)

```powershell
python foundry_local_labeller.py --list
```

Questo avvia Foundry Local, mostra i modelli utilizzabili in questa lezione e non ne scarica nessuno. Nelle nostre esecuzioni, il primo avvio ha richiesto da 20 a 36 secondi. L'elenco è intenzionalmente limitato: un modello deve dichiarare che la sua licenza è `apache-2.0` oppure `mit`, deve avere una variante per CPU e deve essere un modello testuale per chat o programmazione.

*Esempio di esecuzione dell'11/12/2026, portatile Windows 11 x64, Python 3.13.14, SDK 2.4.1 (estratto: tre righe dell'output reale del `--list` comando, omettendo le altre righe):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Ogni riga mostra l'alias, la dimensione del download, se l'SDK ha trovato il modello nella cartella in cui lo ha cercato (`downloaded`)e se il catalogo dichiara che il modello supporta le chiamate agli strumenti. Quest'ultima informazione è un'affermazione dell'editore, non una prova: perciò la lezione la verifica con un vero ciclo di andata e ritorno nella sezione «Fai chiamare uno strumento al modello». Abbiamo testato solo `qwen2.5-0.5b`. Le altre righe ti permettono di vedere cosa offre il tuo catalogo.

Qui `downloaded=no` è stato visualizzato anche se il modello era già sul computer, perché non avevamo indicato allo script dove si trovavano i modelli. Le sezioni «Controlla prima di scaricare» e «Risoluzione dei problemi» spiegano perché.

## Controlla prima di scaricare

Un modello è un file grande, quindi una lezione non dovrebbe mai scaricarlo a tua insaputa. Questa lezione non lo fa mai. Se il modello manca, lo script ne mostra prima i dettagli e si interrompe; lo scarica solo se aggiungi `--consent-download` (nel notebook, se modifichi `I_CONSENT_TO_DOWNLOAD` in `True`).

| Situazione | Cosa succede |
|---|---|
| Il modello è già sul tuo computer | Non c'è nulla da scaricare e la lezione prosegue |
| Il modello manca e non hai dato il consenso | Lo script mostra i dettagli, dichiara che non è stato scaricato nulla e si interrompe con il codice di uscita 2 |
| Il modello manca e hai aggiunto `--consent-download` | Lo script lo scarica, mostrando una riga ogni 10 percento, e prosegue |

I dettagli sono l'alias, la variante esatta, il dispositivo, la dimensione del download, la licenza e la cartella in cui verrebbero archiviati i file. Ecco cosa abbiamo osservato su un computer in cui la cartella predefinita dei modelli dell'SDK era vuota:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Esempio di esecuzione dell'11/12/2026, portatile Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (output reale, codice di uscita 2, nessun download):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Leggi questi dettagli prima di dare il consenso. Verifica di avere spazio su disco e una connessione che sei disposto a usare, e leggi la licenza del modello. La licenza indicata è quella dichiarata dall'editore: prima di basare qualcosa sul modello, leggi la licenza effettiva. Per dare il consenso:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Non abbiamo eseguito il download vero e proprio, perché il modello era già sul computer usato; quindi non c'è un output di download reale da mostrare. La logica decisionale è coperta dai test unitari, che usano un modello fittizio.

Se hai già scaricato modelli con lo strumento Foundry Local da riga di comando, l'SDK potrebbe cercarli in una cartella diversa da quella usata dallo strumento. Sul nostro computer è successo: l'SDK indicava `cached: False` finché non abbiamo aggiunto `--cache-dir <folder with your downloaded models>`. Lo strumento da riga di comando `foundry cache location` mostra la propria cartella.

## ✍️ Esempio: [Etichettare domande e chiamare uno strumento con Foundry Local](X2-FoundryLocal.ipynb)

Apri il [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook ed eseguilo cella per cella. Seleziona il kernel (l'ambiente Python) in cui hai eseguito `pip install -r requirements.txt`. Il notebook spiega ogni passaggio man mano e contiene l'output di un'esecuzione reale salvato, così puoi confrontarlo con i tuoi risultati. Nessun modello viene scaricato, a meno che tu non modifichi `I_CONSENT_TO_DOWNLOAD`.

Preferisci un terminale? Esegui la stessa lezione come script da questa cartella:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Opzione | Cosa fa |
|---|---|
| `--alias` | L'alias del modello da usare. È obbligatorio e non ha un valore predefinito. `qwen2.5-0.5b` è l'alias che abbiamo *testato*, non una raccomandazione |
| `--list` | Elenca i modelli utilizzabili in questa lezione e poi si interrompe |
| `--cache-dir` | La cartella che contiene i modelli scaricati. Se omessa, viene usata la cartella predefinita dell'SDK |
| `--consent-download` | Dà il consenso a scaricare il modello se manca |
| `--system-prompt-file` | Usa un prompt di sistema personalizzato, da un file di testo, al posto di quello integrato |
| `--limit N` | Usa solo le prime N domande. Il punteggio usa quindi N come denominatore |
| `--skip-tool` | Salta il ciclo di andata e ritorno dello strumento |
| `--results-json` | Scrive le risposte grezze, i tempi e il punteggio in un file JSON |
| `--questions` | Usa un altro file di domande etichettate |

Lo script termina con 0 se completa l'esecuzione, con 1 se si verifica un errore e con 2 se salta l'esecuzione (per esempio, un alias che non è nel catalogo oppure un modello non scaricato senza aver dato il consenso).

`qwen2.5-0.5b` è un modello molto piccolo di una famiglia più datata. Un modello piccolo più recente potrebbe andare meglio, ma non ne abbiamo testato altri e ogni nuovo modello richiederebbe una decisione di download e verifiche specifiche.

I risultati qui sotto provengono dalle nostre esecuzioni dello script e del notebook. Sono tutti autentici e nessuno è stato modificato, tranne nei blocchi indicati come «estratto».

> **Esecuzione di esempio del 2026-12-11, laptop Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB di memoria; il modello è stato eseguito sulla CPU, condivisa con altri programmi e impegnata in quel momento), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Il modello era già presente su questo computer e lo abbiamo indicato `--cache-dir` come modello da usare. I tuoi tempi saranno diversi.

## Un'unica chat completion

Una **chat completion** consiste in una domanda e una risposta. Lo script carica il modello in memoria (9,2 secondi nell'esecuzione del notebook) e gli chiede di spiegare un percettrone in una frase, limitando la risposta a 80 token affinché un computer lento non debba attendere un lungo tema.

*Esecuzione di esempio del 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (esecuzione dello script, estratto):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Cosa osservare:

* La risposta si interrompe a metà frase. `finish: length` indica che è stato il nostro limite di 80 token a interromperla, non il modello. `finish: stop` indicherebbe che il modello ha terminato da solo.
* Abbiamo chiesto *una* frase e ne abbiamo ottenute diverse. I modelli piccoli spesso ignorano le istruzioni sulla lunghezza.
* La fluidità non equivale alla correttezza. «Classificazione binaria» significa due classi, ma la risposta dice «due o più gruppi». Un testo scorrevole può nascondere un errore: per questo il resto della lezione assegna un punteggio alle risposte invece di fidarsi del modo in cui sono formulate.
* La temperatura è 0, il che significa che il modello sceglie sempre il token successivo più probabile; quindi la stessa domanda dovrebbe dare la stessa risposta. Questo rende i risultati *riproducibili*. ma non li rende corretti.

## Etichettare le domande e valutare le risposte

`support_questions.json` contiene 20 **inventate** domande che uno studente potrebbe porre in questo corso, senza usare dati di studenti reali. Ognuna ha un'etichetta di riferimento. Le etichette sono cinque (`setup`, `notebook`, `concept`, `ethics` e `other`) e ci sono quattro domande per ogni etichetta. Un programma che indovinasse sempre la *stessa* etichetta ne azzeccherebbe 4 su 20, proprio come farebbe in media tirando a indovinare (una volta su cinque). È il risultato che il modello deve superare per dimostrare di essere utile.

Il **prompt di sistema** è l'istruzione che il modello legge prima di ogni domanda. Questo è quello predefinito:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Ogni domanda viene inviata al modello come `Question: <the question>` seguita da `Label:`, in una nuova sessione di chat, così una domanda non vede mai le altre. Ogni risposta è limitata a 16 token.

I modelli non rispondono sempre con una sola parola pulita, quindi il valutatore adotta un criterio semplice e rigoroso. `normalise_answer` rimuove gli spazi iniziali e finali, converte la risposta in minuscolo e conserva la **prima sequenza di lettere**. Così `Setup.` e `**Setup**` diventano `setup`, mentre `I think this is about ethics` diventa `i`, che non è un'etichetta. Una risposta vuota o che non corrisponde a una delle cinque etichette viene conteggiata come **non valida**. È errata e viene comunque conteggiata nel totale di 20. Puoi non essere d'accordo con questa regola. È una regola che *abbiamo* scritto noi, e una regola diversa darebbe un punteggio diverso.

`score_labels` confronta le risposte normalizzate con le etichette di riferimento. Restituisce il numero di risposte corrette, il totale (il denominatore), il numero di risposte non valide e una **matrice di confusione**: con una riga per ogni etichetta di riferimento e una colonna per ogni risposta, così le risposte corrette si trovano sulla diagonale. Non stampa percentuali, perché una percentuale basata su 20 domande sembra più precisa di quanto sia.

*Esecuzione di esempio del 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (esecuzione dello script con il prompt predefinito, estratto):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Come interpretare questi dati:

* Il modello ha ottenuto **6 risposte corrette su 20** , contro 4 su 20 se si indovina sempre un'unica etichetta. Due domande in più sono **non** sono una prova che il classificatore sia valido e, con sole 20 domande, una o due risposte possono cambiare il risultato.
* Il modello **non ha mai** risposto `concept` oppure `other`. Ha risposto `notebook` 8 volte e `ethics` 7 volte, quindi 15 delle 20 risposte usavano soltanto queste due parole.
* 3 delle 20 risposte erano **non valide**: `activation`, `convolutions` e `language` sono parole copiate dalla domanda, non etichette.
* Le risposte sono brevi (37 token di completamento per tutte e 20 le risposte), ma le istruzioni e la domanda vengono inviate di nuovo a ogni chiamata. Ecco da dove provengono i 2636 token del prompt.
* I tempi sono stati misurati su un computer condiviso e impegnato. Le stesse 20 domande hanno richiesto 70,21 secondi in questa esecuzione dello script e 84,74 secondi nell'esecuzione del notebook, che ha restituito anche le stesse 20 risposte grezze.

### Resoconto onesto di una modifica al prompt

Dopo la prima esecuzione abbiamo provato a fare **una** modifica al prompt: l'ultima riga, `Reply with the label only: one lowercase word and nothing else.`, è diventata `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Ecco tutte le esecuzioni che abbiamo fatto:

| Esecuzione (script o notebook) | Prompt | Corrette | Non valide | Tempo per 20 chiamate |
|---|---|---|---|---|
| Script | Predefinito | 6 su 20 | 3 su 20 | 70,21 s |
| Notebook | Predefinito | 6 su 20 | 3 su 20 | 84,74 s |
| Script | Ultima riga modificata | 7 su 20 | 4 su 20 | 47,83 s |

* La riga modificata ha cambiato **15 delle 20 risposte** (solo 5 sono rimaste uguali dopo la normalizzazione), ma il punteggio è cambiato di una domanda (da 6 a 7 su 20) e il numero di risposte non valide è passato da 3 a 4. Una variazione di una domanda su 20 è rumore, non un progresso.
* Il punto debole del modello si è spostato. Con il prompt predefinito non ha mai risposto `concept` oppure `other`. Con la riga modificata non ha mai risposto `setup` oppure `notebook`.
* Abbiamo modificato il prompt *dopo aver* letto gli errori del modello sulle stesse 20 domande; quindi il risultato di 7 su 20 **non è una stima equa** di come si comporterebbe il prompt modificato con domande nuove. Anche le domande e il prompt hanno gli stessi autori. Considera tutti questi numeri come un esercizio in classe, non come un benchmark.

## Esaminare a mano un errore

Un punteggio non rivela *perché* una risposta era sbagliata, quindi lo script conclude l'etichettatura con un elenco di tutte le domande che non sono state conteggiate come corrette (14 su 20 nell'esecuzione qui sopra), con la risposta grezza. Il tuo compito è leggerne alcune. Ecco un esempio esaminato passo dopo passo.

*Esecuzione di esempio del 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (esecuzione dello script, estratto: 2 delle 14 voci):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Analisi svolta di q17**

1. **Leggi la domanda.** Fa riferimento a uno specifico notebook della lezione e a una cella al suo interno. Il prompt dice che `notebook` significa «un problema o una domanda sull'esecuzione di uno specifico notebook della lezione», quindi l'etichetta di riferimento è coerente con il prompt.
2. **Leggi le altre definizioni del prompt.** `setup` significa «installazione o configurazione di software, ambienti, kernel, hardware o ambienti di lavoro cloud». Sono menzionati i *kernel*, e un kernel che continua a riavviarsi mentre carica immagini può avere un problema di memoria, che riguarda l'hardware. Il prompt suggerisce entrambe le interpretazioni.
3. **Esprimi un giudizio.** Questa è un'etichetta di riferimento **discutibile** insieme a definizioni di etichette che si sovrappongono. Non è un errore chiaro del modello: un secondo lettore potrebbe ragionevolmente scegliere `setup`.
4. **Decidi cosa fare.** Mantieni l'etichetta di riferimento così com'è. Modificare un'etichetta dopo aver visto la risposta del modello aumenterebbe il punteggio per il motivo sbagliato. Se vuoi cambiare un'etichetta o una definizione, fallo *prima* di un'esecuzione, poi valuta di nuovo tutte e 20 le domande.

**Non tutti gli errori sono come questo.** Leggi q03, «Qual è la differenza tra overfitting e underfitting?», a cui è stata assegnata la risposta `ethics`. Nessuna interpretazione di quella domanda rende `ethics` corretta la risposta, quindi si tratta di un semplice errore del modello. Classificare gli errori per tipo è più informativo del solo punteggio. E se l'etichetta di riferimento di q17 fosse `setup`, la prima esecuzione avrebbe un punteggio di 7 su 20 invece che di 6: un'etichetta discutibile può spostare il punteggio di un'intera domanda, dimostrando quanto poco si possa capire da sole 20 domande.

## Lascia che il modello chiami uno strumento

Uno **strumento** (detto anche *chiamata di funzione*) è una normale funzione Python che il modello può chiedere al tuo codice di eseguire. Il modello non esegue mai nulla da solo: scrive il nome di uno strumento e alcuni argomenti, e **spetta al tuo codice decidere** se eseguirlo. Lo strumento usato in questa lezione è `lookup_lesson(topic)`. È volutamente piccolo e sicuro: legge solo una tabella scritta all'interno di `foundry_local_labeller.py`, non apre file né usa la rete e restituisce il titolo e il percorso di una lezione oppure un `error`.

Lo scambio avviene in quattro passaggi:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Non fidarti mai degli argomenti forniti da un modello.** Arrivano come testo, che può essere vuoto, troppo lungo, del tipo sbagliato o persino non essere JSON. `run_tool_call` controlla il nome dello strumento e gli argomenti *prima che* venga eseguita la ricerca: una sola chiave, `topic`, contenente una stringa da 1 a 60 caratteri. Queste chiamate le abbiamo inventate noi (non sono output del modello):

*Esecuzione di esempio del 2026-12-11, SDK 2.4.1 (esecuzione del notebook; in questo blocco non è coinvolto alcun modello):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Ora vediamo lo scambio reale con il modello. Abbiamo *forzato* il primo passaggio con `ToolChoice.REQUIRED`, così la dimostrazione mostra sempre una chiamata allo strumento.

*Esecuzione di esempio del 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (esecuzione dello script):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Cosa osservare:

* **Lo scambio ha funzionato.** Il modello ha scritto `{"topic":"perceptron"}`, il nostro codice l'ha controllata, ha eseguito la ricerca e ha inviato il risultato al modello. Poiché abbiamo forzato il primo passaggio, questa esecuzione non ci dice se il modello avrebbe scelto autonomamente di usare lo strumento. Non l'abbiamo verificato.
* **Confronta il testo finale con il risultato dello strumento.** La prima frase corrisponde al titolo `Perceptron` e alla cartella `lessons/3-NeuralNetworks/03-Perceptron/` (il modello ha omesso il nome del file `README.md`). La seconda frase invece **non** proviene dallo strumento, che ha restituito solo un titolo e un percorso. L'ha aggiunta il modello, ma è poco significativa. Il risultato di uno strumento può supportare una parte della risposta senza supportarla tutta.
* **`True` nell'ultima riga è un controllo poco efficace.** Indica solo che la risposta menziona la cartella o il percorso della lezione. Non indica che ogni affermazione contenuta nella risposta sia supportata.

## Esercizi

Ogni esercizio usa solo il notebook, lo script e questa cartella; non serve scaricare altro.

1. **Esamina a mano un errore.** Scegli dall'elenco degli errori una domanda che *non* sia q17. Annota la domanda, l'etichetta di riferimento, la risposta grezza e il tuo giudizio: *errore del modello*, *etichetta di riferimento discutibile*, *valutatore troppo severo* oppure *prompt poco chiaro*. Se scegli «etichetta di riferimento discutibile», indica quale etichetta assegneresti e perché. Un modello di risposta:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Superare il risultato di riferimento?** Confronta il punteggio del modello con il risultato di «indovinare sempre un'unica etichetta», pari a 4 su 20. Con sole 20 domande, la differenza è abbastanza grande da essere significativa? Cosa dovresti scoprire?
3. **Cambia il prompt, poi verifica in modo equo.** Copia il prompt di sistema in un tuo file di testo, modifica la formulazione ed esegui lo script con `--system-prompt-file`. Tieni traccia di ogni formulazione che provi. Se modifichi la formulazione mentre esamini queste 20 domande, il nuovo punteggio non sarà più una stima equa. Scrivi da 5 a 10 **nuove** domande con etichette di riferimento *prima* di eseguirle e riporta entrambi i punteggi con i rispettivi denominatori.
4. **Insegna allo strumento una nuova parola.** Lo strumento non conosce ancora la parola "neuron", quindi `lookup_lesson("neuron")` restituisce un errore. In `foundry_local_labeller.py`, aggiungi `"neuron"` alle parole chiave della voce Perceptron nella `LESSONS` tabella, chiama `lookup_lesson("neuron")` e verifica che ora restituisca la lezione Perceptron. Poi esegui i test unitari da questa cartella: `python -m unittest discover -s tests`. Non richiedono né SDK né modello. Infine, cambia la parola chiave in `"Neuron"` con la maiuscola e riesegui i test. Quale test fallisce e perché fallisce anche la ricerca? (Suggerimento: prima di confrontare, la ricerca converte l'argomento in minuscolo.)

## Uso responsabile

* **Un modello con mezzo miliardo di parametri non è un buon classificatore.** Il punteggio qui sopra ne è una prova. È anche il punteggio ottenuto su 20 domande inventate, scritte dagli stessi autori del prompt: consideralo quindi un esercizio didattico, non un benchmark. Non usare un modello come questo per prendere decisioni su persone reali, compresi i messaggi di chi apprende.
* **Verifica ciò che dice il modello, anche dopo una chiamata a uno strumento.** Il testo finale in "Lascia che il modello chiami uno strumento" contiene un'affermazione che lo strumento non ha mai restituito. Confronta una risposta con il risultato dello strumento prima di ripeterla.
* **Usa dati inventati o forniti con il consenso.** Non incollare in un modello messaggi reali di chi apprende, dati personali o informazioni riservate, a meno che tu non abbia il diritto di farlo e sappia dove finisce il testo. L'esecuzione locale mantiene il *modello* sul tuo computer. La lezione indica all'SDK di non inviare dati di telemetria non essenziali, ma non abbiamo ispezionato il traffico di rete, quindi non possiamo garantire che nulla lasci il tuo computer. Il download di un modello usa la rete.
* **Proteggi gli strumenti con misure di sicurezza.** Convalida ciò che invia il modello, esponi solo ciò che serve, mantieni gli strumenti in sola lettura a meno che una persona non approvi l'azione e registra ciò che è stato eseguito. `lookup_lesson` legge una tabella fissa e nient'altro.
* **Controlla la licenza.** La lezione accetta solo modelli i cui metadati indicano `apache-2.0` o `mit`. I metadati sono dichiarazioni dell'editore: leggi la licenza di qualsiasi modello prima di basarti su di esso.
* **Dichiara cosa hai misurato.** Riporta sempre un punteggio insieme al suo denominatore, al modello, alla versione dell'SDK e al prompt, e indica se hai modificato il prompt dopo aver visto gli errori.

## Risoluzione dei problemi

Tutto ciò che segue è normale quando provi qualcosa di nuovo e non è dovuto a un errore da parte tua.

| Cosa vedi | Perché succede | Cosa fare |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Oppure pip mostra `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | La versione di Python è più recente dell'intervallo supportato dall'SDK | Crea un nuovo ambiente virtuale con Python da 3.11 a 3.14 e installa di nuovo |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | L'SDK non è presente nell'ambiente che esegue il codice. In un notebook, si tratta dell'ambiente del kernel, non di quello del terminale | Installa i requisiti in quell'ambiente e riavvia il kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | L'alias è scritto in modo errato oppure il catalogo non lo include | Esegui `--list` e copia un alias da lì. Non è stato scaricato alcun modello |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Questo è il passaggio di consenso, non un errore | Accetta con `--consent-download`, oppure leggi la riga successiva |
| `cached: False` o `downloaded=no`, ma hai già scaricato il modello | L'SDK ha cercato in una cartella diversa da quella in cui si trova il modello | Aggiungi `--cache-dir <folder with your downloaded models>` (nel notebook, imposta `CACHE_DIR`) |
| Hai modificato `CACHE_DIR` nel notebook, ma non è cambiato nulla | L'SDK è già in esecuzione in questo kernel e mantiene la prima impostazione | Riavvia il kernel ed esegui di nuovo le celle dall'inizio |
| Il primo avvio è lento oppure l'intera esecuzione dura diversi minuti | Nei nostri test, l'avvio dell'SDK ha richiesto da 20 a 36 secondi; su un computer occupato ci vuole più tempo | Attendi e chiudi i programmi che non ti servono. Nei nostri test, lo script ha usato circa 1,6 GB di memoria al picco |
| Una risposta si interrompe a metà frase e mostra `finish: length` | Il limite di token l'ha interrotta | Aumenta `max_output_tokens`, oppure accettala, come fa intenzionalmente la fase di etichettatura |
| I tuoi punteggi sono diversi dagli esempi qui riportati | Una versione diversa dell'SDK, file del modello, hardware o prompt possono produrre risposte diverse | Confronta i numeri *con i rispettivi denominatori*, e confronta i tipi di errore, non il punteggio esatto |
| Dopo aver aggiornato l'SDK autonomamente, il passaggio dello strumento risponde: "Mi dispiace, ma non posso aiutarti con questa richiesta." | È ciò che abbiamo osservato con l'SDK 2.5.0 in un piccolo test dello strumento (vedi "Perché proprio questa versione dell'SDK?") | Torna alla versione bloccata oppure riesegui il passaggio dello strumento e i test unitari prima di fidarti della nuova versione |
| Il passaggio dello strumento si interrompe con un errore che menziona `multi-call assistant turn` (lo script stampa `FAILED: FoundryLocalException: ...`) | Il modello ha richiesto due chiamate allo strumento in un'unica risposta, ma `ask_with_tool` restituisce un risultato solo per la prima chiamata e l'SDK richiede un risultato per ogni chiamata. Non lo abbiamo riscontrato nelle tre esecuzioni di questa lezione (due esecuzioni dello script e un'esecuzione del notebook) | Salta il passaggio con `--skip-tool`, oppure modifica `ask_with_tool` per rispondere a ogni chiamata: un `ToolResultItem` per ogni ID di chiamata, tutti nella stessa richiesta di follow-up |

## Differenze tra piattaforme

Secondo la documentazione Microsoft, Foundry Local supporta Windows, macOS (con chip Apple) e Linux. **Abbiamo eseguito questa lezione su un laptop Windows 11 x64, con il modello in esecuzione sulla CPU.** Il laptop dispone anche di processori grafici (GPU) e di un'unità di elaborazione neurale (NPU), che non abbiamo usato. Non l'abbiamo eseguita su macOS o Linux, quindi non possiamo dire se l'SDK bloccato si installi su quei sistemi o se nel tuo catalogo siano disponibili lo stesso alias e la stessa variante CPU. Esegui `--list` per vedere cosa offre il tuo computer. Se manca un alias, lo script si interrompe mostrando un messaggio chiaro e senza scaricare nulla.

La lezione richiede **la variante CPU** di un modello appositamente, così ogni partecipante esegue lo stesso tipo di prova. Un catalogo può offrire anche varianti GPU e NPU. Non le abbiamo testate e potrebbero essere più veloci o comportarsi diversamente. I comandi per creare e attivare un ambiente virtuale variano tra Windows e macOS o Linux (vedi Installazione), e la cartella predefinita in cui vengono scaricati i modelli dipende dal sistema: aggiungi `--cache-dir` se lo script non trova un modello che hai già scaricato.

## Cosa abbiamo testato e cosa no

| Cosa | Come | Stato |
|---|---|---|
| Calcolo del punteggio, strumento di ricerca, controlli degli argomenti, normalizzazione delle risposte, decisioni sul consenso | 62 test unitari con un modello simulato, senza SDK né modello: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Eseguito |
| Gli stessi 62 test unitari sulle altre versioni dell'intervallo | Lo stesso comando su Windows 11 x64 con Python 3.11.18, 3.12.16, 3.14.10 e 3.15.2, in ambienti senza l'SDK (i test non ne hanno bisogno) | Eseguito |
| Installazione dell'SDK su Python 3.14 | In un nuovo ambiente virtuale con Python 3.14.10, `pip install -r requirements.txt` ha installato `foundry-local-sdk` 2.4.1 e `onnxruntime` 1.31.0 ed entrambi si sono importati correttamente. Anche lì sono stati superati i 62 test. Non è stato caricato alcun modello | Eseguito (verifica rapida) |
| Completamento della chat, etichettatura delle 20 domande e ciclo completo dello strumento con il modello reale | Lo script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (due esecuzioni, una con il prompt modificato) | Eseguito |
| Il notebook | Eseguito dall'inizio alla fine una volta, in un kernel nuovo, con il modello già presente sul computer | Eseguito |
| Il ramo del consenso | Lo script su un computer in cui la cartella predefinita dell'SDK non conteneva modelli | Eseguito |
| Messaggi di salto | Un alias inesistente (Python 3.13.14) e Python 3.15.2 (un'esecuzione di prova di pip e lo script, senza l'SDK) | Eseguito |
| Il download vero e proprio | | **Non eseguito** (il modello era già presente sul computer) |
| Lo script con un modello reale su Python 3.11, 3.12 e 3.14, e l'installazione dell'SDK su 3.11 e 3.12 | | **Non eseguito** |
| macOS, Linux, varianti GPU e NPU | | **Non eseguito** |
| Qualsiasi modello diverso da `qwen2.5-0.5b`; lasciare che sia il modello a scegliere autonomamente lo strumento | | **Non eseguito** |
| Un piccolo test dello strumento con SDK 2.4.1 e 2.5.0, non incluso in questa cartella | Uno strumento meteo, poi una seconda richiesta che invia indietro il risultato: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Eseguito |
| SDK 2.5.0 con lo script originale di questa lezione | | **Non eseguito** (vedi "Perché proprio questa versione dell'SDK?") |

## Passi successivi

Se vuoi provare invece un modello ospitato, consulta l'aggiunta [Microsoft Foundry](../X3-Foundry/README.md). Questa opzione richiede un abbonamento Azure e potrebbe comportare dei costi; la lezione non ne dipende. Per vedere come un modello locale trasforma le frasi in vettori, prova l'aggiunta [embedding](../X4-Embeddings/README.md).

## File in questa cartella

| File | Descrizione |
|---|---|
| `README.md` | Questa lezione |
| `X2-FoundryLocal.ipynb` | Il notebook, con l'output di un'esecuzione reale salvato al suo interno |
| `foundry_local_labeller.py` | Il codice di supporto e lo script a riga di comando: il calcolo del punteggio, lo strumento di ricerca e l'adattatore Foundry Local |
| `support_questions.json` | Le 20 domande inventate con le relative etichette di riferimento |
| `requirements.txt` | L'SDK bloccato |
| `tests/test_scorer.py` | I test unitari offline |

## Riferimenti

* [Cos'è Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Introduzione a Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Riferimento dell'SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Riferimento della CLI di Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (lo strumento a riga di comando è in anteprima)
* [Foundry Local su GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->