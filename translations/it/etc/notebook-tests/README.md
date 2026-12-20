# Esecuzione riproducibile dei notebook

Questo strumento di esecuzione aiuta i collaboratori a mostrare quali celle dei notebook sono state effettivamente eseguite, utilizzando
quale revisione del codice sorgente e quale ambiente Python. Salva copie dei notebook eseguiti
e un rapporto JSON senza sostituire i notebook sorgente.

Un'esecuzione riuscita non dimostra la qualità del modello. Esamina gli obiettivi
di apprendimento, il metodo di valutazione e i risultati misurati, oltre al rapporto
di esecuzione. Le cartelle delle traduzioni sono sempre escluse.

## Prepara un ambiente isolato

Usa la versione di Python supportata dalla lezione che stai esaminando. Un ambiente
virtuale mantiene i relativi pacchetti separati da quelli delle altre lezioni e dal Python
di sistema. Installa prima le dipendenze compatibili con la lezione, poi gli strumenti
del runner da questa cartella.

Ad esempio, dalla radice del repository in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Per le installazioni, usa la fonte di pacchetti o il wrapper di instradamento approvato dalla tua organizzazione.
Non inserire URL di feed di pacchetti interni o credenziali nei file requirements.
Il runner non installa pacchetti né scarica il codice della PR al posto tuo.

Gli strumenti harness non includono PyTorch, TensorFlow, dataset o pesi dei modelli.
Usa un ambiente separato per ogni stack di dipendenze incompatibile. Non combinare
gli ambienti delle lezioni TensorFlow e PyTorch solo per eseguire tutte le suite con un unico
comando.

## Esegui un notebook completo

Per prima cosa esamina il codice del notebook: eseguirlo può scaricare dati, creare file nella
cartella della lezione e accedere al tuo ambiente. Il runner non è una sandbox.
Ogni notebook riceve un kernel nuovo che usa lo stesso eseguibile Python con cui viene avviato
il runner, indipendentemente dal nome del kernel salvato nel notebook.

La radice sorgente può essere questo checkout o un checkout separato dell'esatta revisione della PR
Scegli una nuova directory per le evidenze **esterna** a quel checkout:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Usa `--notebook` più di una volta per eseguire diversi notebook. In alternativa, seleziona
una suite predefinita:

