# Modellazione del linguaggio

Gli embedding semantici, come Word2Vec e GloVe, sono di fatto un primo passo verso la **modellazione del linguaggio** - la creazione di modelli che in qualche modo *comprendono* (o *rappresentano*) la natura del linguaggio.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/29)

L'idea principale alla base della modellazione del linguaggio è addestrare i modelli su insiemi di dati non etichettati, in modo non supervisionato. Questo è importante perché disponiamo di enormi quantità di testo non etichettato, mentre la quantità di testo etichettato sarà sempre limitata dalle risorse che possiamo dedicare all'etichettatura. Nella maggior parte dei casi, possiamo creare modelli linguistici in grado di **prevedere le parole mancanti** nel testo, perché è facile mascherare una parola casuale nel testo e usarla come esempio di addestramento.

## Addestramento degli embedding

Negli esempi precedenti abbiamo usato embedding semantici preaddestrati, ma è interessante vedere come questi embedding possano essere addestrati. Si possono usare diverse idee:

* **N-gram** modellazione del linguaggio, in cui prevediamo un token osservando gli N token precedenti (N-gram)
* **Continuous Bag-of-Words** (CBoW), in cui prevediamo il token centrale $W_0$ in una sequenza di token $W_{-N}$, ..., $W_N$.
* **Skip-gram**, in cui prevediamo un insieme di token vicini {$W_{-N},\puntini, W_{-1}, W_1,\puntini, W_N$} a partire dal token centrale $W_0$.

![immagine tratta dall'articolo sulla conversione delle parole in vettori](../../../../../translated_images/it/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Immagine da [questo articolo](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Notebook di esempio: addestramento di un modello CBoW

Continua il tuo percorso di apprendimento con i seguenti notebook:

* [Addestramento di Word2Vec CBoW con TensorFlow](CBoW-TF.ipynb)
* [Addestramento di Word2Vec CBoW con PyTorch](CBoW-PyTorch.ipynb)

## Addestramento di Word2Vec e FastText con Gensim

Dopo aver scritto personalmente un ciclo di addestramento, prova una libreria che lo gestisce al posto tuo. [Addestramento di Word2Vec e FastText con Gensim](Embeddings-Gensim.ipynb), originariamente realizzato da @pravin-python, addestra embedding CBoW, skip-gram e FastText su AG News. Esplora parole simili, visualizza i vettori, li salva e li ricarica e confronta embedding congelati e perfezionati in un classificatore di notizie.

Usa Python 3.11 o 3.12 con Gensim 4.4.0. Installa i [requisiti](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) di questo notebook in un ambiente separato; il file mantiene NumPy 1.26.4 e SciPy 1.17.1 insieme. L'esecuzione completa su CPU in Linux Docker il 2026-12-12 ha richiesto 143 secondi con Python 3.11.18 e 151 secondi con Python 3.12.16, usando un limite di quattro CPU e le impostazioni predefinite per dati e addestramento. Si tratta di misurazioni, non di limiti di tempo; su altre macchine l'esecuzione può richiedere più tempo. Il notebook spiega come gestire gli articoli che non contengono parole note.

## Conclusione

Nella lezione precedente abbiamo visto che gli embedding di parole funzionano come per magia! Ora sappiamo che addestrare embedding di parole non è un compito molto complesso e che, se necessario, dovremmo essere in grado di addestrare i nostri embedding di parole su testi specifici di un dominio. 

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Ripasso e studio autonomo

* [Tutorial ufficiale di PyTorch sulla modellazione del linguaggio](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Tutorial ufficiale di TensorFlow sull'addestramento di un modello Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Consulta la [documentazione di Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) per i parametri di addestramento della libreria.

## 🚀 [Compito: addestrare un modello Skip-Gram](lab/README.md)

Nel laboratorio ti proponiamo di modificare il codice di questa lezione per addestrare un modello skip-gram anziché CBoW. [Leggi i dettagli](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->