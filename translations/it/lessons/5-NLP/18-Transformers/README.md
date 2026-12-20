# Meccanismi di attenzione e Transformer

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Uno dei problemi più importanti nell’ambito dell’elaborazione del linguaggio naturale è **la traduzione automatica**, un’attività essenziale alla base di strumenti come Google Traduttore. In questa sezione ci concentreremo sulla traduzione automatica o, più in generale, su qualsiasi attività *da sequenza a sequenza* attività (chiamata anche **trasduzione di frasi**).

Con le RNN, le attività da sequenza a sequenza vengono implementate con due reti ricorrenti: una rete, il **codificatore**, comprime una sequenza di input in uno stato nascosto, mentre un’altra rete, il **decodificatore**, sviluppa questo stato nascosto in un risultato tradotto. Questo approccio presenta un paio di problemi:

* Lo stato finale della rete codificatrice fatica a ricordare l’inizio di una frase, causando così prestazioni scarse del modello con le frasi lunghe
* Tutte le parole di una sequenza hanno lo stesso impatto sul risultato. In realtà, però, alcune parole della sequenza di input hanno spesso un impatto maggiore di altre sugli output sequenziali.

**I meccanismi di attenzione** offrono un modo per attribuire un peso all’impatto contestuale di ciascun vettore di input su ogni previsione di output della RNN. Si ottiene creando collegamenti diretti tra gli stati intermedi della RNN di input e quelli della RNN di output. In questo modo, quando generiamo il simbolo di output y<sub>t</sub>, teniamo conto di tutti gli stati nascosti di input h<sub>i</sub>, con coefficienti di peso diversi &alpha;<sub>t,i</sub>.

![Immagine di un modello codificatore/decodificatore con un livello di attenzione additiva](../../../../../translated_images/it/encoder-decoder-attention.7a726296894fb567.webp)

