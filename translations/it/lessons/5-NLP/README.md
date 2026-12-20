# Elaborazione del linguaggio naturale

![Riepilogo delle attività di NLP in un disegno](../../../../translated_images/it/ai-nlp.b22dcb8ca4707cea.webp)

In questa sezione ci concentreremo sull'uso delle reti neurali per affrontare attività relative all' **elaborazione del linguaggio naturale (NLP)**. Esistono molti problemi di NLP che vorremmo che i computer fossero in grado di risolvere:

* **Classificazione del testo** è un tipico problema di classificazione relativo a sequenze di testo. Tra gli esempi vi sono la classificazione dei messaggi di posta elettronica come spam o non spam e la categorizzazione degli articoli in sport, economia, politica ecc. Inoltre, quando sviluppiamo chatbot, spesso dobbiamo capire cosa voleva dire un utente: in questo caso ci occupiamo della **classificazione dell'intento**. Spesso, nella classificazione dell'intento dobbiamo gestire molte categorie.
* **Analisi del sentiment** identifica il sentiment di un testo. Può essere un'attività di classificazione (per esempio, positivo o negativo) oppure un'attività di regressione (prevedendo un punteggio continuo). Nell' **analisi del sentiment basata sugli aspetti** (ABSA), attribuiamo il sentiment a diversi aspetti, per esempio: *In questo ristorante mi è piaciuta la cucina, ma l'atmosfera era pessima*.
* **Riconoscimento delle entità denominate** (NER) si riferisce al problema di estrarre determinate entità dal testo. Per esempio, potremmo dover capire che nella frase *Domani devo volare a Parigi* la parola *domani* si riferisce a una DATA e *Parigi* è una LOCALITÀ.  
* **Estrazione delle parole chiave** è simile al NER, ma dobbiamo estrarre automaticamente le parole importanti per il significato della frase, senza un preaddestramento per tipi specifici di entità.
* **Raggruppamento del testo** può essere utile quando vogliamo raggruppare frasi simili, per esempio richieste simili nelle conversazioni con il supporto tecnico.
* **Risposta alle domande** si riferisce alla capacità di un modello di rispondere a una domanda specifica. Il modello riceve come input un passaggio di testo e una domanda, e deve indicare il punto del testo in cui si trova la risposta alla domanda (o, talvolta, generare il testo della risposta).
* **Generazione di testo** è la capacità di un modello di generare nuovo testo. Può essere considerata un'attività di classificazione che prevede la lettera successiva/parola in base a un *prompt di testo*. I modelli avanzati di generazione del testo, noti come modelli linguistici di grandi dimensioni (la famiglia GPT ne è un esempio, vedi [lezione 20](./20-LangModels/README.md)), sono in grado di svolgere altre attività di NLP, come la classificazione, usando una tecnica chiamata [programmazione tramite prompt](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) oppure [progettazione dei prompt](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Riassunto del testo** è una tecnica che permette a un computer di «leggere» un testo lungo e riassumerlo in poche frasi.
* **Traduzione automatica** può essere vista come una combinazione di comprensione del testo in una lingua e generazione del testo in un'altra.

Inizialmente, la maggior parte delle attività di NLP veniva risolta con metodi tradizionali, come le grammatiche. Per esempio, nella traduzione automatica si usavano parser per trasformare la frase iniziale in un albero sintattico; poi si estraevano strutture semantiche di livello superiore per rappresentare il significato della frase e, in base a questo significato e alla grammatica della lingua di destinazione, si generava il risultato. Oggi molte attività di NLP vengono risolte in modo più efficace con le reti neurali.

