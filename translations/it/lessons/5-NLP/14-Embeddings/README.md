# Embedding

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Quando addestravamo classificatori basati su BoW o TF/-IDF, operavamo su vettori bag-of-words ad alta dimensionalità con lunghezza `vocab_size`, e convertivamo esplicitamente vettori di rappresentazione posizionale a bassa dimensionalità in rappresentazioni one-hot sparse. Questa rappresentazione one-hot, tuttavia, non è efficiente in termini di memoria. Inoltre, ogni parola viene trattata indipendentemente dalle altre, cioè i vettori codificati one-hot non esprimono alcuna somiglianza semantica tra le parole.

L'idea di **embedding** è rappresentare le parole con vettori densi a dimensionalità inferiore, che in qualche modo riflettano il significato semantico di una parola. Più avanti discuteremo come creare embedding di parole significativi, ma per ora consideriamo semplicemente gli embedding come un modo per ridurre la dimensionalità di un vettore di parole.

Pertanto, il livello di embedding prende una parola in ingresso e produce un vettore di output di dimensione specificata `embedding_size`. In un certo senso, è molto simile a un livello `Linear` , ma invece di prendere un vettore codificato one-hot, può ricevere in ingresso il numero di una parola, consentendoci di evitare la creazione di grandi vettori codificati one-hot.

Usando un livello di embedding come primo livello della rete del classificatore, possiamo passare da un modello bag-of-words a un modello **embedding bag** , in cui convertiamo prima ogni parola del testo nel relativo embedding e poi calcoliamo una funzione di aggregazione su tutti questi embedding, come `sum`, `average` oppure `max`.  

![Immagine che mostra un classificatore con embedding per cinque parole di una sequenza.](../../../../../translated_images/it/embedding-classifier-example.b77f021a7ee67eee.webp)

> Immagine dell'autore

## ✍️ Esercizi: embedding

Prosegui il tuo apprendimento con i seguenti notebook:
* [Embedding con PyTorch](EmbeddingsPyTorch.ipynb)
* [Embedding con TensorFlow](EmbeddingsTF.ipynb)

## Embedding semantici: Word2Vec

Il livello di embedding ha imparato a mappare le parole in rappresentazioni vettoriali; tuttavia, queste rappresentazioni non avevano necessariamente un significato semantico rilevante. Sarebbe utile imparare una rappresentazione vettoriale tale che parole simili o sinonimi corrispondano a vettori vicini tra loro in termini di una qualche distanza vettoriale (ad es. la distanza euclidea).

Per farlo, dobbiamo preaddestrare il modello di embedding su una grande raccolta di testi in modo specifico. Un metodo per addestrare embedding semantici si chiama [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Si basa su due architetture principali utilizzate per produrre una rappresentazione distribuita delle parole:

 - **Bag-of-words continuo** (CBoW) — in questa architettura, addestriamo il modello a predire una parola a partire dal contesto circostante. Dato l'n-gramma $(W_{-2},W_{-1},W_0,W_1,W_2)$, l'obiettivo del modello è predire $W_0$ a partire da $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** inverte il compito CBoW: usa la parola corrente per predire le parole nel contesto circostante.

CBoW è più veloce, mentre skip-gram è più lento, ma rappresenta meglio le parole poco frequenti.

![Immagine che mostra entrambi gli algoritmi CBoW e Skip-Gram per convertire le parole in vettori.](../../../../../translated_images/it/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Immagine tratta da [questo articolo](https://arxiv.org/pdf/1301.3781.pdf)

Gli embedding preaddestrati Word2Vec (così come altri modelli simili, come GloVe,) possono essere usati anche al posto del livello di embedding nelle reti neurali. Tuttavia, dobbiamo gestire i vocabolari, perché è probabile che il vocabolario usato per preaddestrare Word2Vec/e GloVe sia diverso da quello presente nel nostro corpus di testi. Consulta i notebook precedenti per vedere come risolvere questo problema.

## Embedding contestuali

Un limite fondamentale delle rappresentazioni tradizionali di embedding preaddestrati, come Word2Vec, è il problema della disambiguazione del significato delle parole. Sebbene gli embedding preaddestrati possano cogliere parte del significato delle parole nel contesto, ogni possibile significato di una parola è codificato nello stesso embedding. Ciò può causare problemi nei modelli a valle, poiché molte parole, come «play», hanno significati diversi a seconda del contesto in cui vengono usate.

Per esempio, la parola «play» ha significati piuttosto diversi in queste due frasi:

- Sono andato a vedere uno **spettacolo** a teatro.
- John vuole **giocare** con i suoi amici.

Gli embedding preaddestrati qui sopra rappresentano entrambi questi significati della parola «play» con lo stesso embedding. Per superare questo limite, dobbiamo creare embedding basati sul **modello linguistico**, che viene addestrato su un grande corpus di testi e *sa* come le parole possono essere combinate in contesti diversi. La discussione degli embedding contestuali esula da questo tutorial, ma torneremo sull'argomento quando parleremo dei modelli linguistici più avanti nel corso.

## Conclusione

In questa lezione hai scoperto come creare e usare livelli di embedding in TensorFlow e PyTorch per rappresentare meglio i significati semantici delle parole.

## 🚀 Sfida

Word2Vec è stato usato in alcune applicazioni interessanti, tra cui la generazione di testi di canzoni e poesie. Dai un'occhiata a [questo articolo](https://www.politetype.com/blog/word2vec-color-poems) che spiega passo passo come l'autore ha usato Word2Vec per generare poesie. Guarda anche [questo video di Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) per scoprire una spiegazione diversa di questa tecnica. Poi prova ad applicare queste tecniche al tuo corpus di testi, magari ricavato da Kaggle.

## Approfondimento facoltativo: confrontare gli embedding sul proprio computer

Se vuoi confrontare un moderno modello di embedding con un semplice bag-of-words, prova il laboratorio facoltativo [Confrontare gli embedding con un modello locale](../../X-Extras/X4-Embeddings/README.md) . Esegue un modello di piccole dimensioni con Foundry Local sul tuo computer, non richiede account né chiavi e scarica circa 495 MB solo se acconsenti. Nessun'altra parte del corso dipende da questo laboratorio.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Ripasso e studio autonomo

Leggi questo articolo su Word2Vec: [Stima efficiente delle rappresentazioni delle parole nello spazio vettoriale](https://arxiv.org/pdf/1301.3781.pdf)

## [Compito: notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->