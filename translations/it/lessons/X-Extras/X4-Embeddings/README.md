# Confronta gli embedding con un modello locale

Benvenuto! Questo contenuto extra facoltativo accompagna [lezione 14, Embedding](../../5-NLP/14-Embeddings/README.md). Ti permette di provare un **modello di embedding** (un modello che trasforma una frase in un elenco di numeri) sul tuo computer, usando Foundry Local. Il percorso richiesto non necessita di account, chiave o pagamento, e il modello non viene scaricato finché non dai il tuo consenso.

Confronterai due modi per misurare quanto si assomigliano due frasi. Il primo è un semplice **modello a sacco di parole** che conta solo le parole condivise. Il secondo è un vero modello di embedding. Entrambi vengono valutati sulle stesse 20 domande inventate di supporto al corso, così potrai vedere di persona dove ciascuno fallisce.

Nessuna delle altre lezioni dipende da questa, quindi puoi saltarla e tornare quando vuoi.

## Cosa imparerai

* Come trasformare il testo in vettori con un modello di embedding locale e com'è fatto un vettore di 1024 numeri
* Come misurare la somiglianza di due testi con la **similarità coseno**
* Come creare una base di confronto con il modello a sacco di parole in poche righe di Python, per poter confrontare il modello di embedding
* Come valutare un metodo con la tecnica del **vicino più prossimo, leave-one-out**, e perché un punteggio ha bisogno del suo *denominatore* («15 su 20», non una semplice percentuale)
* Come esaminare manualmente una risposta errata e decidere chi ha commesso l'errore: il metodo, l'etichetta o i dati

## Qualche parola

| Parola | Cosa significa qui |
|---|---|
| embedding | un elenco di numeri che rappresenta il significato di un testo, prodotto da un modello |
| vettore | un qualsiasi elenco di numeri; qui, 1024 numeri per l'embedding e 232 conteggi di parole per il sacco di parole |
| similarità coseno | un numero da -1 a 1 che indica quanto due vettori puntano nella stessa direzione; più è alto, più sono simili |
| sacco di parole | contare la frequenza di ciascuna parola ignorando l'ordine |
| vicino più prossimo | l'elemento più simile *altro* elemento |
| leave-one-out | ogni domanda viene confrontata con le altre 19, mai con se stessa |
| etichetta corretta | la risposta che abbiamo deciso essere giusta prima che qualsiasi metodo esaminasse la domanda |
| denominatore | il totale su cui si calcola un punteggio: in «15 su 20» il denominatore è 20 |
| alias | il nome breve di un modello nel catalogo Foundry Local |

## Prima di iniziare

| Cosa serve | Dettagli |
|---|---|
| Python | dalla versione 3.11 alla 3.14, l'intervallo dichiarato dall'SDK fissato |
| Spazio su disco | circa 300 MB per i pacchetti Python, più 495 MB per scaricare il modello (nella nostra esecuzione occupava 511 MB su disco) |
| Memoria | nella nostra esecuzione lo script ha usato circa 1,6 GB al picco (1556 MB) |
| Tempo | considera qualche minuto. Nelle nostre esecuzioni, l'embedding delle 36 frasi sulla CPU ha richiesto da 32 a 53 secondi, e l'intero script da 37 a 58 secondi con il modello già scaricato |
| Account, chiave o pagamento | nessuno |
| Testato su | un portatile Windows 11 x64, con il modello in esecuzione sulla CPU (vedi Differenze tra piattaforme) |

Se non hai ancora configurato Python per il corso, inizia da [Come eseguire il codice](../../0-course-setup/how-to-run.md).

## Installazione

Apri un terminale in questa cartella (`lessons/X-Extras/X4-Embeddings`) e crea un **ambiente virtuale**, una cartella privata di pacchetti.

