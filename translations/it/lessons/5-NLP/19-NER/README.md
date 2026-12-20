# Riconoscimento di entità denominate

Finora ci siamo concentrati soprattutto su un'attività di NLP: la classificazione. Tuttavia, esistono anche altre attività di NLP che possono essere svolte con reti neurali. Una di queste è **[Riconoscimento di entità denominate](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), che consiste nel riconoscere entità specifiche all'interno del testo, come luoghi, nomi di persone, intervalli di data e ora, formule chimiche e così via.

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Esempio di utilizzo di NER

Supponiamo che tu voglia sviluppare un chatbot in linguaggio naturale, simile a un assistente vocale come Amazon Alexa. Il modo in cui funzionano i chatbot intelligenti consiste nel *capire* che cosa vuole l'utente classificando il testo della frase in ingresso. Il risultato di questa classificazione è il cosiddetto **intento**, che determina che cosa deve fare un chatbot.

<img alt="Bot NER" src="../../../../../translated_images/it/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Immagine dell'autore

Tuttavia, l'utente può fornire alcuni parametri come parte della frase. Per esempio, quando chiede informazioni sul meteo, può specificare un luogo o una data. Un bot dovrebbe essere in grado di comprendere queste entità e compilare di conseguenza gli slot dei parametri prima di eseguire l'azione. È proprio qui che entra in gioco NER.

