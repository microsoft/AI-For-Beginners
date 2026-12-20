# Reti multimodali

Dopo il successo dei modelli transformer nella risoluzione di attività di NLP, architetture simili sono state applicate alla visione artificiale. I modelli multimodali combinano diversi tipi di dati, come immagini e testo. Questa lezione introduce CLIP, che abbina immagini e testo, e poi i generatori che creano immagini a partire dal testo: DALL·E (un modello ritirato, conservato a scopo storico) e i modelli di generazione di immagini da testo ospitati che lo hanno sostituito.

## Pre-addestramento contrastivo linguaggio-immagine (CLIP)

L'idea principale di CLIP è poter confrontare prompt testuali con un'immagine e determinare quanto l'immagine corrisponda al prompt.

![CLIP usa codificatori separati per immagini e testo per confrontare rappresentazioni abbinate](../../../../../translated_images/it/clip-arch.b3dbf20b4e8ed8be.webp)

> *Immagine tratta da [il post sul blog di CLIP di OpenAI](https://openai.com/index/clip/)*

Il modello viene addestrato su immagini ottenute da Internet e sulle relative didascalie. Per ogni batch, prendiamo N coppie di (immagine e testo), e le convertiamo in rappresentazioni vettoriali I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Queste rappresentazioni vengono poi abbinate tra loro. La funzione di perdita è definita in modo da massimizzare la similarità coseno tra i vettori corrispondenti a una coppia (ad es. I<sub>i</sub> e T<sub>i</sub>), e minimizzare la similarità coseno tra tutte le altre coppie. Per questo questo approccio si chiama **contrastivo**.

Il modello e la libreria CLIP sono disponibili nel [repository GitHub di OpenAI](https://github.com/openai/CLIP). L'approccio è descritto nel [post sul blog di CLIP di OpenAI](https://openai.com/index/clip/), e più dettagliatamente nell'articolo [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

Una volta preaddestrato questo modello, possiamo fornirgli immagini e prompt testuali per ottenere punteggi di similarità. Applicando la softmax ai punteggi si ottengono valori relativi per i candidati forniti, non probabilità calibrate che una descrizione sia vera. I punteggi e le predizioni dipendono dai prompt e dalle alternative scelte. CLIP può essere usato per diverse attività:

**Classificazione delle immagini**

Supponiamo di dover classificare immagini tra, per esempio, gatti, cani ed esseri umani. In questo caso, possiamo fornire al modello un'immagine e una serie di prompt testuali: "*la foto di un gatto*", "*la foto di un cane*", "*la foto di una persona*". Scegli il prompt con il punteggio di similarità più alto, ricordando che la descrizione corretta potrebbe non essere tra le opzioni.

![Lo stesso diagramma di CLIP: ogni immagine viene valutata rispetto a tutti i prompt testuali in una griglia; per la classificazione si sceglie il punteggio più alto nella riga di un'immagine](../../../../../translated_images/it/clip-class.3af42ef0b2b19369.webp)

> *Immagine tratta da [il post sul blog di CLIP di OpenAI](https://openai.com/index/clip/)*

**Ricerca di immagini basata sul testo**

Possiamo anche fare il contrario. Se abbiamo una raccolta di immagini, possiamo fornire al modello la raccolta e un prompt testuale: otterremo così l'immagine più simile a un determinato prompt.

## ✍️ Esempio: [Usare CLIP per la classificazione e la ricerca di immagini](Clip.ipynb)

Apri il [Clip.ipynb](Clip.ipynb) notebook per vedere CLIP in azione.

## Generazione di immagini con VQGAN+CLIP

CLIP può essere usato anche per la **generazione di immagini** a partire da un prompt testuale. Per farlo, ci serve un **modello generativo** in grado di generare immagini a partire da un input vettoriale. Uno di questi modelli si chiama [VQGAN](https://compvis.github.io/taming-transformers/) (GAN quantizzata vettorialmente).

L'approccio VQGAN combina un codificatore e un decodificatore convoluzionali per immagini con un **codebook**, insieme di parti di immagini riutilizzabili. Durante l'addestramento, un **discriminatore** basato su patch aiuta il decodificatore a produrre dettagli realistici. Il discriminatore è una rete che valuta se ogni patch di un'immagine sembra reale. Un transformer autoregressivo impara poi a predire sequenze di voci del codebook: è così che il lavoro originale genera nuove immagini. Un'ottimizzazione separata guidata da CLIP può usare il decodificatore senza campionare da quel transformer.

Scopri di più su VQGAN nel [sito web Taming Transformers](https://compvis.github.io/taming-transformers/) .

Né VQGAN né una GAN convenzionale garantiscono un'immagine coerente per ogni input. La guida di CLIP offre un modo per orientare la generazione verso una descrizione testuale, senza garantire che il risultato le corrisponda.

![Un generatore produce un'immagine che CLIP confronta con un prompt testuale; il confronto guida l'ottimizzazione](../../../../../translated_images/it/vqgan.5027fe05051dfa31.webp)

Per generare un'immagine corrispondente a un prompt testuale, partiamo da un vettore di codifica casuale che viene passato a VQGAN per produrre un'immagine. CLIP viene quindi usato per ottenere una funzione di perdita che indica quanto l'immagine corrisponda al prompt testuale. L'obiettivo è minimizzare questa perdita, usando la retropropagazione per modificare i parametri del vettore di input.

Una libreria che implementava VQGAN+CLIP era [Pixray](https://github.com/pixray/pixray). Il suo ramo principale non è cambiato dal 2022, quindi consideralo un esempio storico, non uno strumento da cui iniziare.

![Immagine prodotta da Pixray](../../../../../translated_images/it/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Immagine prodotta da Pixray](../../../../../translated_images/it/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Immagine prodotta da Pixray](../../../../../translated_images/it/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Immagine generata dal prompt *ritratto ad acquerello ravvicinato di un giovane insegnante di letteratura con un libro* | Immagine generata dal prompt *ritratto a olio ravvicinato di una giovane insegnante di informatica con un computer* | Immagine generata dal prompt *ritratto a olio ravvicinato di un anziano insegnante di matematica davanti a una lavagna*

> Immagini dalla raccolta **Insegnanti artificiali** di [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (ritirato) e ciò che lo ha sostituito

DALL·E è stata la prima famiglia di modelli di generazione di immagini da testo di OpenAI a diventare ampiamente nota. È **ritirato**, e oggi non è possibile eseguirlo. Vale comunque la pena conoscerlo per ragioni storiche, perché le due versioni usavano idee diverse.

* **DALL·E 1** ([annuncio](https://openai.com/index/dall-e/)) era una versione di GPT-3 con 12 miliardi di parametri. Leggeva il testo e l'immagine come un unico flusso di token, quindi poteva continuare un prompt testuale con i token di un'immagine.
* **DALL·E 2** ([annuncio](https://openai.com/index/dall-e-2/)) usava un **modello di diffusione** guidato da embedding di immagini CLIP invece che da un unico flusso di token. Un modello di diffusione parte da rumore casuale e lo rimuove passo dopo passo. Consulta la [descrizione della ricerca degli autori](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

La pagina di [deprecazioni](https://developers.openai.com/api/docs/deprecations) (consultata l'11/12/2026) elenca `dall-e-2` e `dall-e-3` con una data di disattivazione del 12 maggio 2026 e rimanda alla guida alla generazione di immagini come sostituzione. L'elenco di Microsoft Learn dei [modelli venduti direttamente da Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (consultato l'11/12/2026) non include più alcun modello DALL·E. Non siamo riusciti a verificare quando DALL·E 1 abbia smesso di essere disponibile.

### Gli attuali modelli di generazione di immagini da testo

In Microsoft Foundry, i modelli di generazione di immagini da testo provengono ora principalmente da due famiglie: i modelli **gpt-image** di OpenAI e quelli **MAI-Image** di Microsoft. La pagina di Learn citata sopra elenca i modelli gpt-image, mentre il laboratorio facoltativo sui [modelli di immagini MAI](../../4-ComputerVision/X1-MAIVision/README.md) usa l'API MAI-Image.

In cosa differiscono dagli approcci del 2021 e del 2022? La diffusione, l'idea alla base di DALL·E 2, è ormai una base comune per i generatori di immagini; Microsoft descrive MAI-Image 2.7 come basato sulla diffusione nella sua [scheda del modello](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (il PDF consultato è datato novembre 2026). Non abbiamo trovato una descrizione comparabile dell'architettura dei modelli gpt-image, quindi non ne formuliamo una. Due differenze pratiche sono più facili da verificare: i modelli attuali possono anche **modificare** un'immagine fornita da te e si usano come servizio ospitato con una propria distribuzione, anziché eseguendo il modello in autonomia.

I nomi e le date dei modelli cambiano rapidamente: questa tabella è un'istantanea, non una raccomandazione. Consulta il [programma di ritiro dei modelli di Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) prima di usare un modello.

**Modelli di immagini a dicembre 2026** (Microsoft Learn, consultato l'11/12/2026)

| Modello | Stato | Data di ritiro |
|---|---|---|
| gpt-image-1 | Anteprima | 2026-10-28 (già ritirato) |
| gpt-image-1-mini | Disponibilità generale | 2027-04-07 |
| gpt-image-1.5 | Disponibilità generale | 2027-06-16 |
| gpt-image-2 | Disponibilità generale | 2027-10-21 |
| gpt-image-2.5-flare | Disponibilità generale | 2027-09-09 |
| gpt-image-2.5-sunburst | Disponibilità generale | 2027-09-09 |
| MAI-Image-2.6 e 2.6-Flash | Disponibilità generale nel programma di ritiro, anteprima nella pagina dei modelli | 2027-05-01 |
| MAI-Image-2.7 e 2.7-Flash | Anteprima | non elencato |

Le date delle API di OpenAI possono differire da quelle di Azure. Per esempio, la pagina delle deprecazioni di OpenAI elenca `gpt-image-2` con una data di disattivazione del 10 febbraio 2027, precedente alla data Azure riportata sopra. Controlla sempre la piattaforma che userai. Inoltre, non siamo riusciti a verificare se ogni modello sia accessibile ai nuovi utenti o richieda una registrazione; la [pagina di accesso limitato](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) specifica che la registrazione è necessaria solo per i modelli contrassegnati come ad accesso limitato.

### Da testo a video

I modelli possono anche generare brevi video a partire dal testo. Sora di OpenAI è il più noto. L' [articolo della guida](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (consultato l'11/12/2026) afferma che le esperienze web e app di Sora sono state interrotte il 26 aprile 2026 e che l'API Sora è stata dismessa il 24 settembre 2026. La stessa pagina delle deprecazioni elenca `sora-2` senza un sostituto diretto. Eppure, il giorno stesso, la pagina dei modelli di Microsoft Learn descriveva ancora `sora-2` come «in anteprima» e non siamo riusciti a verificare la data di disattivazione su Azure. Poiché le fonti non concordano, questa lezione non usa né consiglia un modello video.

## Immagini del 2023

Queste tre immagini sono state realizzate nel giugno 2023 con DALL·E 2, ormai ritirato. Mostrano cosa potevano fare allora i generatori di immagini; se vuoi ripetere l'esperimento, usa un modello attuale.

![Ritratto ad acquerello ravvicinato di un giovane insegnante di letteratura con un libro](../../../../../translated_images/it/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Ritratto a olio ravvicinato di una giovane insegnante di informatica con un computer](../../../../../translated_images/it/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Ritratto a olio di un anziano insegnante di matematica in piedi davanti a una lavagna](../../../../../translated_images/it/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
Giugno 2023, DALL·E 2 (ritirato). Prompt: *ritratto ad acquerello ravvicinato di un giovane insegnante di letteratura con un libro* | Giugno 2023, DALL·E 2 (ritirato). Prompt: *ritratto a olio ravvicinato di una giovane insegnante di informatica con un computer* | Giugno 2023, DALL·E 2 (ritirato). Prompt: *ritratto a olio ravvicinato di un anziano insegnante di matematica davanti a una lavagna*

Le immagini generate possono riflettere distorsioni presenti nei dati di addestramento o rappresentare in modo errato persone e dettagli. Valuta i risultati in base all'uso previsto, informa le persone quando un'immagine è generata dall'IA e non considerare i contenuti generati come prove.

## Provare un modello di generazione di immagini da testo ospitato

Se vuoi generare e modificare immagini con un modello ospitato attuale, consulta il laboratorio facoltativo sui [modelli di immagini MAI](../../4-ComputerVision/X1-MAIVision/README.md). Richiede un account Azure, ha un costo per immagine ed è stato testato dal vivo su un modello l'11/12/2026.

## Riferimenti

* Articolo su VQGAN: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* Articolo su CLIP: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->