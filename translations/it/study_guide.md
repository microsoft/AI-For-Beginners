# Guida allo studio

Questa guida ti aiuta a pianificare il percorso nel corso AI for Beginners. Mostra da dove iniziare, cosa fare in ogni lezione, quanto tempo prevedere e come capire quando sei pronto per la fase successiva. Non sostituisce le lezioni. Le pagine delle lezioni e i notebook restano le fonti di riferimento.

Verifica dei link: i link in questa guida sono stati controllati l'11 dicembre 2026.

Pagine correlate: il [README del corso](./README.md), la [guida alla risoluzione dei problemi](./troubleshoot.md)e la [guida alla configurazione](./lessons/0-course-setup/setup.md).

## Indice

- [Scegli il tuo percorso](#choose-your-path)
- [Prima di iniziare](#before-you-begin)
- [Percorso di apprendimento](#learning-path)
- [Consigli di studio](#study-tips)
- [Continua a imparare](#keep-learning)
- [Problemi comuni](#common-problems)

## Scegli il tuo percorso

Scegli la riga che ti descrive meglio. Puoi cambiare percorso in qualsiasi momento.

| Se... | Inizia da qui | Poi |
| -- | -- | -- |
| Non hai esperienza con l'IA | [Lezione 1](./lessons/1-Intro/README.md), poi segui il [Percorso di apprendimento](#learning-path) nell'ordine indicato | Procedi una lezione alla volta. Fai i quiz e un notebook per lezione. |
| Hai poco tempo | Il [percorso accelerato](#fast-track) qui sotto | Torna in seguito alle lezioni che hai saltato. |
| Hai già familiarità con il machine learning | [Conosci già il ML?](#already-know-ml) qui sotto | Dai una scorsa alle lezioni che conosci. Soffermati sui notebook che non hai ancora affrontato. |
| Non hai una GPU né un account cloud | [Niente GPU né account cloud](#no-gpu-no-cloud-account) qui sotto | Inizia in locale. Non ti serve un account per cominciare. |
| Devi scegliere tra TensorFlow e PyTorch | [TensorFlow o PyTorch?](#tensorflow-or-pytorch) qui sotto | Scegline uno e usalo per tutto il percorso. |
| Ti interessano i modelli linguistici ospitati | [Modelli locali o ospitati](#local-or-hosted-ai-models) qui sotto | Completa prima le lezioni fondamentali. I modelli ospitati sono facoltativi. |

### Non hai esperienza con l'IA

1. Leggi la sezione [Prima di iniziare](#before-you-begin) di questa guida.
2. Riscaldamento facoltativo: gli [esempi adatti ai principianti](./examples/README.md) sono programmi brevi e autonomi. Controlla su quella pagina quale versione di Python è richiesta. I notebook del corso richiedono Python 3.11 o 3.12.
3. Segui il [Percorso di apprendimento](#learning-path) dalla Lezione 1. Il corso è organizzato in 12 settimane, con circa due lezioni a settimana, ma puoi procedere più lentamente.

### Percorso accelerato

Questa sequenza segue un unico filo conduttore nel corso: nozioni di base sulle reti neurali, visione, testo, modelli linguistici ed etica. Salta la lezione sui metodi simbolici, quella sulla creazione di un proprio framework e le lezioni successive sulla visione.

| Ordine | Lezione | Perché è inclusa nel percorso accelerato |
| -- | -- | -- |
| 1 | [Lezione 1: introduzione e storia dell'IA](./lessons/1-Intro/README.md) | Fornisce il vocabolario necessario per tutto il resto. |
| 2 | [Lezione 3: percettrone](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Il tuo primo modello addestrabile. |
| 3 | [Lezione 5: introduzione ai framework e overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Presenta il framework che hai scelto e l'overfitting. |
| 4 | [Lezione 7: reti neurali convoluzionali](./lessons/4-ComputerVision/07-ConvNets/README.md) | L'idea fondamentale alla base dei moderni modelli di immagini. |
| 5 | [Lezione 8: reti preaddestrate e transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | La maggior parte dei progetti inizia riutilizzando modelli esistenti. |
| 6 | [Lezione 13: rappresentazione del testo](./lessons/5-NLP/13-TextRep/README.md) | Come il testo diventa numeri. |
| 7 | [Lezione 14: embedding](./lessons/5-NLP/14-Embeddings/README.md) | Le parole rappresentate come vettori. |
| 8 | [Lezione 16: reti neurali ricorrenti](./lessons/5-NLP/16-RNN/README.md) | Modelli per sequenze. |
| 9 | [Lezione 18: transformer](./lessons/5-NLP/18-Transformers/README.md) | L'architettura alla base degli attuali modelli linguistici. |
| 10 | [Lezione 20: modelli linguistici di grandi dimensioni preaddestrati](./lessons/5-NLP/20-LangModels/README.md) | Usare un modello linguistico preaddestrato. |
| 11 | [Lezione 24: etica dell'IA e IA responsabile](./lessons/7-Ethics/README.md) | Non saltare questa lezione. |

Stima del tempo per l'intera sequenza: circa 12-21 ore, senza laboratori. Le stime sono spiegate in [Prima di iniziare](#before-you-begin).

### Conosci già il ML?

Puoi iniziare il corso da una lezione intermedia. Le lezioni si basano sulle idee della Sezione III (reti neurali), quindi dai prima una scorsa alle Lezioni 3-5. La Lezione 5 presenta i notebook dei framework, così potrai familiarizzare rapidamente con lo stile TensorFlow o PyTorch del corso.

| Il tuo obiettivo | Inizia da | Note |
| -- | -- | -- |
| Visione artificiale | [Lezione 7: reti neurali convoluzionali](./lessons/4-ComputerVision/07-ConvNets/README.md) | La Lezione 6 tratta l'elaborazione delle immagini con OpenCV. Seguila se non hai mai usato OpenCV. |
| Elaborazione del linguaggio naturale | [Lezione 13: rappresentazione del testo](./lessons/5-NLP/13-TextRep/README.md) | Leggi prima il [README della sezione NLP](./lessons/5-NLP/README.md) che elenca le avvertenze relative alle librerie. |
| Modelli linguistici | [Lezione 18: transformer](./lessons/5-NLP/18-Transformers/README.md), poi la [Lezione 20](./lessons/5-NLP/20-LangModels/README.md) | La Lezione 14 e la Lezione 16 forniscono un utile contesto. |
| Apprendimento per rinforzo, algoritmi genetici o agenti | [Sezione VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Queste lezioni sono in gran parte indipendenti dalle altre. |

### Niente GPU né account cloud

Puoi seguire l'intero corso sul tuo computer. La pagina [Come eseguire il codice](./lessons/0-course-setup/how-to-run.md) spiega che puoi seguire il corso senza un account Azure, un abbonamento o una chiave API per i modelli.

- Inizia con le prime lezioni. Usano esempi semplici.
- Le lezioni successive di visione ed NLP addestrano modelli più grandi. Il testo della lezione dice che alcune attività «non possono essere risolte facilmente sulla CPU» (Lezione 8), e il README della sezione NLP consiglia una GPU per i modelli grandi. Se l'addestramento è lento, usa un'opzione più piccola (vedi [Consigli di studio](#study-tips)) oppure leggi l'output salvato nel notebook invece di eseguirlo di nuovo.
- Su Windows nativo, TensorFlow 2.11 e versioni successive non supporta le GPU CUDA. La pagina su come eseguire il codice suggerisce WSL2, Linux o l'esecuzione sulla CPU.
- Binder limita alcuni accessi al web, quindi i notebook che scaricano set di dati o modelli potrebbero non funzionare.
- Sono disponibili opzioni gratuite con GPU, come Google Colab, ma non ne hai bisogno per iniziare.

### TensorFlow o PyTorch?

La maggior parte delle lezioni offre entrambe le versioni di un notebook. La Lezione 5 dice che puoi scegliere il framework che preferisci e seguire solo i notebook corrispondenti. Leggi comunque per intero almeno una versione, perché i notebook contengono anche teoria.

| Lezione | Cosa è disponibile |
| -- | -- |
| 2, 3, 4, 6, 21 | Non ci sono versioni separate per PyTorch e TensorFlow. Questi notebook non importano nessuno dei due framework. |
| 5 | PyTorch, TensorFlow con Keras (a basso livello)e Keras (ad alto livello). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Un notebook PyTorch e un notebook TensorFlow. |
| 8 | Transfer learning con PyTorch e TensorFlow. Il notebook «Adversarial Cat» è solo per TensorFlow. |
| 11 | Due notebook che insegnano argomenti diversi. Quello di TensorFlow tratta un approccio ingenuo basato su tasselli e la regressione delle bounding box in Keras. Quello di PyTorch implementa IoU, soppressione non massima e Average Precision, quindi esegue un rilevatore preaddestrato. Leggili entrambi. |
| 19 | Solo TensorFlow. |
| 20 | Solo PyTorch. |
| 23, 24 | Nessun framework. La Lezione 23 usa NetLogo. La Lezione 24 è una lettura. |

Controlla la pagina della lezione prima di installare qualsiasi cosa. Per esempio, le lezioni di NLP hanno un file dei requisiti per i notebook PyTorch e un altro per quelli TensorFlow; inoltre, il notebook di riconoscimento delle entità nominate con TensorFlow richiede un set di dati da scaricare prima da Kaggle.

### Modelli di IA locali o ospitati

Questa sezione corrisponde alla sezione «Scegli il tuo percorso» del [README del corso](./README.md).

| | Percorso locale (inizia qui) | Percorso ospitato (facoltativo) |
| -- | -- | -- |
| Dove viene eseguito il modello | Sul tuo computer | Nel tuo progetto Microsoft Foundry |
| Cosa serve | Nessun account Azure, abbonamento o chiave API | Un abbonamento Azure e un accesso Microsoft Entra ID |
| Costo | Il tuo hardware | L'utilizzo può comportare costi |
| Chi gestisce il modello | Tu | Il servizio. Ritira i modelli secondo un calendario pubblicato. |

Le lezioni fondamentali non richiedono il percorso ospitato. Il notebook di esempio della Lezione 20 esegue un modello in locale. Le lezioni sui modelli ospitati sono facoltative: [il laboratorio sul modello di immagini MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) richiede un account Azure, ha un costo per immagine e non è stato testato con un servizio attivo. Se provi un modello ospitato, controlla prima il [calendario di ritiro](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) e consulta la lezione per sapere qual è il modello attuale.

## Prima di iniziare

### Cosa devi sapere

- **Nozioni di base su Python.** Dovresti riuscire a leggere brevi script: variabili, cicli, funzioni, elenchi. Non è necessario essere esperti.
- **Matematica a livello scolastico.** Bastano le medie, le nozioni elementari di probabilità e il concetto di grafico per iniziare. Le lezioni spiegano il resto man mano, compresa la discesa del gradiente.
- **Curiosità.** Modificherai il codice e vedrai cosa succede.

Il corso non insegna matematica avanzata. Il README consiglia un libro di testo per approfondire.

### Configura il computer

1. Leggi [Introduzione a questo programma](./lessons/0-course-setup/setup.md).
2. Segui [Come eseguire il codice](./lessons/0-course-setup/how-to-run.md). Il percorso locale usa miniconda e un ambiente denominato `ai4beg`.
3. Usa Python 3.11 o 3.12. La [guida alla risoluzione dei problemi](./troubleshoot.md) spiega che le versioni bloccate di Keras, TensorFlow e Gensim non si installano nelle versioni di Python più vecchie o più recenti.
4. Mantieni le dipendenze incompatibili delle lezioni in ambienti separati, come consigliato nella pagina su come eseguire il codice.

Se per ora preferisci non installare nulla, puoi leggere le lezioni su GitHub e consultare gli output salvati nei notebook.

### Cosa significano i livelli in questa guida

Le lezioni non sono contrassegnate con livelli. Questa guida usa tre etichette come aiuto per la pianificazione:

| Etichetta | Significato |
| -- | -- |
| Principiante | Prevalentemente lettura e piccole modifiche al codice. L'esecuzione è rapida su un portatile. |
| Intermedio | Addestrerai un modello o lavorerai con un set di dati più grande. Prevedi tempi di attesa. |
| Avanzato | Librerie aggiuntive, download di grandi dimensioni o una GPU possono essere di grande aiuto. |

### Informazioni sulle stime dei tempi

Tutti i tempi indicati in questa guida sono stime per la pianificazione, non promesse. Sono intervalli basati sulla quantità di lettura e sul numero di notebook di ogni lezione. Si basano su queste ipotesi:

- Leggere la pagina di una lezione e fare i quiz: 20-40 minuti.
- Seguire un notebook: 45-90 minuti.
- Laboratori: aggiungi 1-3 ore.

Non includono la configurazione, il download di set di dati e modelli né le lunghe sessioni di addestramento. Il tempo necessario dipende dal tuo hardware.

### Quiz

Ogni lezione ha un quiz prima della lezione e uno dopo. Non hanno un peso elevato. Il primo ti prepara all'argomento e il secondo ti aiuta a ricordarlo. Tutti i quiz sono nell' [app per quiz online](https://ff-quizzes.netlify.app/), e ogni lezione rimanda al proprio quiz. Puoi anche eseguire l'app per quiz in locale dalla `etc/quiz-app` cartella, come spiega il [README del corso](./README.md#quizzes) .

### Cosa può comportare dei costi

- Per seguire il corso fondamentale sul tuo computer non serve alcun servizio a pagamento.
- I percorsi con modelli ospitati sono facoltativi e possono essere addebitati sul tuo abbonamento Azure. Il laboratorio sulle immagini MAI ha un costo per immagine.
- Le macchine cloud con GPU (per esempio, le macchine virtuali Azure) possono comportare costi. Controlla i prezzi e arresta la macchina quando hai finito.

## Percorso di apprendimento

Il percorso segue le sezioni del corso. In ogni tabella, «Da fare» elenca le attività della cartella della lezione. Gli elementi contrassegnati come **Facoltativo** o **Extra** possono essere saltati.

Per ogni lezione, la procedura descritta nei [passaggi di studio autonomo](./lessons/0-course-setup/setup.md) è efficace:

1. Fai il quiz prima della lezione.
2. Leggi la pagina della lezione.
3. Esegui un notebook e prova la sfida al suo interno.
4. Fai il quiz dopo la lezione.
5. Svolgi il laboratorio o l'assegnazione, se presente.

### Fase 1: Fondamenti (Lezioni 1 e 2)

**Obiettivo:** Capire che cos'è l'IA, come si è sviluppata e come l'IA simbolica rappresenta la conoscenza.

**Prerequisiti:** Non serve alcuna configurazione per leggere la Lezione 1. La Lezione 2 include notebook, quindi completa prima la [configurazione](#set-up-your-computer) .

| Ordine | Lezione | Attività | Framework | Tempo stimato |
| -- | -- | -- | -- | -- |
| 1 | [Introduzione e storia dell'IA](./lessons/1-Intro/README.md) | Quiz, lettura, sfida. Assegnazione (facoltativa): [Game Jam](./lessons/1-Intro/assignment.md), un breve saggio. | Nessuno | Da 20 a 40 min, più circa 1 h per il saggio |
| 2 | [Rappresentazione della conoscenza e sistemi esperti](./lessons/2-Symbolic/README.md) | Quiz, lettura. Notebook: [Animali](./lessons/2-Symbolic/Animals.ipynb) (sistema esperto), [Ontologia familiare](./lessons/2-Symbolic/FamilyOntology.ipynb), [Grafo dei concetti](./lessons/2-Symbolic/MSConceptGraph.ipynb). Assegnazione (facoltativa): [Crea un'ontologia](./lessons/2-Symbolic/assignment.md). | Nessuno | Da 2 a 4 h per tutti e tre i notebook |

**Verifica.** Puoi passare alla fase successiva quando sai:

- Spiegare la differenza tra IA debole e IA forte e descrivere il test di Turing.
- Distinguere l'approccio top-down da quello bottom-up all'IA.
- Spiegare la differenza tra inferenza in avanti e all'indietro in un sistema esperto.
- Descrivere che cos'è un'ontologia e fornire un semplice esempio.

### Fase 2: Reti neurali (Lezioni da 3 a 5)

**Obiettivo:** Costruire una rete neurale a mano e poi scoprire come i framework semplificano il processo. Imparare a riconoscere l'overfitting.

**Prerequisiti:** Python e Jupyter funzionanti sul tuo computer. Scegli ora TensorFlow o PyTorch.

| Ordine | Lezione | Attività | Framework | Tempo stimato |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quiz, lettura, [notebook Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorio: [classificazione multiclasse](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Un notebook | Da 1 a 2 h, laboratorio + da 1 a 3 h |
| 4 | [Perceptron multistrato e creazione di un framework personalizzato](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quiz, lettura, [notebook OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorio: [MNIST con il tuo framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Un notebook | Da 1 a 2 h, laboratorio + da 1 a 3 h |
| 5 | [Introduzione ai framework e all'overfitting](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quiz, lettura. Uno tra: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow con Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), oppure [Keras (di alto livello)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorio: [classificazione con PyTorch o TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | Da 1,5 a 3 h, laboratorio + da 1 a 3 h |

La [panoramica della sezione](./lessons/3-NeuralNetworks/README.md) introduce il modello di un neurone. Se vuoi procedere rapidamente, la Lezione 5 dice che puoi saltare i notebook di basso livello e passare direttamente a quello di alto livello.

**Verifica.** Puoi passare alla fase successiva quando sai:

- Descrivere un neurone artificiale come un insieme di input, pesi e una funzione di attivazione.
- Spiegare con parole tue che cosa fanno la discesa del gradiente e la retropropagazione.
- Addestrare un modello sulle cifre MNIST e riportarne l'accuratezza.
- Dire come rilevare l'overfitting e indicare un modo per ridurlo.

### Fase 3: Visione artificiale (Lezioni da 6 a 12, più approfondimenti)

**Obiettivo:** Lavorare con le immagini: elaborarle, classificarle, generarle, individuarvi oggetti ed etichettarne i pixel.

**Prerequisiti:** A tuo agio con i concetti della verifica della Fase 2. Qui diversi notebook scaricano dataset o modelli preaddestrati.

| Ordine | Lezione | Attività | Framework | Tempo stimato |
| -- | -- | -- | -- | -- |
| 6 | [Introduzione alla visione artificiale. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Notebook OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorio: [rilevare il movimento con il flusso ottico](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | Da 1 a 2 h, laboratorio + da 1 a 3 h |
| 7 | [Reti neurali convoluzionali](./lessons/4-ComputerVision/07-ConvNets/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Lettura: [Architetture CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorio: [muso di animali domestici](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | Da 1 a 2 h, laboratorio + da 1 a 3 h |
| 8 | [Reti preaddestrate e transfer learning](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Lettura: [Tecniche di addestramento](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Approfondimento: [Gatto avversario](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorio: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | Da 1,5 a 3 h, laboratorio + da 1 a 3 h |
| 9 | [Autoencoder e VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). L'assegnazione è l'attività alla fine del notebook TensorFlow. | PyTorch, TensorFlow | Da 1 a 2 h |
| 10 | [Reti generative avversarie e trasferimento di stile](./lessons/4-ComputerVision/10-GANs/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Facoltativo: [Trasferimento di stile](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | Da 1,5 a 3 h |
| 11 | [Rilevamento degli oggetti](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | I due notebook trattano argomenti diversi: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) e [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorio: [rilevamento della testa](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | Da 1 a 2 h per notebook, laboratorio + da 1 a 3 h |
| 12 | [Segmentazione semantica. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Un notebook: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) o [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorio: [segmentazione del corpo](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), che richiede il download manuale di un dataset da Kaggle. | PyTorch, TensorFlow | Da 1 a 2 h, laboratorio + da 1 a 3 h |
| Facoltativo | [Generare e modificare immagini con un modello di immagini MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Notebook MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Ospitato, richiede un account Azure, ha un costo per immagine e non è stato convalidato in tempo reale. Consulta la lezione per il modello attuale. | Modello ospitato | Da 1 a 2 h, più la configurazione di Azure |
| Approfondimento | [Reti multimodali, CLIP e VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Notebook CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Consulta la lezione | Da 1 a 2 h |

Note per questa fase:

- La Lezione 15 propone anche l' [addestramento di Word2Vec e FastText con Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Addestra i tuoi vettori e li confronta in un classificatore di notizie. Usa i [requisiti separati](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) con Python 3.11 o 3.12.
- Il [README della Lezione 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) segnala che la sezione VAE del notebook TensorFlow usa API legacy non supportate da Keras 3 e rimanda invece a un esempio Keras.
- Il [README della Lezione 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) indica che gli articoli su YOLO sono storici. Leggili per approfondire le idee.
- Il laboratorio MAI crea e modifica immagini. Non classifica né rileva oggetti, quindi non sostituisce le Lezioni da 7 a 12.

**Verifica.** Puoi passare alla fase successiva quando sai:

- Caricare un'immagine con OpenCV e applicare un semplice filtro o un'operazione.
- Spiegare che cosa fanno i filtri di una rete convoluzionale e che cos'è un'architettura a piramide.
- Descrivere il transfer learning e usare una rete preaddestrata come estrattore di caratteristiche.
- Spiegare come un generatore e un discriminatore si addestrano l'uno contro l'altro.
- Definire IoU e soppressione non massima e dire che cosa aggiunge la segmentazione al rilevamento.

### Fase 4: Elaborazione del linguaggio naturale (Lezioni da 13 a 20)

**Obiettivo:** Convertire il testo in numeri, apprendere gli embedding di parole e poi passare dalle reti ricorrenti ai transformer e ai modelli linguistici.

**Prerequisiti:** Leggi il [README della sezione NLP](./lessons/5-NLP/README.md) prima di installare qualsiasi cosa. Spiega le avvertenze sulle librerie e i suggerimenti per la memoria GPU. Indica che i file dei requisiti delle lezioni sono obsoleti e non vanno installati senza modifiche.

| Ordine | Lezione | Attività | Framework | Tempo stimato |
| -- | -- | -- | -- | -- |
| 13 | [Rappresentazione del testo. BoW e TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Assegnazione: [notebook](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | Da 1 a 2 h |
| 14 | [Embedding. Word2Vec e GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Assegnazione: [notebook](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | Da 1 a 2 h |
| 15 | [Modellazione del linguaggio](./lessons/5-NLP/15-LanguageModeling/README.md) | Un notebook CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorio: [addestrare un modello skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | Da 1 a 2 h, laboratorio + da 1 a 3 h |
| 16 | [Reti neurali ricorrenti](./lessons/5-NLP/16-RNN/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Assegnazione: [notebook](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | Da 1 a 2 h |
| 17 | [Reti ricorrenti generative](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorio: [generazione di testo a livello di parola](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | Da 1 a 2 h, laboratorio + da 1 a 3 h |
| 18 | [Transformer e BERT](./lessons/5-NLP/18-Transformers/README.md) | Un notebook: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) o [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Assegnazione: [consulta la lezione](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | Da 1 a 2 h |
| 19 | [Riconoscimento di entità denominate](./lessons/5-NLP/19-NER/README.md) | [Notebook NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorio: [entità mediche](./lessons/5-NLP/19-NER/lab/README.md), per cui è necessario scaricare un dataset dopo essersi registrati. | Solo TensorFlow | Da 1 a 2 h, laboratorio + da 1 a 3 h |
| 20 | [Modelli linguistici di grandi dimensioni preaddestrati](./lessons/5-NLP/20-LangModels/README.md) | [Notebook GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Esegue un modello localmente. L'opzione ospitata descritta nella lezione è facoltativa. | Solo PyTorch | Da 1 a 2 h |

Note per questa fase:

- La Lezione 20 cita diversi modelli come parte della storia. Illustrano lo sviluppo del settore. Per un modello ospitato attuale, consulta la lezione e il calendario di ritiro a cui rimanda.
- Il README della sezione NLP consiglia una GPU per i modelli di grandi dimensioni e offre suggerimenti per i problemi di memoria della GPU.

**Verifica delle competenze.** Puoi proseguire quando sai:

- Trasformare una frase in un vettore bag-of-words o TF-IDF e spiegare perché TF-IDF riduce il peso delle parole comuni.
- Spiegare cos'è un word embedding e usare embedding preaddestrati.
- Descrivere come una cella ricorrente e una LSTM ricordano le parole precedenti.
- Spiegare a grandi linee il self-attention e dire in che modo BERT si differenzia da una rete ricorrente.
- Dire cosa misura la perplexity e qual è la differenza tra un modello locale e uno ospitato.

### Fase 5: Altre tecniche (Lezioni dalla 21 alla 23)

**Obiettivo:** Esplorare approcci al di fuori del mainstream delle reti neurali: evoluzione, apprendimento basato sulle ricompense e gruppi di agenti.

**Prerequisiti:** Le lezioni 21 e 23 richiedono poche conoscenze delle fasi precedenti. La lezione 22 si basa sulle lezioni sulle reti neurali.

| Ordine | Lezione | Attività | Framework | Tempo stimato |
| -- | -- | -- | -- | -- |
| 21 | [Algoritmi genetici](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook sugli algoritmi genetici](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Esercizio: [equazione diofantea](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Un notebook | da 1 a 2 ore |
| 22 | [Deep Reinforcement Learning](./lessons/6-Other/22-DeepRL/README.md) | Un notebook su CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) oppure [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratorio: [addestrare un Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | da 1,5 a 3 ore, laboratorio: da 1 a 3 ore in più |
| 23 | [Sistemi multi-agente](./lessons/6-Other/23-MultiagentSystems/README.md) | Letture e modelli NetLogo. Esercizio: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Nessuno | da 1 a 2 ore |

La lezione 22 usa Gymnasium. Dopo aver provato un notebook di policy gradient o actor-critic, confrontalo con [Deep Q-Networks in PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), che apprende il valore di ogni azione. Tieni conto del tempo aggiuntivo necessario per le sue 400 epoche di addestramento. Per visualizzare l'ambiente sullo schermo servono librerie aggiuntive e un display. I risultati di una singola esecuzione con seed non dimostrano l'affidabilità tra più esecuzioni.

**Verifica delle competenze.** Puoi proseguire quando sai:

- Descrivere le fasi di un algoritmo genetico: popolazione, selezione, crossover e mutazione.
- Spiegare con parole tue cosa sono una policy e una ricompensa nell'apprendimento per rinforzo.
- Eseguire un ambiente Gymnasium e descrivere cosa osserva e cosa fa l'agente.
- Descrivere cosa simula un modello NetLogo e quali sono i suoi limiti.

### Fase 6: Etica (Lezione 24)

**Obiettivo:** Apprendere i principi dell'IA responsabile e capire perché sono importanti per ciò che si sviluppa.

**Prerequisiti:** Il testo della lezione dice che a questo punto il corso è quasi terminato, quindi è preferibile affrontarla per ultima. Se vuoi, puoi leggerla anche prima.

| Ordine | Lezione | Attività | Framework | Tempo stimato |
| -- | -- | -- | -- | -- |
| 24 | [Etica dell'IA e IA responsabile](./lessons/7-Ethics/README.md) | Quiz, lettura e percorso Microsoft Learn collegato per lo studio autonomo. | Nessuno | da 20 a 40 minuti |

**Verifica delle competenze.** Puoi concludere il corso quando sai:

- Elencare i sei principi dell'IA responsabile presentati nella lezione e fornire un esempio per ciascuno.
- Spiegare perché bilanciare i dati non garantisce di per sé l'equità.
- Nominare due strumenti della Responsible AI Toolbox.

## Consigli di studio

1. **Riavviare ed eseguire tutto.** Prima di considerare affidabile un notebook, riavvia il kernel ed esegui tutte le celle dall'inizio. La pagina su come eseguire il corso lo consiglia perché i risultati precedenti non mostrano se il codice attuale funziona.
2. **Modificare una cosa alla volta.** Molti notebook propongono esercizi che chiedono di modificare il codice. Cambia un'impostazione, esegui il notebook e annota cosa è cambiato.
3. **Tenere un diario di apprendimento.** Dopo ogni lezione, scrivi tre righe: cosa hai imparato, cosa non ti è chiaro e cosa vuoi provare successivamente.
4. **Fare i quiz.** Il primo quiz ti indica cosa osservare. Il secondo mostra cosa hai assimilato.
5. **Scegliere un framework.** Le lezioni dicono che puoi seguire un solo framework. Passare da uno all'altro a metà percorso rende difficili i confronti.
6. **Usare un'opzione più leggera quando l'addestramento è lento.** La guida alla risoluzione dei problemi suggerisce di usare dati di esempio e il README di NLP consiglia di ridurre le dimensioni del minibatch quando la memoria si esaurisce. Se non puoi aspettare, leggi i risultati salvati nel notebook.
7. **Leggere prima di eseguire.** Esamina il codice prima di eseguirlo e non caricare notebook o file di modello da fonti di cui non ti fidi.
8. **Mantenere separati gli ambienti.** Se una lezione richiede una versione diversa di una libreria, crea un nuovo ambiente. Non aggiornare tutto nell'ambiente del corso.

## Continuare ad apprendere

### Microsoft Learn

Il README del corso rimanda ai seguenti moduli e raccolte:

- [Raccolta Microsoft Learn per questo corso](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introduzione alla visione artificiale con TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introduzione all'elaborazione del linguaggio naturale con TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Adottare i principi e le pratiche dell'IA responsabile](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Iniziare a usare applicazioni e agenti di IA in Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Sviluppare app di IA generativa in Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Altri programmi didattici

Il README del corso elenca i corsi correlati dello stesso team. Ecco alcuni ottimi passi successivi:

| Se vuoi imparare... | Prova |
| -- | -- |
| Apprendimento automatico classico | [ML per principianti](https://aka.ms/ml-beginners) |
| Lavorare con i dati | [Data Science per principianti](https://aka.ms/datascience-beginners) |
| Applicazioni di IA generativa | [IA generativa per principianti](https://github.com/microsoft/generative-ai-for-beginners) |
| Agenti | [Agenti di IA per principianti](https://github.com/microsoft/ai-agents-for-beginners) |
| Il Model Context Protocol | [MCP per principianti](https://github.com/microsoft/mcp-for-beginners) |

Consulta la sezione "Altri programmi didattici" nel [README del corso](./README.md) per l'elenco completo.

### Community

- Unisciti al [server Discord di Microsoft Foundry](https://discord.gg/nTYy5BXMWG) per conoscere altri studenti.
- Poni domande sui prodotti nel [forum per sviluppatori di Microsoft Foundry](https://aka.ms/foundry/forum).
- Partecipa alle [discussioni del corso](https://github.com/microsoft/AI-For-Beginners/discussions) oppure [segnala un problema](https://github.com/microsoft/AI-For-Beginners/issues) se trovi un errore.

## Problemi comuni

Queste voci sono presenti nella [guida alla risoluzione dei problemi](./troubleshoot.md). Consulta la guida per trovare le procedure da seguire.

| Se riscontri... | Consulta |
| -- | -- |
| `ModuleNotFoundError` errori di importazione o una versione errata di Python | Problemi con l'ambiente Python (voce 2) |
| `jupyter: command not found` | Jupyter non è installato (voce 3) |
| conflitti tra versioni o avvisi relativi a pacchetti incompatibili | Conflitti tra versioni delle dipendenze (voce 4) |
| una configurazione mancante o `KeyError` per un'impostazione | Variabili di ambiente non impostate (voce 5) |
| un notebook che non si apre | Il notebook non si apre o non viene eseguito (voce 6) |
| il kernel si arresta o si riavvia, oppure la memoria si esaurisce | Il kernel si arresta o si blocca (voce 7) |
| notebook lenti | Notebook lenti (voce 8) |
| il clone non riesce | Il repository non viene clonato correttamente (voce 1) |

Hai ancora problemi? Cerca prima tra i [problemi esistenti](https://github.com/microsoft/AI-For-Beginners/issues) e poi apri un nuovo problema indicando il nome della lezione e il messaggio di errore completo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->