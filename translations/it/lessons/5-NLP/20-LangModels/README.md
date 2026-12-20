# Modelli linguistici di grandi dimensioni preaddestrati

In tutte le attività precedenti, abbiamo addestrato una rete neurale a svolgere un determinato compito usando un dataset etichettato. Con i grandi modelli basati su transformer, come BERT, usiamo la modellazione del linguaggio in modalità auto-supervisionata per creare un modello linguistico, che viene poi specializzato per uno specifico compito a valle mediante un ulteriore addestramento specifico per dominio. Tuttavia, è stato dimostrato che i grandi modelli linguistici possono svolgere anche molti compiti senza alcun addestramento specifico per dominio. Una famiglia di modelli in grado di farlo è chiamata **GPT**: Transformer generativo preaddestrato.

## [Quiz introduttivo](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Generazione di testo e perplexity

L'idea che una rete neurale possa svolgere compiti generali senza addestramento a valle è presentata nell'articolo [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) . L'idea principale è che molti altri compiti possano essere modellati usando la **generazione di testo**, perché comprendere un testo significa essenzialmente essere in grado di produrlo. Poiché il modello è addestrato su una quantità enorme di testi che racchiudono il sapere umano, acquisisce conoscenze anche su un'ampia varietà di argomenti.

> Comprendere e saper produrre testi implica anche conoscere il mondo che ci circonda. Le persone imparano anche leggendo, in larga misura, e sotto questo aspetto la rete GPT è simile.

Le reti di generazione del testo funzionano prevedendo la probabilità della parola successiva $$P(w_N)$$ Tuttavia, la probabilità incondizionata della parola successiva equivale alla frequenza di quella parola nel corpus di testi. GPT è in grado di fornirci la **probabilità condizionata** della parola successiva, date quelle precedenti: $$P(w_N | w_{n-1}, ..., w_0)$$

> Puoi approfondire le probabilità nel nostro [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

La qualità di un modello di generazione del linguaggio si può definire usando la **perplexity**. È una metrica intrinseca che consente di misurare la qualità del modello senza un dataset specifico per un determinato compito. Si basa sul concetto di *probabilità di una frase* - il modello assegna una probabilità elevata a una frase che ha buone probabilità di essere reale ((cioè il modello non è **perplesso** da essa), e una probabilità bassa alle frasi che hanno meno senso (ad es. *Può lo fa cosa?*). Quando forniamo al nostro modello frasi tratte da un corpus di testi reali, ci aspettiamo che abbiano una probabilità elevata e una **perplexity**. Dal punto di vista matematico, è definita come l'inverso della probabilità normalizzata del set di test:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**Puoi sperimentare con la generazione di testo usando [Write With Transformer, una demo di Hugging Face che esegue i vecchi modelli GPT-2](https://transformer.huggingface.co/doc/gpt2-large)**. È una demo meno recente, quindi a volte può essere lenta o non disponibile. In questo editor, inizi a scrivere il testo e premi **[TAB]** per visualizzare diverse opzioni di completamento. Se sono troppo brevi o non ti soddisfano, premi [TAB] di nuovo e otterrai altre opzioni, comprese porzioni di testo più lunghe.

## GPT è una famiglia di modelli

GPT non è un singolo modello, bensì una raccolta di modelli sviluppati e addestrati da [OpenAI](https://openai.com). 

Ecco tre esempi storici. Mostrano come è cresciuta la famiglia e non sono consigli su quale modello usare oggi:

| [GPT-2](https://openai.com/index/better-language-models/) (annunciato nel 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (descritto nel 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (presentato nel 2023) |
| -- | -- | -- |
| Un grande modello linguistico basato su transformer, con 1,5 miliardi di parametri, addestrato su un dataset di 8 milioni di pagine web. | Un modello linguistico autoregressivo (prevede ogni parola successiva a partire dalle parole precedenti) con 175 miliardi di parametri. | Un modello multimodale che accetta input di immagini e testo e genera output testuali. Il rapporto tecnico non rivela le dimensioni del modello. |

I dati provengono dall'annuncio, dall'articolo e dal rapporto collegati. Poiché il rapporto su GPT-4 non indica le dimensioni, considera non verificato qualsiasi numero di parametri attribuito a GPT-4.

## Eseguire un modello in locale o chiamare una distribuzione ospitata

Esistono due modi per lavorare con un modello linguistico:

* **Modello locale**: Il modello viene eseguito sul tuo computer. Il [notebook di esempio](GPT-PyTorch.ipynb) di questa lezione segue questo approccio: scarica [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), un piccolo modello aperto (362 milioni di parametri, licenza Apache-2.0) addestrato a prevedere la parola successiva di un testo e lo esegue con la libreria `transformers` Hugging Face. L'originale GPT di OpenAI ("GPT-1", 2018) è il punto di partenza storico, ma è troppo piccolo per seguire le istruzioni del notebook. Non servono un account Azure, un abbonamento o una chiave API.
* **Modello ospitato**: Un servizio cloud esegue il modello per te. In Microsoft Foundry crei una *distribuzione* (un endpoint del modello con un nome) nel tuo abbonamento Azure e lo richiami per nome. Questo approccio è facoltativo, richiede un abbonamento Azure e può comportare dei costi. Il servizio ritira i modelli secondo un [calendario di ritiro pubblicato](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), quindi un modello di cui hai letto in un articolo o in un tutorial meno recente potrebbe non essere più disponibile. Controlla quale modello e versione usa la tua distribuzione e quando verrà ritirato.

Opzioni aggiuntive: esegui un piccolo modello sul tuo computer con [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), oppure prova una distribuzione ospitata con [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Ingegneria dei prompt

Poiché GPT è stato addestrato su enormi quantità di dati per comprendere il linguaggio e il codice, genera output in risposta agli input (prompt). I prompt sono input o query rivolti a GPT, con cui si forniscono ai modelli istruzioni sui compiti da svolgere. Per ottenere il risultato desiderato, occorre formulare il prompt nel modo più efficace, scegliendo le parole, i formati, le frasi o persino i simboli giusti. Questo approccio è chiamato [ingegneria dei prompt](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[Questa documentazione](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) fornisce ulteriori informazioni sull'ingegneria dei prompt.

## ✍️ Notebook di esempio: [Sperimentare con un modello in stile GPT](GPT-PyTorch.ipynb)

Puoi continuare a imparare con i seguenti notebook:

* [Generazione di testo con un piccolo modello in stile GPT e Hugging Face Transformers](GPT-PyTorch.ipynb)

## Conclusione

I nuovi modelli linguistici generali preaddestrati non si limitano a modellare la struttura del linguaggio, ma contengono anche enormi quantità di linguaggio naturale. Possono quindi essere usati efficacemente per risolvere alcuni compiti di NLP in modalità zero-shot o few-shot.

## [Quiz conclusivo](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->