| Suite | Copertura del codice sorgente | PR correlata |
|---|---|---|
| `nlp` | Sette notebook NLP con PyTorch, incluso GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER con PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introduzione a Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Embedding Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Queste suite indicano i percorsi, non implementazioni approvate o unite. Un notebook
assente dal checkout selezionato genera un errore esplicito invece di essere ignorato.
Indirizza `--root` al checkout della PR esaminata appropriata quando testi un'aggiunta.
Mantieni lo script harness su questo branch ed eseguilo sul sorgente separato:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` è un limite espresso in secondi **per cella**, inclusi addestramento/e download
dati. Un errore o un timeout fa terminare il comando con un codice diverso da zero e conserva il notebook
eseguito parzialmente. Le directory di evidenze esistenti non vengono mai sovrascritte.
Tag dei notebook come `skip-execution` o `raises-exception` non nascondono gli errori.

## Interpreta con correttezza i risultati delle esecuzioni smoke

Un'esecuzione smoke esegue solo le prime poche celle di codice non vuote. Può far emergere rapidamente un
errore di importazione o di configurazione, ma non dimostra che l'addestramento,
la valutazione o gli esercizi successivi funzionino.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Il rapporto indica `smoke_passed`, mai `passed`, anche se il notebook è più breve
del limite smoke. Un'esecuzione completa non accetta mai `--max-cells`. Nessuna delle due modalità
modifica silenziosamente i modelli, riduce le epoche o sostituisce risorse non disponibili.

## Interpreta le evidenze

Leggi il rapporto `report.json` insieme ai notebook eseguiti in `notebooks/`.
I rapporti includono la revisione Git e l'indicatore di modifiche locali, gli hash SHA-256 del codice sorgente, la versione dell'eseguibile
Python/e le versioni dei pacchetti installati, il seed richiesto e il dispositivo/oltre ai conteggi delle celle
, il tempo trascorso, la coerenza delle dipendenze e gli errori di esecuzione.

Il runner cancella gli output salvati prima dell'esecuzione, richiede che `pip check` abbia esito positivo,
usa per impostazione predefinita le impostazioni CUDA visibili per la CPU e inizializza Python e tutti i pacchetti
NumPy/e `--device auto` per mantenere la visibilità della GPU nel tuo
ambiente e `--seed` per modificare il seed iniziale. Il codice del notebook
può sovrascrivere queste impostazioni; documentane il comportamento. I soli seed casuali non
garantiscono risultati identici tra hardware, versioni dei pacchetti o dataset.

Per garantire la riproducibilità, usa un checkout pulito e conserva le specifiche
dell'ambiente compatibile insieme all'inventario delle versioni. Un indicatore di modifiche locali avverte che
il solo commit non basta a riprodurre il codice sorgente: conserva anche la patch esaminata.
Gli inventari dei pacchetti contengono i nomi/e le versioni, non gli URL di registry privati.
Gli output eseguiti e i messaggi di errore possono comunque contenere informazioni sensibili;
esamina gli artefatti prima di condividerli.

Usa questi controlli aggiuntivi per i contributi esaminati:

| Area | Evidenze da esaminare oltre alla corretta esecuzione |
|---|---|
| Dipendenze NLP | Versione di Python supportata, risoluzione pulita delle dipendenze, modelli effettivamente utilizzati e download di vettori preaddestrati eventualmente omessi. Un'esecuzione modificata o parziale non equivale a un'esecuzione completa senza modifiche. |
| DQN | Addestramento/ricompense di valutazione, numero di episodi, seed e tempo di esecuzione misurato sulla CPU. Non dedurre la convergenza dalla sola assenza di eccezioni. |
| NER | Gestione coerente dei tag BIO non validi/o orfani tra il decodificatore delle entità e la valutazione; un piccolo esempio esplicito e punteggi a livello di entità su dati di verifica. |
| Lightning | Chiamate effettive ai cicli di addestramento, convalida e test; output del logger/e dei grafici. `trainer.fit(...)` non esegue il ciclo di test. |
| Gensim | Articoli contenenti solo elementi sconosciuti, creazione di batch vuoti e embedding iniziali indipendenti per ogni confronto. |

Il runner registra ciò che è accaduto; non certifica automaticamente questi
controlli scientifici né dichiara sicure le combinazioni di pacchetti non supportate.

## Verifica l'harness

I test del runner eseguono piccoli notebook generati in repository Git temporanei.
Ulteriori test della logica delle lezioni caricano definizioni effettive dai notebook di introduzione a
PyTorch e degli algoritmi genetici, usando se necessario oggetti tensoriali simulati e leggeri.
Richiedono le dipendenze dell'harness, ma non pacchetti ML,
dataset o download di modelli.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

I test coprono la conservazione del codice sorgente, la selezione dell'interprete/e della directory di lavoro,
kernel nuovi, errori e timeout visibili nelle celle, notebook mancanti, rapporti smoke espliciti, conflitti tra dipendenze e percorsi esclusi.
I controlli delle lezioni coprono gli aggiornamenti dei gradienti dei parametri
e il backtracking del problema delle N regine, oltre/all'output dei modelli di segmentazione PyTorch. Per quest'ultimo, leggono il codice sorgente del notebook e verificano che i modelli restituiscano punteggi grezzi, come previsto dalla funzione di perdita e
dalla soglia della maschera. Non dimostrano l'esecuzione con PyTorch reale né
la convergenza dell'addestramento.
I test di regressione dell'helper NLP e del NER richiedono inoltre NumPy tra le
dipendenze della lezione, ma non PyTorch, TensorFlow, dataset o download di modelli:

Questi caricano le funzioni helper effettive e le celle di preparazione
e valutazione

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

del notebook. Oggetti simulati leggeri del framework verificano le perdite ponderate per campione, i token sconosciuti/e gli split delle frasi di verifica e le maschere di padding; l'esecuzione completa del framework
resta una fase di convalida separata.
Questi caricano le funzioni helper effettive e le celle di preparazione
e valutazione

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->