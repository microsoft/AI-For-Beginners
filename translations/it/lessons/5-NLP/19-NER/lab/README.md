# NER

Esercitazione di laboratorio del [Programma AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Attività

In questa attività di laboratorio, devi addestrare un modello di riconoscimento di entità denominate per termini medici.

## Il dataset

Per addestrare un modello NER, abbiamo bisogno di un dataset etichettato correttamente con entità mediche. [dataset BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) contiene entità di malattie e sostanze chimiche etichettate, estratte da oltre 1500 articoli. Puoi scaricare il dataset dopo esserti registrato sul loro sito web.

Il dataset BC5CDR si presenta così:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

In questo dataset, le prime due righe contengono il titolo e l'abstract dell'articolo, seguiti dalle singole entità con le posizioni iniziale e finale all'interno del blocco titolo+abstract. Oltre al tipo di entità, ottieni anche l'ID ontologico di questa entità all'interno di una determinata ontologia medica.

Dovrai scrivere del codice Python per convertirlo nella codifica BIO.

## La rete

Un primo tentativo di NER può essere realizzato utilizzando una rete LSTM, come nell'esempio visto durante la lezione. Tuttavia, nelle attività di NLP, l' [architettura transformer](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), e in particolare i [modelli linguistici BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) mostrano risultati decisamente migliori. I modelli BERT preaddestrati comprendono la struttura generale di una lingua e possono essere ottimizzati per attività specifiche con dataset e costi computazionali relativamente contenuti.

Dato che intendiamo applicare il NER in ambito medico, è sensato utilizzare un modello BERT addestrato su testi medici. Microsoft Research ha rilasciato un modello preaddestrato chiamato [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (precedentemente chiamato *PubMedBERT*; consulta la [pubblicazione](https://arxiv.org/abs/2007.15779)). È stato preaddestrato da zero sugli abstract del repository [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Lo *de facto* standard per addestrare modelli transformer è la libreria [Hugging Face Transformers](https://huggingface.co/) . Contiene anche un repository di modelli preaddestrati gestiti dalla community, tra cui BiomedBERT. Per caricare e utilizzare questo modello, bastano un paio di righe di codice:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Questo ci fornisce il `model` stesso, creato per il compito di classificazione dei token con `classes` classi, oltre all'oggetto `tokenizer` che può suddividere il testo di input in token. Dovrai convertire il dataset nel formato BIO, tenendo conto della tokenizzazione di BiomedBERT. Puoi usare [questo frammento di codice Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) come fonte d'ispirazione.

## Conclusioni

Questa attività è molto simile a quella reale che probabilmente dovrai affrontare se vuoi ottenere maggiori informazioni da grandi volumi di testi in linguaggio naturale. Nel nostro caso, possiamo applicare il modello addestrato al [dataset di articoli relativi al COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) e vedere quali informazioni riusciremo a ricavare. [Questo articolo del blog](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) e [questo articolo scientifico](https://www.mdpi.com/2504-2289/6/1/4) descrivono la ricerca che può essere condotta su questo corpus di articoli utilizzando il NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->