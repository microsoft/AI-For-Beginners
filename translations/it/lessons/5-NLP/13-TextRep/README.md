# Rappresentare il testo come tensori

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Classificazione del testo

Per tutta la prima parte di questa sezione, ci concentreremo sul **compito di classificazione del testo** . Useremo il [dataset AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , che contiene articoli di giornale come il seguente:

* Categoria: Sci/Tech
* Titolo: azienda del Kentucky ottiene una sovvenzione per studiare i peptidi (AP)
* Corpo: AP - Un'azienda fondata da un ricercatore di chimica dell'Università di Louisville ha ottenuto una sovvenzione per sviluppare...

Il nostro obiettivo sarà classificare la notizia in una delle categorie in base al testo.

## Rappresentare il testo

Se vogliamo risolvere compiti di elaborazione del linguaggio naturale (ELN) con le reti neurali, ci serve un modo per rappresentare il testo come tensori. I computer rappresentano già i caratteri testuali come numeri che vengono associati ai caratteri visualizzati sullo schermo, usando codifiche come ASCII o UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/it/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Fonte dell'immagine](https://www.seobility.net/en/wiki/ASCII)

Noi esseri umani comprendiamo che cosa rappresenta ciascuna lettera **rappresenta**, e come tutti i caratteri si combinano per formare le parole di una frase. I computer, tuttavia, non possiedono di per sé questa comprensione e la rete neurale deve apprendere il significato durante l'addestramento.

Possiamo quindi usare diversi approcci per rappresentare il testo:

* **Rappresentazione a livello di carattere**, in cui rappresentiamo il testo trattando ciascun carattere come un numero. Dato che nel nostro corpus di testo abbiamo *C* caratteri diversi, la parola *Hello* sarebbe rappresentata da un tensore di dimensioni 5×*C* . Ogni lettera corrisponderebbe a una colonna del tensore con codifica one-hot.
* **Rappresentazione a livello di parola**, in cui creiamo un **vocabolario** contenente tutte le parole del testo e poi le rappresentiamo usando la codifica one-hot. Questo approccio è in qualche modo migliore, perché ogni lettera, presa singolarmente, non ha molto significato e quindi, usando concetti semantici di livello superiore — le parole — semplifichiamo il compito per la rete neurale. Tuttavia, data la grande dimensione del dizionario, dobbiamo gestire tensori sparsi ad alta dimensionalità.

A prescindere dalla rappresentazione, dobbiamo innanzitutto convertire il testo in una sequenza di **token**, , dove ciascun token può essere un carattere, una parola o talvolta anche una parte di parola. Poi convertiamo il token in un numero, in genere usando un **vocabolario**, ; questo numero può quindi essere fornito a una rete neurale tramite la codifica one-hot.

## N-grammi

Nel linguaggio naturale, il significato preciso delle parole può essere determinato solo nel contesto. Per esempio, i significati di *rete neurale* e *rete da pesca* sono completamente diversi. Un modo per tenere conto di questo aspetto consiste nel basare il modello su coppie di parole e considerare le coppie come token distinti del vocabolario. In questo modo, la frase *Mi piace andare a pesca* verrà rappresentata dalla seguente sequenza di token: *Mi piace*, *piace andare*, *andare a*, *a pesca*. Il problema di questo approccio è che la dimensione del dizionario cresce notevolmente e combinazioni come *andare a pesca* e *andare a fare shopping* vengono rappresentate da token diversi, che non condividono alcuna somiglianza semantica nonostante abbiano lo stesso verbo.  

In alcuni casi possiamo anche prendere in considerazione i trigrammi, cioè combinazioni di tre parole. Per questo l'approccio viene spesso chiamato **n-grammi**. Inoltre, ha senso usare gli n-grammi con una rappresentazione a livello di carattere; in tal caso, gli n-grammi corrispondono approssimativamente a sillabe diverse.

## Bag-of-Words e TF/IDF

Per risolvere compiti come la classificazione del testo, dobbiamo poter rappresentare il testo con un unico vettore di dimensione fissa, che useremo come input per il classificatore denso finale. Uno dei modi più semplici per farlo consiste nel combinare tutte le rappresentazioni delle singole parole, per esempio sommandole. Se sommiamo le codifiche one-hot di ogni parola, otteniamo un vettore di frequenze che indica quante volte compare ciascuna parola nel testo. Questa rappresentazione del testo è chiamata **bag of words** (BoW).

<img src="../../../../../translated_images/it/bow.3811869cff59368d.webp" width="90%"/>

> Immagine dell'autore

Un BoW rappresenta essenzialmente quali parole compaiono nel testo e in quale quantità, e questo può effettivamente indicare bene l'argomento del testo. Per esempio, è probabile che un articolo di politica contenga parole come *presidente* e *paese*, mentre una pubblicazione scientifica potrebbe contenere parole come *collisore*, *scoperto*, e così via. Pertanto, in molti casi le frequenze delle parole possono indicare bene il contenuto del testo.

Il problema del BoW è che alcune parole comuni, come *e*, *è*, e così via, compaiono nella maggior parte dei testi e hanno le frequenze più alte, finendo per nascondere le parole davvero importanti. Possiamo ridurre l'importanza di queste parole tenendo conto della frequenza con cui compaiono nell'intera raccolta di documenti. Questa è l'idea alla base dell'approccio TF/IDF, trattato più approfonditamente nei notebook allegati a questa lezione.

Tuttavia, nessuno di questi approcci riesce a tenere pienamente conto della **semantica** del testo. Per farlo servono modelli di reti neurali più potenti, che esamineremo più avanti in questa sezione.

## ✍️ Esercizi: rappresentazione del testo

Continua a imparare usando i seguenti notebook:

* [Rappresentazione del testo con PyTorch](TextRepresentationPyTorch.ipynb)
* [Rappresentazione del testo con TensorFlow](TextRepresentationTF.ipynb)

## Conclusione

Finora abbiamo esaminato tecniche che possono attribuire pesi in base alla frequenza delle diverse parole. Tuttavia, non sono in grado di rappresentare il significato né l'ordine. Come disse il famoso linguista J. R. Firth nel 1935: «Il significato completo di una parola dipende sempre dal contesto e nessuno studio del significato che prescinda dal contesto può essere preso sul serio». Più avanti nel corso vedremo come acquisire informazioni contestuali dal testo usando la modellazione linguistica.

## 🚀 Sfida

Prova altri esercizi usando il bag-of-words e diversi modelli di dati. Potresti trovare ispirazione in questa [competizione su Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Ripasso e studio autonomo

Metti in pratica le tue competenze con gli embedding testuali e le tecniche bag-of-words su [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Compito: notebook](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->