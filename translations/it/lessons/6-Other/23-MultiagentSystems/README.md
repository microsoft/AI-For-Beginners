# Sistemi multi-agente

Uno dei possibili modi per ottenere intelligenza è il cosiddetto approccio **emergente** (o **sinergico**) approccio, basato sul fatto che il comportamento combinato di molti agenti relativamente semplici può produrre un comportamento complessivo più complesso (o intelligente) del sistema nel suo insieme. In teoria, ciò si basa sui principi di [Intelligenza collettiva](https://en.wikipedia.org/wiki/Collective_intelligence), [Emergentismo](https://en.wikipedia.org/wiki/Emergentism) e [Cibernetica evolutiva](https://en.wikipedia.org/wiki/Global_brain), secondo i quali i sistemi di livello superiore acquisiscono una sorta di valore aggiunto quando sono composti correttamente da sistemi di livello inferiore (il cosiddetto *principio della transizione metasistemica*).

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/45)

La direzione dei **sistemi multi-agente** è emersa nell'IA negli anni '90 in risposta alla crescita di Internet e dei sistemi distribuiti. Uno dei classici manuali di IA, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), esamina l'IA classica dal punto di vista dei sistemi multi-agente.

Al centro dell'approccio multi-agente c'è il concetto di **agente** - un'entità che vive in un **ambiente**, che può percepire e su cui può agire. È una definizione molto ampia, e gli agenti possono essere di molti tipi e classificazioni diversi:

* In base alla capacità di ragionamento:
   - **Reattivi** gli agenti hanno solitamente un comportamento semplice di tipo richiesta-risposta
   - **Deliberativi** gli agenti ricorrono a una qualche forma di ragionamento logico e/o a capacità di pianificazione
* In base al luogo in cui l'agente esegue il proprio codice:
   - **Statici** gli agenti operano su un nodo di rete dedicato
   - **Mobili** gli agenti possono spostare il proprio codice tra nodi di rete
* In base al comportamento:
   - **Gli agenti passivi** non hanno obiettivi specifici. Possono reagire a stimoli esterni, ma non avviano autonomamente alcuna azione. 
   - **Gli agenti attivi** hanno obiettivi che perseguono
   - **Gli agenti cognitivi** implicano pianificazione e ragionamento complessi

Oggi i sistemi multi-agente sono utilizzati in numerose applicazioni:

* Nei giochi, molti personaggi non giocanti impiegano una qualche forma di IA e possono essere considerati agenti intelligenti
* Nella produzione video, il rendering di scene 3D complesse con folle viene in genere realizzato tramite simulazioni multi-agente
* Nella modellazione dei sistemi, l'approccio multi-agente viene usato per simulare il comportamento di un modello complesso. Per esempio, è stato usato con successo per prevedere la diffusione mondiale del COVID-19. Un approccio simile può essere usato per modellare il traffico cittadino e osservare come reagisce ai cambiamenti delle regole stradali.
* Nei sistemi di automazione complessi, ogni dispositivo può agire come agente indipendente, rendendo l'intero sistema meno monolitico e più robusto.

Non approfondiremo a lungo i sistemi multi-agente, ma consideriamo un esempio di **modellazione multi-agente**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) è un ambiente di modellazione multi-agente basato su una versione modificata del linguaggio [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) di programmazione. Questo linguaggio è stato sviluppato per insegnare ai bambini i concetti di programmazione e consente di controllare un agente chiamato **tartaruga**, che può muoversi lasciando una traccia. Ciò permette di creare figure geometriche complesse, un modo molto visivo per comprendere il comportamento di un agente.