> ✅ Un altro esempio potrebbe essere [l'analisi di articoli scientifici in ambito medico](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Una delle cose principali che dobbiamo cercare sono termini medici specifici, come malattie e sostanze medicinali. Anche se probabilmente è possibile estrarre un numero ridotto di malattie tramite la ricerca di sottostringhe, le entità più complesse, come i composti chimici e i nomi dei farmaci, richiedono un approccio più articolato.

## NER come classificazione dei token

I modelli NER sono essenzialmente **modelli di classificazione dei token**, perché per ciascun token in ingresso dobbiamo decidere se appartiene o meno a un'entità e, in caso affermativo, a quale classe di entità.

Consideriamo il seguente titolo di un articolo:

**Rigurgito della valvola tricuspide** e **carbonato di litio** **tossicità** in un neonato.

Le entità qui sono:

* Il rigurgito della valvola tricuspide è una malattia (`DIS`)
* Il carbonato di litio è una sostanza chimica (`CHEM`)
* Anche la tossicità è una malattia (`DIS`)

Si noti che un'entità può estendersi su più token. Inoltre, come in questo caso, dobbiamo distinguere tra due entità consecutive. Perciò, è comune usare due classi per ciascuna entità: una che specifica il primo token dell'entità (spesso si usa il `B-` prefisso **b**di inizio)e un'altra per la continuazione di un'entità (`I-`per il **i**token interno). Usiamo anche `O` come classe per rappresentare tutti gli **o**altri token. Questa etichettatura dei token è chiamata [etichettatura BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (o IOB). Una volta etichettato, il nostro titolo apparirà così:

Token | Etichetta
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Lettura e scrittura delle etichette BIO

Il `B-` prefisso ci permette di separare due entità dello stesso tipo adiacenti, perché una nuova `B-` etichetta avvia sempre una nuova entità. Vediamo un esempio generico con entità di persona (`PER`), organizzazione (`ORG`) e località (`LOC`) :

Token | Etichetta | Commento
------|-----|--------
Angela | B-PER | qui inizia una nuova entità di persona
Merkel | I-PER | ...e continua
visited | O | non fa parte di alcuna entità
the | O |
United | B-ORG | qui inizia una nuova organizzazione
Nations | I-ORG | ...e continua
in | O |
New | B-LOC | qui inizia una nuova località
York | I-LOC | ...e continua
. | O |

Per passare dalle etichette alle entità basta un semplice ciclo: avviare una nuova entità a ogni `B-X`, estenderla a ogni `I-X` dello stesso tipo e chiuderla in corrispondenza di `O` (o della successiva entità). Un modello può produrre un'etichetta `I-X`: un'etichetta interna senza un'entità precedente di quel tipo. Come nella valutazione predefinita di `seqeval`, la consideriamo l'inizio di una nuova entità, anche quando cambia il tipo di entità:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Chiamandolo sulla tabella qui sopra, si ottiene `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Per `["met", "Angela", "Merkel", "."]` con le etichette `O I-PER I-PER O`, il decodificatore restituisce `[("PER", "Angela Merkel")]`. Rispetto alle etichette di riferimento, `O B-PER I-PER O`, `seqeval` dà F1 = 1.0: l'entità restituita e quella valutata corrispondono. Se `I-ORG` è seguito da `I-PER`, avvia un'organizzazione anziché estendere la persona.

Lo schema descritto sopra è talvolta chiamato IOB2. Potresti anche incontrare *IOB1* (in cui `B-` è usato solo per separare due entità adiacenti dello stesso tipo) e *BIOES* (che aggiunge `E-` per la **e**fine di un'entità e `S-` per le **s**entità composte da un solo token). I concetti sono gli stessi; assicurati soltanto di usare uno schema in modo coerente durante l'addestramento e la valutazione.

Poiché dobbiamo stabilire una corrispondenza uno a uno tra token e classi, possiamo addestrare un modello di rete neurale **many-to-many** più a destra, come mostrato in questa immagine:

![Immagine che mostra le architetture comuni delle reti neurali ricorrenti.](../../../../../translated_images/it/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Immagine tratta da [questo post del blog](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) di [Andrej Karpathy](http://karpathy.github.io/). I modelli di classificazione dei token NER corrispondono all'architettura della rete più a destra in questa immagine.*

## Addestramento dei modelli NER

Poiché un modello NER è essenzialmente un modello di classificazione dei token, possiamo usare per questa attività le RNN che già conosciamo. In questo caso, ogni blocco della rete ricorrente restituisce un ID di etichetta. Il [notebook TensorFlow](NER-TF.ipynb) mostra come addestrare una LSTM per la classificazione dei token.

### Messa a punto di un trasformatore preaddestrato

Le LSTM sono un buon punto di partenza, ma nella pratica la maggior parte dei sistemi NER moderni mette a punto un trasformatore preaddestrato come [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (vedi le [lezioni precedenti](../18-Transformers/README.md)). Il modello preaddestrato «conosce» già molto bene la lingua, quindi bastano un dataset etichettato relativamente piccolo e una quantità moderata di addestramento. La procedura è:

1. Prendi un modello preaddestrato e aggiungi un piccolo livello di classificazione sopra l'output di **ogni** vettore del token (nella libreria [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) si tratta di `AutoModelForTokenClassification`). Il numero di classi di output è `2 * (number of entity types) + 1`: una classe `B-` e una classe `I-` per ciascun tipo di entità, più `O`.
2. Converti il dataset in parole con etichette BIO e tokenizzalo con il tokenizer del modello preaddestrato (ulteriori dettagli nella sezione successiva).
3. Addestra il modello con la consueta funzione di perdita cross-entropy calcolata per ogni token, usando un tasso di apprendimento basso (circa `2e-5` fino a `5e-5`) per alcune epoche.
4. Valuta il modello usando metriche a livello di entità (vedi sotto) su un insieme di dati di test e applicalo alle tue frasi.

### Token di sottoparola e allineamento delle etichette

C'è una complicazione pratica. I modelli Transformer non lavorano con parole intere, ma con **token di sottoparola**: una parola rara viene suddivisa in più parti e alla frase vengono aggiunti token speciali come `[CLS]` e `[SEP]` . Di conseguenza, il numero di token non corrisponde più al numero di etichette a livello di parola! Per esempio, un tokenizer BERT generico suddivide la parola `Tricuspid` in `Tri`, `##cus` e `##pid` (il `##` prefisso indica la continuazione di una parola), quindi dobbiamo decidere che cosa fare con l'unica etichetta `B-DIS` che appartiene a quella parola.

Il tokenizer ci aiuta: è in grado di indicarci da quale parola originale proviene ciascun token (`word_ids()` nei tokenizer Hugging Face). La strategia più comune è:

* assegnare l'etichetta della parola al **primo** token di sottoparola;
* assegnare il valore speciale `-100` a tutti gli altri token (token speciali e parti di continuazione). Questo è il valore ignorato per impostazione predefinita dalla funzione di perdita cross-entropy di PyTorch, quindi queste posizioni non contribuiscono alla perdita di addestramento e vengono saltate durante la valutazione.

Token | Parola | Etichetta usata per l'addestramento
------|------|------------------------
[CLS] | *(speciale)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(speciale)* | -100

Un'altra opzione consiste nell'etichettare tutte le parti della parola, convertendo `B-DIS` in `I-DIS` per le parti di continuazione. Qualunque sia la tua scelta, al momento della previsione leggi l'etichetta della prima sottoparola come etichetta dell'intera parola. Il [notebook di esempio](NER-PyTorch.ipynb) mostra come implementare in pratica questo allineamento.

## Valutazione dei modelli NER

Come facciamo a sapere se un modello NER è valido? La prima idea è misurare l' **accuratezza dei token**: , cioè la percentuale di token con l'etichetta corretta. Purtroppo, questo numero è molto fuorviante, perché nella maggior parte dei testi la stragrande maggioranza dei token è `O` (nel popolare dataset CoNLL-2003 supera l'80%). Un «modello» che restituisce sempre `O` otterrebbe un'accuratezza elevata senza individuare una sola entità!

Ciò che ci interessa davvero è se abbiamo trovato entità **complete**. Nella **valutazione a livello di entità** , un'entità prevista viene considerata corretta solo se entrambi i suoi confini *e* il suo tipo corrispondono esattamente a un'entità (di riferimento) . Possiamo quindi contare:

* **Veri positivi (TP)**: entità previste che corrispondono esattamente a un'entità di riferimento;
* **Falsi positivi (FP)**: entità previste che non corrispondono ad alcuna entità di riferimento;
* **Falsi negativi (FN)**: entità di riferimento che il modello non ha individuato.

Da questi valori calcoliamo **precisione** = TP / (TP + FP) (quante delle entità individuate sono corrette), **richiamo** = TP / (TP + FN) (quante delle entità reali sono state individuate), e **F1**, , che è la loro media armonica: 2 * precisione * richiamo / (precisione + richiamo).

Vediamo come funziona su una frase breve:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Riferimento | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Previsto | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Il modello classifica correttamente 7 token su 9 (78% di accuratezza dei token). Le entità di riferimento sono `Barack Obama` (PER), `Honolulu` (LOC) e `Hawaii` (LOC). Il modello ha individuato `Obama` (PER), `Honolulu` e `Hawaii`. Solo le ultime due corrispondono esattamente, quindi TP = 2, FP = 1 (`Obama`, confine errato), FN = 1 (`Barack Obama`), e precisione = richiamo = F1 = 2/3 ≈ 0.67. Un confine leggermente errato viene conteggiato come un errore completo: per questo i punteggi a livello di entità sono di solito inferiori all'accuratezza dei token e molto più attendibili.

Non devi implementare tutto questo da solo: la libreria [`seqeval`](https://github.com/chakki-works/seqeval) calcola la precisione, il richiamo e l'F1 a livello di entità a partire da elenchi di etichette BIO, sia per tipo di entità sia nel complesso:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Se hai diversi tipi di entità, puoi calcolare la media dei punteggi dei singoli tipi in modi diversi (*La* media micro *somma tutte le entità; la* media macro)assegna lo stesso peso a ogni tipo. Quale sceglieresti se un tipo di entità raro fosse particolarmente importante per la tua applicazione?

## ✍️ Notebook di esempio: NER

Continua il tuo percorso di apprendimento con i seguenti notebook:

* [NER con TensorFlow](NER-TF.ipynb)
* [NER con PyTorch e Transformers](NER-PyTorch.ipynb) - perfezionamento di un piccolo transformer preaddestrato (DistilBERT) su un sottoinsieme di CoNLL-2003

Per il notebook PyTorch, usa Python 3.11 o 3.12 in un ambiente separato dalle lezioni TensorFlow. Da questa cartella, crea un ambiente con `python -m venv .venv` (controlla `python --version` prima). Installa i pacchetti della lezione usando il comando corrispondente al tuo sistema operativo:

| Sistema operativo | Comando di installazione |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS o Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Apri il notebook in VS Code o nell'installazione Jupyter che usi già e seleziona il kernel di questo `.venv` ambiente. Mantieni la directory di lavoro del notebook in questa cartella della lezione. Anche la prima cella del notebook esegue `%pip install -r requirements.txt`; non ci sono installazioni nascoste e non bloccate a una versione specifica. È necessario l'accesso a Internet per scaricare inizialmente i pacchetti, il dataset e i modelli. L'esperimento predefinito usa 2.000 frasi di addestramento per 3 epoche e 500 frasi ciascuna per la validazione e il test.

Questa lezione blocca NumPy 2 e PyArrow insieme, perché le versioni attuali di PyArrow richiedono NumPy 2. Non installare questo insieme di pacchetti nell'ambiente Gensim del corso, che richiede NumPy 1.

**EXECUTED-FULL, 2026-12-12:** tutte le 17 celle di codice sono state eseguite con le impostazioni predefinite in Linux Docker su CPU, usando Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 e PyArrow 26.0.1. Il notebook ha richiesto 630.29 secondi (circa 10,5 minuti), con due thread di calcolo e un limite di quattro CPU per il container. La precisione delle entità in validazione/il richiamo/e l'F1 erano rispettivamente 0.860/0.868/e 0.864; l'F1 delle entità sul test era 0.829. L'accuratezza dei token in validazione era del 97,7%, rispetto all'83,6% ottenuto predicendo sempre `O`. Questi sono i risultati di una singola esecuzione con seed fissato, non punteggi garantiti né un benchmark hardware. L'esempio con la frase personalizzata ha comunque classificato erroneamente `Eiffel Tower` come organizzazione.

Dalla radice del repository, esegui i test di regressione del decoder con `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** tutti e quattro i test sono stati superati nello stesso ambiente, verificando sia lo snippet di questa lezione sia il notebook rispetto a `seqeval`. Per ripetere l'intero notebook con una copia eseguita e un report JSON, usa il [sistema di test dei notebook](../../../etc/notebook-tests/README.md); le sue dipendenze di esecuzione sono separate dai requisiti di questa lezione. L'addestramento nativo su Windows, macOS e GPU NON È STATO **NOT RUN**: questa verifica è stata eseguita solo su CPU in Linux Docker. Il notebook TensorFlow e le varianti facoltative della sfida non sono stati modificati né rieseguiti.

**Verifica del modello open-weight, 2026-12-12.** Il modello e il tokenizer si caricano entrambi `distilbert/distilbert-base-cased` alla revisione `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, usando pesi safetensors. La [scheda del modello fissata dal publisher](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) e la [documentazione attuale di Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) descrivono il supporto alla classificazione dei token. Il publisher non indica date di deprecazione o ritiro, quindi le date del ciclo di vita e la disponibilità per sei mesi sono **NON VERIFICATE**. È un esercizio locale, non un'approvazione del ciclo di vita di un modello ospitato. Anche il dataset è fissato alla revisione `3a0c0677d3177b6122fceed3239dda7a5de6a514`; consulta la sua [scheda e licenza del dataset](https://huggingface.co/datasets/tomaarsen/conll2003) prima di usarlo per altri scopi.

> **Dataset.** `NER-TF.ipynb` si addestra sul [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Il file `ner_dataset.csv` non si trova in questo repository: scaricalo da Kaggle e posizionalo accanto al notebook prima di eseguirlo.

## Conclusione

Un modello NER è un **modello di classificazione dei token**, il che significa che può essere utilizzato per svolgere attività di classificazione dei token. È un compito molto comune nell'elaborazione del linguaggio naturale (NLP), che aiuta a riconoscere entità specifiche nel testo, come luoghi, nomi, date e altro.

## 🚀 Sfida

Completa l'esercizio collegato qui sotto per addestrare un modello di riconoscimento di entità denominate per termini medici, poi provalo su un dataset diverso.

## [Quiz dopo la lezione](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Ripasso e studio autonomo

Leggi il post del blog [L'efficacia irragionevole delle reti neurali ricorrenti](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) e segui la sezione Further Reading dell'articolo per approfondire le tue conoscenze.

## [Esercizio](lab/README.md)

Nell'esercizio di questa lezione dovrai addestrare un modello per il riconoscimento di entità mediche. Puoi iniziare addestrando un modello LSTM come descritto in questa lezione e poi passare all'uso del transformer BERT. Leggi [le istruzioni](lab/README.md) per tutti i dettagli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->