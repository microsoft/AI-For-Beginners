# Guida alla risoluzione dei problemi di AI-For-Beginners

Questa guida ti aiuta a risolvere i problemi più comuni che si verificano durante l'utilizzo o la collaborazione al [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repository. Per ogni problema sono descritti il contesto, i sintomi, le spiegazioni e le soluzioni dettagliate.

---

## Indice

- [Problemi generali](#general-issues)
- [Problemi di installazione](#installation-issues)
- [Problemi di configurazione](#configuration-issues)
- [Esecuzione dei notebook](#running-notebooks)
- [Problemi di prestazioni](#performance-problems)
- [Problemi con il sito web del libro di testo](#textbook-website-problems)
- [Problemi relativi ai contributi](#contributing-issues)
- [FAQ](#faq)
- [Ottenere assistenza](#getting-help)

---

## Problemi generali

### 1. Il repository non viene clonato correttamente

**Contesto:** La clonazione consente di copiare il repository sul proprio computer.

**Sintomi:**
- Errore: `fatal: repository not found`
- Errore: `Permission denied (publickey)`

**Possibili cause:**
- URL del repository errato
- Autorizzazioni insufficienti
- Chiavi SSH non configurate

**Soluzioni:**
1. **Verifica l'URL del repository.**  
   Usa l'URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Passa a HTTPS se SSH non funziona.**  
   Se visualizzi `Permission denied (publickey)`, usa invece il link HTTPS qui sopra, anziché SSH.
3. **Configura le chiavi SSH (facoltativo).**  
   Se vuoi usare SSH, segui [la guida SSH di GitHub](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Problemi di installazione

### 2. Problemi con l'ambiente Python

**Contesto:** Il repository si basa su Python e su diverse librerie.

**Sintomi:**
- Errore: `ModuleNotFoundError: No module named '<package>'`
- Errori di importazione durante l'esecuzione di script o notebook

**Possibili cause:**
- Dipendenze non installate
- Versione di Python errata

**Soluzioni:**
1. **Configura un ambiente virtuale.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Installa le dipendenze.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Verifica la versione di Python.**  
   Usa Python 3.11 o 3.12. Keras 3.15 e Transformers 5.27 richiedono Python 3.11 o versioni successive. Le versioni fissate dal corso per NumPy 1.26, SciPy 1.13 e pandas 2.2.2 non forniscono pacchetti già pronti per Python 3.13 o versioni successive, anche se le versioni più recenti di TensorFlow le supportano.
   ```bash
   python --version
   ```

### 3. Jupyter non è installato

**Contesto:** I notebook sono una risorsa fondamentale per l'apprendimento.

**Sintomi:**
- Errore: `jupyter: command not found`
- I notebook non si avviano

**Possibili cause:**
- Jupyter non è installato

**Soluzioni:**
1. **Installa Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   oppure, se usi Anaconda:
   ```bash
   conda install notebook
   ```
2. **Avvia Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Conflitti tra versioni delle dipendenze

**Contesto:** I progetti possono smettere di funzionare se le versioni dei pacchetti non sono compatibili.

**Sintomi:**
- Errori o avvisi relativi a versioni incompatibili

**Possibili cause:**
- Pacchetti Python obsoleti o in conflitto

**Soluzioni:**
1. **Installa in un ambiente pulito.**  
   Elimina il vecchio venv/l'ambiente conda e creane uno nuovo.
2. **Usa le versioni esatte.**  
   Esegui sempre:
   ```bash
   pip install -r requirements.txt
   ```
   Se non funziona, installa manualmente i pacchetti mancanti come descritto nel README.
3. **`No module named 'importlib_resources'` quando un notebook richiama `tfds.load`.**
   `tensorflow-datasets` importa questo pacchetto, ma lo dichiara solo per Python precedente alla versione 3.9. I requisiti aggiornati del corso e di NLP per TensorFlow lo includono entrambi. Reinstalla tali requisiti oppure esegui:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` quando importi `tensorflow_datasets`.**
   Gli ambienti del corso meno recenti usavano TensorFlow 2.17, che manteneva protobuf a una versione inferiore alla 5, in conflitto con i metadati più recenti di TensorFlow Datasets. Crea un nuovo ambiente con il `requirements.txt`, invece di aggiornare solo protobuf. TensorFlow ora rimane alla versione 2.21 per essere compatibile con la versione di Binder `tensorflow-text==2.21.1`; anche i requisiti separati di NLP mantengono `tf-keras` alla versione 2.21. Non aggiornare uno di questi alla versione 2.22 separatamente.
5. **`ValueError: NoneType copy mode not allowed` quando salvi un modello Keras.**
   Keras 3.16 passa `copy=None` a NumPy quando salva i pesi, ma NumPy 1.26, richiesto dal corso, non supporta quel valore dell'argomento. I requisiti fissano Keras 3.15, che salva e ricarica i modelli con NumPy 1.26. Reinstalla i requisiti aggiornati invece di modificare NumPy in un ambiente del corso esistente.

---

## Problemi di configurazione

### 5. Variabili d'ambiente non impostate

**Contesto:** Alcuni moduli potrebbero richiedere chiavi, token o impostazioni di configurazione.

**Sintomi:**
- Errore: `KeyError` o avvisi relativi a impostazioni di configurazione mancanti

**Possibili cause:**
- Variabili d'ambiente richieste non impostate

**Soluzioni:**
1. **Verifica la presenza di `.env.example` o file simili.**
2. **Crea un file `.env` e inserisci i valori richiesti.**
3. **Ricarica il terminale o l'IDE dopo aver impostato le variabili d'ambiente.**

---

## Esecuzione dei notebook

### 6. Il notebook non si apre o non viene eseguito

**Contesto:** I notebook Jupyter richiedono una configurazione corretta.

**Sintomi:**
- Il notebook non si avvia
- Il browser non si apre automaticamente

**Possibili cause:**
- Jupyter non è installato
- Problemi di configurazione del browser

**Soluzioni:**
1. **Installa Jupyter (vedi la sezione Problemi di installazione qui sopra).**
2. **Apri i notebook manualmente.**
   - Copia l'URL dal terminale (ad es., `http://localhost:8888/?token=...`) e incollalo nel browser.

### 7. Il kernel si arresta o si blocca

**Contesto:** I kernel dei notebook possono arrestarsi a causa di limiti delle risorse o errori nel codice.

**Sintomi:**
- Il kernel termina o si riavvia ripetutamente
- Errori di memoria insufficiente

**Possibili cause:**
- Dataset di grandi dimensioni
- Codice o pacchetti incompatibili

**Soluzioni:**
1. **Riavvia il kernel.**  
   Usa il pulsante "Restart Kernel" in Jupyter.
2. **Controlla l'utilizzo della memoria.**  
   Chiudi le applicazioni inutilizzate.
3. **Esegui i notebook su piattaforme cloud.**  
   Usa [Google Colab](https://colab.research.google.com/) oppure i [notebook di Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problemi di prestazioni

### 8. I notebook sono lenti

**Contesto:** Alcune attività di IA richiedono molta memoria e potenza di calcolo.

**Sintomi:**
- Esecuzione lenta
- La ventola del laptop gira rumorosamente

**Possibili cause:**
- Dataset o modelli di grandi dimensioni
- Risorse di sistema limitate

**Soluzioni:**
1. **Usa una piattaforma cloud.**
   - Carica il notebook su Colab oppure eseguilo nei notebook di Azure Machine Learning.
2. **Riduci le dimensioni del dataset.**
   - Per esercitarti, usa dati di esempio.
3. **Chiudi i programmi non necessari.**
   - Libera la memoria RAM del sistema.

### 9. Un notebook TensorFlow sembra bloccato durante una convoluzione

**Contesto:** TensorFlow può usare la libreria oneDNN di Intel per velocizzare alcune operazioni sulla CPU. È attivata per impostazione predefinita e TensorFlow stampa una riga che inizia con `oneDNN custom operations are on` all'avvio.

**Sintomi:**
- Una cella che esegue una rete convoluzionale sulla CPU, ad esempio la prima predizione di VGG16 nel `AdversarialCat_TF` notebook della lezione sul transfer learning, impiega molti minuti mentre uno o due core della CPU sono occupati
- La stessa cella termina in pochi secondi su un altro computer

**Possibili cause:**
- Sul computer Windows in cui abbiamo effettuato questa misurazione, TensorFlow 2.22.0 ha impiegato 281 secondi per la prima predizione di VGG16 con l'impostazione predefinita e 0,5 secondi con oneDNN disattivato. Non sappiamo quali processori e versioni di TensorFlow siano interessati: considera quindi questa un'opzione da provare, non una regola.
- Un primo import lento o un modello ancora in fase di download. È un problema diverso: prima attendi il completamento del download.

**Soluzioni:**
1. **Interrompi il notebook e riavvia il kernel.**
2. **Disattiva oneDNN prima di importare TensorFlow.** Inserisci queste righe nella prima cella, prima del primo `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Se TensorFlow è già stato importato in questo kernel, riavvialo prima, perché l'impostazione viene letta una sola volta.
3. **Non modificare nulla se i notebook funzionano a velocità normale.** Le due impostazioni eseguono i calcoli in un ordine diverso, quindi i valori visualizzati potrebbero differire leggermente.

---

## Problemi con il sito web del libro di testo

### 10. Il capitolo non si carica

**Contesto:** Il libro di testo online mostra lezioni e capitoli.

**Sintomi:**
- Un capitolo (ad es., Transformers/BERT) è mancante o non si apre

**Problema noto:**  
- [Problema #303](https://github.com/microsoft/AI-For-Beginners/issues/303): «18 Transformers. BERT. non può essere aperto sul sito web del libro di testo». Causato da un errore nel nome del file (`READMEtransformers.md` anziché `README.md`).

**Soluzioni:**
1. **Verifica la presenza di errori nella rinomina dei file.**  
   Se collabori al progetto, assicurati che i file dei capitoli siano denominati `README.md`.
2. **Segnala i file mancanti.**  
   Apri una segnalazione su GitHub indicando il nome del capitolo e i dettagli dell'errore.

---

## Problemi relativi ai contributi

### 11. La PR non viene accettata o le build non vanno a buon fine

**Contesto:** I contributi devono superare i test e rispettare le linee guida.

**Sintomi:**
- Pull request rifiutata
- Errori della pipeline/CI/CD

**Possibili cause:**
- Test non superati
- Standard di codifica non rispettati

**Soluzioni:**
1. **Leggi le linee guida per i contributi.**
   - Segui le indicazioni del repository in [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Esegui i test localmente prima di inviare le modifiche.**
3. **Verifica le regole di linting o i requisiti di formattazione.**

---

## FAQ

### Dove posso trovare assistenza per moduli specifici?
- Di solito ogni modulo ha un proprio README. Inizia da lì per trovare suggerimenti su configurazione e utilizzo.

### Come posso segnalare un bug o richiedere una funzionalità?
- [Apri una segnalazione su GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) con una descrizione chiara e i passaggi per riprodurre il problema.

### Posso chiedere assistenza se il mio problema non è nell'elenco?
- Sì! Cerca prima tra le segnalazioni esistenti; se non trovi il tuo problema, creane una nuova.

---

## Ottenere assistenza

- **Consulta le segnalazioni:** [Segnalazioni di GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Fai domande:** Usa GitHub Discussions o apri una segnalazione.
- **Community:** Consulta i link del repository per le opzioni di chat/e forum.

---

_Ultimo aggiornamento: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->