In NetLogo possiamo creare molte tartarughe usando il `create-turtles` comando. Possiamo quindi ordinare a tutte le tartarughe di eseguire determinate azioni (nell'esempio seguente, ogni tartaruga avanza di 10 passi):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Naturalmente, non è interessante se tutte le tartarughe fanno la stessa cosa, quindi possiamo raggrupparle `ask` gruppi di tartarughe, ad esempio quelle che si trovano nelle vicinanze di un determinato punto. Possiamo anche creare tartarughe di diverse *razze* usando il `breed [cats cat]` comando. Qui `cat` è il nome di una razza; occorre specificare sia la forma singolare sia quella plurale, perché per chiarezza comandi diversi usano forme diverse.

> ✅ Non ci soffermeremo sull'apprendimento del linguaggio NetLogo in sé: puoi consultare la brillante risorsa [Dizionario interattivo per principianti di NetLogo](https://ccl.northwestern.edu/netlogo/bind/) se ti interessa saperne di più.

Puoi [scaricare](https://ccl.northwestern.edu/netlogo/download.shtml) e installare NetLogo per provarlo.

### Libreria dei modelli

Un grande vantaggio di NetLogo è che include una libreria di modelli funzionanti che puoi provare. Vai a **File &rightarrow; Libreria dei modelli**, e potrai scegliere tra molte categorie di modelli.

<img alt="NetLogo Models Library" src="../../../../../translated_images/it/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Schermata della libreria dei modelli, di Dmitry Soshnikov

Puoi aprire uno dei modelli, ad esempio **Biologia &rightarrow; Volo in stormo**.

### Principi fondamentali

Dopo aver aperto il modello, viene visualizzata la schermata principale di NetLogo. Ecco un modello di esempio che descrive la popolazione di lupi e pecore in presenza di risorse limitate: l'erba (erba).

![Schermata principale di NetLogo](../../../../../translated_images/it/NetLogo-Main.32653711ec1a01b3.webp)

> Schermata di Dmitry Soshnikov

In questa schermata puoi vedere:

* La sezione **Interfaccia** che contiene:
  - Il campo principale, dove vivono tutti gli agenti
  - Diversi controlli: pulsanti, cursori ecc.
  - Grafici che puoi usare per visualizzare i parametri della simulazione
* La scheda **Codice** che contiene l'editor in cui puoi scrivere programmi NetLogo

Nella maggior parte dei casi, l'interfaccia include un pulsante **Setup** , che inizializza lo stato della simulazione, e un pulsante **Go** che avvia l'esecuzione. Questi pulsanti sono gestiti dai corrispondenti gestori nel codice, che hanno questo aspetto:

```netlogo
to go
...
end
```

Il mondo di NetLogo è composto dai seguenti oggetti:

* **Agenti** (tartarughe) che possono muoversi sul campo e fare qualcosa. Per impartire comandi agli agenti si usa la sintassi `ask turtles [...]` e il codice tra parentesi viene eseguito da tutti gli agenti in *modalità tartaruga*.
* **Patch** sono aree quadrate del campo in cui vivono gli agenti. Puoi fare riferimento a tutti gli agenti presenti sulla stessa patch oppure modificare i colori delle patch e alcune altre proprietà. Puoi anche usare `ask patches` per eseguire un'azione.
* **Osservatore** è un agente unico che controlla il mondo. Tutti i gestori dei pulsanti vengono eseguiti in *modalità osservatore*.

> **Nota:** In NetLogo, `ask` impartisce i comandi a ogni agente di un gruppo (come tutte le tartarughe) una alla volta, in ordine casuale, non tutte contemporaneamente. L'ordine può influire sui risultati (consulta la [guida alla programmazione di NetLogo](https://docs.netlogo.org/programming.html#ask)). Ciononostante, basta scrivere un po' di codice per i singoli agenti per creare comportamenti complessi nell'intera simulazione.

### Volo in stormo

Come esempio di comportamento multi-agente, consideriamo il **[volo in stormo](https://en.wikipedia.org/wiki/Flocking_(behavior))**. Il volo in stormo è uno schema complesso, molto simile al modo in cui volano gli stormi di uccelli. Osservandoli volare, si potrebbe pensare che seguano una sorta di algoritmo collettivo o che possiedano una qualche forma di *intelligenza collettiva*. Tuttavia, questo comportamento complesso emerge quando ogni singolo agente (in questo caso, un *uccello*) osserva soltanto alcuni altri agenti a breve distanza e segue tre semplici regole:

* **Allineamento** - dirige la propria traiettoria verso la direzione media degli agenti vicini
* **Coesione** - cerca di dirigersi verso la posizione media dei vicini (*attrazione a lungo raggio*)
* **Separazione** - quando si avvicina troppo ad altri uccelli, cerca di allontanarsi (*repulsione a corto raggio*)

Puoi eseguire l'esempio del volo in stormo e osservarne il comportamento. Puoi anche modificare parametri come il *grado di separazione*, o il *raggio visivo*, che definisce quanto lontano può vedere ogni uccello. Nota che, se riduci il raggio visivo a 0, tutti gli uccelli diventano ciechi e il volo in stormo si interrompe. Se riduci la separazione a 0, tutti gli uccelli si dispongono in una linea retta.

> ✅ Passa alla scheda **Codice** e osserva dove sono implementate nel codice le tre regole del volo in stormo: (allineamento, coesione e separazione) . Nota che facciamo riferimento solo agli agenti che si trovano nel campo visivo.

### Altri modelli da provare

Ci sono altri modelli interessanti con cui puoi sperimentare:

* **Arte &rightarrow; Fuochi d'artificio** mostra come un fuoco d'artificio possa essere considerato un comportamento collettivo di singoli flussi di scintille
* **Scienze sociali &rightarrow; Traffico semplice** e **Scienze sociali &rightarrow; Traffico su griglia** mostrano un modello del traffico cittadino su una griglia 1D e 2D, con o senza semafori. Ogni auto nella simulazione segue queste regole:
   - Se lo spazio davanti è libero, accelera (fino a una velocità massima prestabilita)
   - Se rileva un ostacolo davanti, frena (e puoi regolare la distanza a cui il conducente riesce a vedere)
* **Scienze sociali &rightarrow; Festa** mostra come le persone si raggruppano durante un cocktail party. Puoi trovare la combinazione di parametri che porta all'aumento più rapido della felicità del gruppo.

Come mostrano questi esempi, le simulazioni multi-agente possono essere un modo molto utile per comprendere il comportamento di un sistema complesso composto da individui che seguono una logica uguale o simile. Possono anche essere usate per controllare agenti virtuali, come gli [NPC](https://en.wikipedia.org/wiki/NPC) nei videogiochi o gli agenti in mondi animati 3D.

## Agenti deliberativi

Gli agenti descritti sopra sono molto semplici: reagiscono ai cambiamenti dell'ambiente usando una sorta di algoritmo. Sono quindi **agenti reattivi**. Tuttavia, a volte gli agenti sono in grado di ragionare e pianificare le proprie azioni; in tal caso sono detti **deliberativi**.

Un esempio ipotetico è un agente personale a cui viene chiesto di pianificare un viaggio. Potrebbe contattare altri agenti che è autorizzato a usare, come quelli di compagnie aeree e hotel, per trovare voli disponibili e prezzi degli hotel e cercare di negoziare un buon prezzo. Prima di prenotare o pagare qualsiasi cosa, dovrebbe mostrare il piano al suo proprietario e attendere un'approvazione esplicita. L'accesso e le azioni dovrebbero limitarsi a ciò che è necessario per il compito.

Per farlo, gli agenti devono **comunicare**. Per comunicare con successo, hanno bisogno di:

* Alcuni **linguaggi standard per lo scambio di conoscenze**, come [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) e [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Questi linguaggi sono progettati sulla base della [teoria degli atti linguistici](https://en.wikipedia.org/wiki/Speech_act).
* Questi linguaggi dovrebbero inoltre includere alcuni **protocolli di negoziazione**, basati su diversi **tipi di asta**.
* Un' **ontologia condivisa** da utilizzare, affinché si riferiscano agli stessi concetti conoscendone la semantica
* Un modo per **scoprire** cosa possono fare i diversi agenti, basato anch'esso su una qualche forma di ontologia

Gli agenti deliberativi sono molto più complessi di quelli reattivi perché non si limitano a reagire ai cambiamenti dell'ambiente: devono anche essere in grado di *avviare* azioni. Una delle architetture proposte per gli agenti deliberativi è la cosiddetta architettura Belief-Desire-Intention (BDI) agente:

* **Credenze** costituiscono un insieme di conoscenze sull'ambiente di un agente. Possono essere strutturate come una base di conoscenze o un insieme di regole che l'agente può applicare a una situazione specifica nell'ambiente.
* **Desideri** definiscono ciò che un agente vuole fare, cioè i suoi obiettivi. Per esempio, l'obiettivo dell'agente assistente personale descritto sopra è pianificare un viaggio che il suo proprietario approvi, mentre quello di un agente alberghiero è massimizzare il profitto.
* **Intenzioni** sono azioni specifiche che un agente pianifica per raggiungere i propri obiettivi. Le azioni in genere modificano l'ambiente e comportano la comunicazione con altri agenti.

Sono disponibili alcune piattaforme per creare sistemi multi-agente, come [JADE](https://jade.tilab.com/). [Questo articolo](https://arxiv.org/pdf/2007.08961) offre una rassegna delle piattaforme multi-agente, insieme a una breve storia dei sistemi multi-agente e dei loro diversi scenari d'uso.

## Conclusione

I sistemi multi-agente possono assumere forme molto diverse ed essere utilizzati in molte applicazioni differenti. 
Tendono tutti a concentrarsi sul comportamento più semplice dei singoli agenti e ottengono comportamenti più complessi del sistema nel suo insieme grazie all' **effetto sinergico**.

## 🚀 Sfida

Porta questa lezione nel mondo reale e prova a ideare un sistema multi-agente in grado di risolvere un problema. Per esempio, cosa dovrebbe fare un sistema multi-agente per ottimizzare il percorso di uno scuolabus? Come potrebbe funzionare in una panetteria?

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Ripasso e studio autonomo

Esamina l'uso di questo tipo di sistema nell'industria. Scegli un settore, come quello manifatturiero o dei videogiochi, e scopri come i sistemi multi-agente possono essere usati per risolvere problemi specifici.

## [Esercizio su NetLogo](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->