> Molti metodi classici di NLP sono implementati in [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) libreria Python. È disponibile un ottimo [libro su NLTK](https://www.nltk.org/book/) che spiega come risolvere diverse attività di NLP usando NLTK.

Nel nostro corso ci concentreremo soprattutto sull'uso delle reti neurali per l'NLP e useremo NLTK quando necessario.

Abbiamo già imparato a usare le reti neurali per gestire dati tabellari e immagini. La differenza principale tra questi tipi di dati e il testo è che il testo è una sequenza di lunghezza variabile, mentre nel caso delle immagini la dimensione dell'input è nota in anticipo. Le reti convoluzionali possono estrarre schemi dai dati di input, ma gli schemi nel testo sono più complessi. Per esempio, la negazione può essere separata dal soggetto da un numero arbitrario di parole (per esempio *Non mi piacciono le arance*, rispetto a *Non mi piacciono quelle grandi arance colorate e saporite*), e dovrebbe comunque essere interpretata come un unico schema. Per gestire il linguaggio, quindi, dobbiamo introdurre nuovi tipi di reti neurali, come le *reti ricorrenti* e i *transformer*.

## Installare le librerie

I requisiti di PyTorch (`requirements-pytorch.txt`) e quelli di TensorFlow (`requirements-tf.txt`) sono stati aggiornati per i notebook attuali. In particolare:

* I notebook PyTorch non usano più `torchtext`, il cui [sviluppo è stato interrotto](https://docs.pytorch.org/text/stable/). Caricano i dati e creano i vocabolari con il piccolo `nlpdata.py` helper presente nella cartella di ogni lezione; i vettori GloVe nel notebook sugli embedding provengono da `gensim.downloader`.
* I notebook TensorFlow usano Keras 3 con le versioni specificate in [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Il file non elenca Hugging Face Transformers: [Transformers v5 rimuove il backend TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), quindi il notebook sui transformer di TensorFlow crea un proprio blocco transformer e non esegue il fine-tuning dei modelli BERT di Hugging Face; per farlo, usa il notebook PyTorch.
* `tensorflow_text` non ha pacchetti Windows e viene quindi installato solo su Linux e macOS. Nessuno dei notebook TensorFlow ne ha bisogno.
* `tensorflow-datasets` importa `importlib_resources` ma la dichiara solo per Python precedente alla versione 3.9, quindi è elencata sia in questo file sia nei requisiti del corso. Inoltre, fissano PyArrow 25.0.0 per mantenere la compatibilità con l'ambiente del corso che usa NumPy 1.26. I requisiti principali ora usano la stessa famiglia TensorFlow 2.21; gli ambienti più vecchi con TensorFlow 2.17 possono avere un conflitto con protobuf (vedi [troubleshoot.md](../../troubleshoot.md)).
* Il notebook TensorFlow per il riconoscimento delle entità denominate richiede il `ner_dataset.csv` file da [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), che devi scaricare nella cartella del notebook.

Usa un ambiente isolato e controlla le dipendenze del notebook scelto. I due framework hanno requisiti separati.

**ESECUZIONE COMPLETA:** I requisiti TensorFlow attuali sono stati installati insieme ai requisiti del corso e di Binder in Docker Linux con Python 3.11.18 e 3.12.16, NumPy 1.26.4 e SciPy 1.13.1. Dalla cartella principale del repository, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` ha superato tutti gli otto controlli offline, compresi la preparazione del dataset, la tokenizzazione, l'addestramento e il salvataggio del modello.

**ESECUZIONE DI PROVA:** Versioni precedenti di questi requisiti sono state installate con Python 3.13; i sei notebook TensorFlow Datasets e i sette notebook PyTorch sono stati eseguiti fino alle prime sei celle di codice.

**NON ESEGUITO:** I notebook NLP non sono stati rieseguiti integralmente con lo stack aggiornato. Alcuni scaricano dataset o modelli preaddestrati (il notebook sugli embedding scarica circa 1,7 GB), e potrebbero essere necessari molto spazio su disco e l'accesso alla rete.

> Puoi provare l'NLP con TensorFlow su [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Note sul codice helper PyTorch

Gli helper PyTorch riservano l'indice 0 al padding e l'indice 1 alle parole sconosciute nel vocabolario del dataset. Quando usi un vocabolario esterno senza `<unk>`specificare un `unk` indice per `encode` e assicurati che il modello abbia una riga di embedding corrispondente. La perdita per epoca riportata è la media delle perdite scalari dei batch ponderata per il numero di campioni; le perdite con riduzione a somma vengono divise per il numero di esempi.

## Avviso GPU

In questa sezione, in alcuni esempi addestreremo modelli piuttosto grandi.
* **Usa un computer con GPU**: È consigliabile eseguire i notebook su un computer dotato di GPU per ridurre i tempi di attesa quando si lavora con modelli grandi.
* **Limiti della memoria GPU**: L'esecuzione su una GPU può causare l'esaurimento della memoria GPU, soprattutto durante l'addestramento di modelli grandi.
* **Consumo della memoria GPU**: La quantità di memoria GPU consumata durante l'addestramento dipende da vari fattori, tra cui la dimensione del minibatch.
* **Riduci al minimo la dimensione del minibatch**: Se riscontri problemi di memoria GPU, valuta la possibilità di ridurre la dimensione del minibatch nel codice.
* **Rilascio della memoria GPU in TensorFlow**: Le versioni meno recenti di TensorFlow potrebbero non rilasciare correttamente la memoria GPU quando si addestrano più modelli nello stesso kernel Python. Per gestire in modo efficace l'uso della memoria GPU, puoi configurare TensorFlow in modo che la allochi solo quando necessario.
* **Inclusione del codice**: Per fare in modo che TensorFlow aumenti l'allocazione della memoria GPU solo quando necessario, includi il seguente codice nei tuoi notebook:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Se ti interessa conoscere l'NLP da una prospettiva di machine learning classico, visita [questa serie di lezioni](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## In questa sezione
In questa sezione impareremo a:

* [Rappresentare il testo come tensori](13-TextRep/README.md)
* [Embedding di parole](14-Embeddings/README.md)
* [Modellazione del linguaggio](15-LanguageModeling/README.md)
* [Reti neurali ricorrenti](16-RNN/README.md)
* [Reti generative](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [Riconoscimento delle entità denominate](19-NER/README.md)
* [Modelli linguistici di grandi dimensioni preaddestrati](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->