Su Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Su macOS o Linux (abbiamo testato solo i comandi Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` contiene una riga: `foundry-local-sdk==2.4.1; python_version < "3.15"`. La `==` fissa intenzionalmente una versione: è quella che abbiamo testato, e [lezione X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) spiega perché una versione più recente non è automaticamente migliore. Non abbiamo provato questo laboratorio con SDK 2.5.0. Il marcatore `python_version < "3.15"` impedisce a pip di procedere con una versione di Python non supportata dall'SDK, e lo script si interrompe con un messaggio chiaro. Il pacchetto è `foundry-local-sdk`; un pacchetto chiamato `foundry-local` è una cosa diversa.

## Prima di scaricare

Un modello è un file grande, quindi questo laboratorio non lo scarica mai a tua insaputa. Per prima cosa, controlla cosa offre il tuo catalogo (questo non scarica nulla):

```powershell
python 01_compare_embeddings.py --list
```

*Esempio di esecuzione del 2026-12-12, portatile Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Usa quello più piccolo. Il modello 8b è più di dieci volte più grande e non lo abbiamo eseguito. Non c'è un alias predefinito di proposito: scegli tu il modello.

Poi esegui lo script con l'alias. Se il modello manca e non hai dato il consenso, stampa le informazioni, comunica che non è stato scaricato nulla e si interrompe con codice di uscita 2:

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

Per dare il consenso, aggiungi il flag. Il download avviene una sola volta:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Una nota sul controllo dei modelli del corso

Il corso include un [controllo preliminare del modello](../../../etc/model-preflight/README.md) che verifica un modello prima che venga usato in una lezione. Per `qwen3-embedding-0.6b` ha accettato le informazioni del catalogo (una variante per CPU, 495 MB, `apache-2.0`, una fonte pubblica), ma i suoi test in tempo reale sanno verificare solo un modello di chat o un modello che usa strumenti. Non ha potuto verificare un modello di embedding e non scarica mai nulla. Quindi, per questo laboratorio, il controllo in tempo reale è il laboratorio stesso: questo script rifiuta un modello la cui attività non è `embeddings` o la cui licenza non è `apache-2.0` o `mit`, e lo abbiamo eseguito una volta con il modello reale (vedi Cosa abbiamo testato).

## Passaggio 1: fai prima una previsione

Apri `support_questions.json`. Contiene 20 domande inventate, ciascuna con un'etichetta corretta: `setup`, `notebook`, `concept`, `ethics` oppure `other`. Per esempio, «Qual è la differenza tra overfitting e underfitting?» è `concept`.

Prima di eseguire qualsiasi cosa, scrivi la tua stima: su 20, quante domande avranno un vicino più prossimo con la stessa *etichetta* per il sacco di parole e per il modello di embedding? Poi esegui il laboratorio e confronta i risultati.

## Passaggio 2: eseguilo

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Lo script esegue cinque operazioni, nell'ordine seguente:

1. stampa le informazioni del modello e le verifica;
2. crea gli embedding delle 20 domande e delle 16 frasi di `pairs.json` in un'unica richiesta e stampa la forma e il tempo impiegato;
3. crea un vettore con il sacco di parole per gli stessi testi (un vocabolario di 232 parole);
4. per ogni domanda, trova la domanda *altra* più simile con ciascun metodo e verifica le etichette corrette;
5. stampa il punteggio di ciascun metodo, la tabella delle coppie e le domande da esaminare.

Opzioni utili: `--limit 10` usa solo le prime 10 domande (il punteggio sarà quindi su 10), e `--results-json out.json` salva i punteggi e i tempi, senza i vettori.

*Esempio di esecuzione (estratto), portatile Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

In quattro esecuzioni sullo stesso computer, entrambi i punteggi sono rimasti uguali (7 su 20 e 15 su 20); sono cambiati solo i tempi. Questo è **un** piccolo esperimento: vedi Limiti onesti.

## Passaggio 3: stesso significato o stesse parole?

`pairs.json` contiene 8 coppie di frasi inventate. Quattro condividono il significato ma hanno poche parole in comune (`same_meaning`), e quattro condividono parole ma non il significato (`shared_words`). Lo script stampa la similarità coseno di ciascuna coppia per entrambi i metodi:

| Coppia | Tipo | Sacco di parole | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Per le quattro coppie dal `same_meaning` significato condiviso, l'embedding ha dato ogni volta un valore più alto del sacco di parole. Per p05 e p06 il sacco di parole ha dato un valore più alto, benché i significati siano diversi. Esamina attentamente p07 e p08: l'embedding ha assegnato a p07 il punteggio 0.964, un valore alto per una coppia che abbiamo etichettato come *non* condividente lo stesso significato. È un risultato da esaminare, non da nascondere: apri `pairs.json` e decidi se la colpa è della coppia, della nostra etichetta o del modello. Nota anche che i valori coseno di modelli diversi usano scale diverse, quindi 0.6 con un modello non equivale a 0.6 con un altro.

## Passaggio 4: esamina manualmente un errore

Nella nostra esecuzione, il metodo di embedding ha commesso 5 errori: q03↔q04, q06, q08 e q10. Per esempio, q03 («Qual è la differenza tra overfitting e underfitting?», etichetta corretta `concept`) aveva q04 («In che modo un set di addestramento che rappresenta in modo insufficiente alcuni gruppi può portare a risultati ingiusti?», etichetta corretta `ethics`) come vicino più prossimo, con una similarità coseno di 0.581, e q04 rimandava a q03. Entrambe le domande riguardano il modo in cui un modello apprende dai dati, quindi un lettore potrebbe discutere le etichette.

Scegli un tuo errore e poniti tre domande: è il *modello* a sbagliare, è discutibile l' *etichetta* oppure sono i *dati* troppo pochi perché il metodo trovi un vicino migliore? Scrivi una frase per ciascuna domanda. Solo la prima è un errore del modello.

## Come leggere l'output

* **Un punteggio è un conteggio su un denominatore.** «15 su 20» significa che 15 delle 20 domande avevano un vicino più prossimo con la stessa etichetta.
* **Ogni `ERR` riga** mostra la domanda, il suo vicino più prossimo e la similarità coseno. Controlla l'etichetta corretta del vicino.
* **Lo script termina intenzionalmente con un avviso:** è una singola esecuzione su un set minuscolo e non dimostra quale metodo sia migliore.

## Esercizi

1. **Modifica il vocabolario.** In `embedding_tools.py`, trova `tokenize` e fai in modo che elimini le parole `the`, `a`, `is`, `how` e `i`. Esegui i test offline e poi il laboratorio. Il punteggio del sacco di parole è cambiato? Riportalo insieme al suo denominatore.
2. **Scrivi una nuova coppia.** Aggiungi una nona coppia a `pairs.json` che pensi possa trarre in inganno il sacco di parole ma non l'embedding. Esegui il laboratorio. La tua previsione era giusta?
3. **Modifica l'etichetta.** Copia `support_questions.json` in un nuovo file, modifica un'etichetta corretta che ritieni discutibile ed esegui con `--questions your-file.json`. Come è cambiato il punteggio e cosa ti dice questo su un punteggio basato su 20 elementi?
4. **Usa `--limit`.** Esegui con `--limit 10`. Perché un punteggio su 10 non è confrontabile con un punteggio su 20?
5. **Prova l'altro modello.** Se hai 5773 MB di spazio su disco, esegui `--list` e poi l'alias 8b con `--consent-download`. Confronta i *tipi* di errori. Non confrontare mai un vettore di un modello con un vettore di un altro.

## Limiti onesti

* **20 domande sono decisamente troppo poche per un benchmark.** Una risposta corretta in più o in meno sposta il punteggio di 5 punti percentuali. Le domande sono state scritte dagli stessi autori delle etichette.
* **Una singola esecuzione non dimostra quale metodo sia migliore.** Il risultato vale per questo modello, questi dati e questo computer.
* **Il sacco di parole qui è la base di confronto più semplice possibile.** Una base di confronto migliore (per esempio, una che assegni più peso alle parole rare) potrebbe fare meglio, ma non ne abbiamo testata una.
* **I vettori di modelli diversi non sono confrontabili** tra loro, perché i numeri hanno significati diversi.
* **Solo dati inventati.** Non incollare in un modello messaggi di studenti reali o informazioni riservate, a meno che tu non abbia l'autorizzazione. I prompt restano sul tuo computer, perché lo script non usa la rete per generare gli embedding del testo. Il download del modello usa la rete e l'SDK potrebbe comunque connettersi alla rete per i propri componenti. Non abbiamo esaminato il traffico di rete.
* **Verifica la licenza.** Il laboratorio accetta solo modelli i cui metadati indicano `apache-2.0` oppure `mit`. I metadati riportano quanto dichiarato dal publisher.

## Costi e sicurezza

| Voce | Cosa aspettarsi |
|---|---|
| Costo | nessuno. Nessun account, nessuna chiave, nessun servizio ospitato |
| Download | una volta, circa 495 MB per `qwen3-embedding-0.6b` (circa 511 MB su disco nella nostra esecuzione) |
| Memoria | circa 1,6 GB al picco nella nostra esecuzione |
| Tempo CPU | da 32 a 53 secondi per generare gli embedding di 36 frasi nelle nostre quattro esecuzioni |
| Posizione del modello | in una cartella di cache che prende il nome dal laboratorio: `.ai-for-beginners-x4` nella cartella utente, se non specifichi `--cache-dir` |
| Come eliminarlo | chiudi tutti i programmi che lo usano, poi elimina quella cartella. Su Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Su macOS o Linux: `rm -rf ~/.ai-for-beginners-x4`. Controlla prima il percorso, perché l'eliminazione non può essere annullata |

## Risoluzione dei problemi

| Cosa vedi | Perché succede | Cosa fare |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Oppure pip mostra `Ignoring foundry-local-sdk: markers ...` | La tua versione di Python è più recente di quelle supportate dall'SDK | Crea un ambiente virtuale con Python dalla versione 3.11 alla 3.14 e installa di nuovo |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | L'SDK non è installato nell'ambiente che esegue lo script | Installa i requisiti in quell'ambiente |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | L'alias è scritto in modo errato oppure il catalogo non lo include | Esegui `--list` e copia un alias dall'elenco. Non è stato scaricato nulla |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Questo è il passaggio per il consenso, non un errore | Accetta con `--consent-download` |
| `cached: False` anche se hai già scaricato il modello | L'SDK ha cercato in una cartella diversa | Aggiungi `--cache-dir <folder with your downloaded models>` |
| L'esecuzione dura un minuto o più | L'elaborazione degli embedding sulla CPU è lenta, e un computer impegnato è ancora più lento | Attendi e chiudi i programmi che non ti servono |
| I tuoi punteggi differiscono dagli esempi | Un'altra versione dell'SDK, file del modello o hardware | Confronta i numeri *con i relativi denominatori* e i tipi di errori |

## Differenze tra piattaforme

Foundry Local è supportato su Windows, macOS (con chip Apple) e Linux, secondo la documentazione Microsoft. **Abbiamo eseguito questo laboratorio su un portatile Windows 11 x64, con il modello sulla CPU.** Non l'abbiamo eseguito su macOS o Linux e non abbiamo usato varianti per GPU o NPU. Il laboratorio richiede intenzionalmente la variante per CPU, così che tutti gli studenti ottengano lo stesso tipo di esecuzione.

La pagina di Microsoft Learn «Generare embedding di testo con Foundry Local» mostra un modo più recente per leggere un embedding (una `embedding.dimensions` proprietà). Questa proprietà non è presente nell'SDK bloccato alla versione 2.4.1, quindi in questo laboratorio i numeri grezzi vengono decodificati direttamente, in `01_compare_embeddings.py`. Se passi a una versione più recente dell'SDK, esegui di nuovo i test offline e il laboratorio.

## Cosa abbiamo testato e cosa no

| Cosa | Come | Stato |
|---|---|---|
| Matematica, sacco di parole, vicino più prossimo, punteggio, formattazione, adattatore SDK con un SDK fittizio, flusso di consenso, documenti | I test offline, senza SDK né modello: `python -W error -m unittest discover -s tests`, su Windows 11 x64 | Eseguiti: 70 test superati con Python 3.11.18, 3.12.16, 3.13.14 e 3.14.10 |
| Il modello reale | Lo script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: quattro esecuzioni, la prima con il download | Eseguito |
| `--list`, l'alias sconosciuto e il ramo del consenso (cartella di cache vuota, nessun download) | Python 3.13.14 | Eseguito |
| Il modello 8b | | **Non eseguito** |
| macOS, Linux, GPU e NPU | | **Non eseguito** |
| SDK 2.5.0 | | **Non eseguito** |
| I comandi bash in questo README | | **Non eseguiti** |
| I controlli preliminari del corso su questo modello | I controlli del catalogo sono stati superati; i controlli in tempo reale non si applicano a un modello di embedding (vedi la nota sopra) | Eseguito in parte |

## Esegui i test offline

```powershell
python -W error -m unittest discover -s tests
```

Non richiedono né SDK né modello e durano meno di un secondo.

## Prossimi passi

Se vuoi provare invece un modello ospitato, consulta [l'approfondimento su Microsoft Foundry](../X3-Foundry/README.md). Questa opzione richiede una sottoscrizione Azure e potrebbe comportare dei costi, ma questo laboratorio non ne dipende. Per eseguire localmente un piccolo modello di chat, consulta [l'approfondimento su Foundry Local](../X2-FoundryLocal/README.md).

## File in questa cartella

| File | Descrizione |
|---|---|
| `README.md` | Questo laboratorio |
| `01_compare_embeddings.py` | Lo script a riga di comando e l'adattatore Foundry Local |
| `embedding_tools.py` | Il codice di supporto: coseno, sacco di parole, vicino più prossimo, punteggio, formattazione |
| `support_questions.json` | Le 20 domande inventate con le relative etichette corrette (lo stesso file usato in X2) |
| `pairs.json` | Le 8 coppie di frasi inventate |
| `requirements.txt` | L'SDK con versione bloccata |
| `tests/test_tools.py` | Test offline del codice di supporto e dei dati |
| `tests/test_lab.py` | Test offline dello script con un SDK fittizio |
| `tests/test_docs.py` | Test offline che mantengono README e codice sincronizzati |

## Riferimenti

* [Generare embedding di testo con Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Che cos'è Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Riferimento dell'SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lezione 14: Embedding](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->