> Il modello codificatore-decodificatore con meccanismo di attenzione additiva in [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), citato da [questo post del blog](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

La matrice di attenzione {&alpha;<sub>i,j</sub>} rappresenta il grado in cui determinate parole di input contribuiscono alla generazione di una data parola nella sequenza di output. Di seguito è riportato un esempio di matrice di questo tipo:

![Immagine di un esempio di allineamento individuato da RNNsearch-50, tratta da Bahdanau - arviz.org](../../../../../translated_images/it/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figura tratta da [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig.3)

I meccanismi di attenzione sono responsabili di gran parte dei risultati attuali, o quasi attuali, allo stato dell’arte nell’elaborazione del linguaggio naturale. L’aggiunta dell’attenzione, tuttavia, aumenta notevolmente il numero di parametri del modello, causando problemi di scalabilità con le RNN. Un vincolo fondamentale per la scalabilità delle RNN è che la natura ricorrente dei modelli rende difficile suddividere in batch e parallelizzare l’addestramento. In una RNN, ogni elemento di una sequenza deve essere elaborato in ordine sequenziale, il che significa che non è facilmente parallelizzabile.

![Un codificatore legge caratteri cinesi mentre un decodificatore produce la frase inglese "Knowledge is power".](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figura tratta dal [blog di Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

L’adozione dei meccanismi di attenzione, insieme a questo vincolo, ha portato alla creazione dei modelli Transformer che conosciamo e usiamo oggi, da BERT (2018) alla famiglia GPT di modelli linguistici di grandi dimensioni.

## Modelli Transformer

Una delle idee principali alla base dei Transformer è evitare la natura sequenziale delle RNN e creare un modello parallelizzabile durante l’addestramento. Questo si ottiene implementando due idee:

* codifica posizionale
* usare il meccanismo di autoattenzione per catturare gli schemi invece delle RNN (o delle CNN) (per questo l’articolo che introduce i Transformer si intitola *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Codifica posizionale/Embedding

L’idea alla base della codifica posizionale è la seguente. 
1. Quando si usano le RNN, la posizione relativa dei token è rappresentata dal numero di passi e non è quindi necessario rappresentarla esplicitamente. 
2. Quando però passiamo all’attenzione, dobbiamo conoscere le posizioni relative dei token all’interno di una sequenza. 
3. Per ottenere la codifica posizionale, arricchiamo la sequenza di token con una sequenza di posizioni dei token nella sequenza (ovvero una sequenza di numeri 0, 1, 2, ...; la figura seguente inizia a contare da 1, ma il funzionamento è lo stesso).
4. Successivamente combiniamo la posizione del token con un vettore di embedding del token. Per trasformare la posizione (intera) in un vettore, possiamo usare diversi approcci:

* Embedding addestrabile, simile all’embedding dei token. È l’approccio che consideriamo qui. Applichiamo livelli di embedding sia ai token sia alle loro posizioni, ottenendo vettori di embedding con le stesse dimensioni, che poi sommiamo.
* Funzione di codifica posizionale fissa, come proposto nell’articolo originale.

<img src="../../../../../translated_images/it/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Immagine dell’autore

Il risultato ottenuto con l’embedding posizionale rappresenta sia il token originale sia la sua posizione all’interno di una sequenza.

### Autoattenzione multi-testa

Ora dobbiamo catturare alcuni schemi all’interno della sequenza. A questo scopo, i Transformer usano un meccanismo di **autoattenzione** che, in sostanza, applica l’attenzione alla stessa sequenza sia in input sia in output. L’autoattenzione ci permette di tenere conto del **contesto** all’interno della frase e di individuare le parole tra loro correlate. Per esempio, ci permette di identificare le parole a cui si riferiscono le coreferenze, come *esso*, e di tenere conto anche del contesto:

![In "The animal didn't cross the street because it was too tired", l’attenzione di "it" è più forte su "animal". Quando "tired" diventa "wide", è più forte su "street".](../../../../../translated_images/it/CoreferenceResolution.861924d6d384a7d6.webp)

> Immagine tratta dal [blog di Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Nei Transformer usiamo **l’attenzione multi-testa** per dare alla rete la capacità di catturare diversi tipi di dipendenze, ad esempio relazioni tra parole a lungo o a breve termine, coreferenze o altro.

[Il notebook di TensorFlow](TransformersTF.ipynb) contiene ulteriori dettagli sull’implementazione dei livelli Transformer.

### Attenzione codificatore-decodificatore

Nei Transformer, l’attenzione viene usata in due punti:

* Per catturare schemi nel testo di input usando l’autoattenzione
* Per eseguire la traduzione di sequenze: è il livello di attenzione tra codificatore e decodificatore.

L’attenzione codificatore-decodificatore è molto simile al meccanismo di attenzione usato nelle RNN, descritto all’inizio di questa sezione. Questo diagramma animato spiega il ruolo dell’attenzione codificatore-decodificatore.

![GIF animata che mostra come vengono eseguite le valutazioni nei modelli Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Poiché ogni posizione di input viene mappata indipendentemente su ciascuna posizione di output, i Transformer si prestano meglio alla parallelizzazione rispetto alle RNN, consentendo la creazione di modelli linguistici molto più grandi ed espressivi. Ogni testa di attenzione può essere usata per apprendere relazioni diverse tra le parole, migliorando le attività successive di elaborazione del linguaggio naturale.

## BERT

**BERT** (Rappresentazioni bidirezionali dei codificatori dai Transformer) è una rete Transformer molto grande e multistrato, con 12 livelli per *BERT-base*, e 24 per *BERT-large*. Il modello viene prima preaddestrato su un ampio corpus di dati testuali (Wikipedia + libri) usando l’addestramento non supervisionato (per prevedere le parole mascherate in una frase). Durante il preaddestramento il modello acquisisce una notevole comprensione della lingua, che può poi essere sfruttata con altri insiemi di dati mediante la messa a punto. Questo processo è chiamato **apprendimento per trasferimento**.

![BERT riceve una frase con una parola mascherata e prevede la parola a partire dall’output nella posizione mascherata.](../../../../../translated_images/it/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Immagine [fonte](http://jalammar.github.io/illustrated-bert/)

## ✍️ Esercizi: Transformer

Continua ad apprendere con i seguenti notebook:

* [Transformer in PyTorch](TransformersPyTorch.ipynb)
* [Transformer in TensorFlow](TransformersTF.ipynb)

## Conclusione

In questa lezione hai imparato a conoscere i Transformer e i meccanismi di attenzione, strumenti essenziali nell’arsenale dell’elaborazione del linguaggio naturale. Esistono molte varianti delle architetture Transformer, tra cui BERT, DistilBERT, BigBird, GPT e altre, che possono essere messe a punto. Il [pacchetto HuggingFace](https://github.com/huggingface/) offre un repository per addestrare molte di queste architetture con PyTorch. Transformer v5 non supporta più TensorFlow, quindi il [notebook di TensorFlow](TransformersTF.ipynb) implementa un blocco Transformer con Keras e non usa i modelli Hugging Face.

## 🚀 Sfida

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Ripasso e studio autonomo

* [Post del blog](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), che illustra il classico articolo [Attention is all you need](https://arxiv.org/abs/1706.03762) sui Transformer.
* [Una serie di post del blog](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) sui Transformer, che ne spiegano l’architettura nel dettaglio.

## [Compito](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->