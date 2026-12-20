# Introduzione all’IA

![Riassunto dei contenuti dell’introduzione all’IA in uno scarabocchio](../../../../translated_images/it/ai-intro.bf28d1ac4235881c.webp)

> Sketchnote di [Tomomi Imura](https://twitter.com/girlie_mac)

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Intelligenza artificiale** (in breve IA) è un’entusiasmante disciplina scientifica che studia come possiamo far sì che i computer mostrino un comportamento intelligente, ad esempio svolgendo le attività che gli esseri umani sanno fare bene.

Originariamente, i computer furono inventati da [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) per eseguire operazioni sui numeri seguendo una procedura ben definita: un algoritmo. I computer moderni, sebbene siano molto più avanzati del modello originale proposto nel XIX secolo, seguono ancora la stessa idea di calcoli controllati. È quindi possibile programmare un computer affinché faccia qualcosa, se conosciamo la sequenza esatta di passaggi da seguire per raggiungere l’obiettivo.

![Foto di una persona](../../../../translated_images/it/dsh_age.d212a30d4e54fb5f.webp)

> Foto di [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Stimare l’età di una persona da una fotografia è difficile da esprimere come un insieme completo di regole esplicite. Una stima può essere errata o distorta, quindi non va considerata come l’età verificata di una persona.

---

Esistono tuttavia attività per le quali è difficile scrivere regole complete. Consideriamo la stima dell’età di una persona a partire da una fotografia. Invece di scrivere regole a mano, un computer può imparare da molte fotografie corredate dall’età corretta. Questo approccio si chiama **apprendimento automatico**, e lo incontrerai più avanti in questa lezione. Le sue stime possono comunque essere imprecise.

✅ Pensa ad alcune attività che potresti affidare a un computer e che trarrebbero vantaggio dall’IA. Considera i settori della finanza, della medicina e delle arti: in che modo beneficiano oggi dell’IA?

## IA debole e IA forte

IA debole | IA forte
---------------------------------------|-------------------------------------
L’IA debole si riferisce a sistemi di IA progettati e addestrati per un’attività specifica o per un insieme ristretto di attività.|L’IA forte, o intelligenza artificiale generale (AGI), si riferisce a sistemi di IA dotati di intelligenza e capacità di comprensione paragonabili a quelle umane.
Questi sistemi di IA possono svolgere le attività per cui sono stati creati o addestrati, spesso molto bene, ma questo da solo non dimostra che possiedano un’intelligenza generale paragonabile a quella umana.|Le definizioni variano, ma in genere l’AGI si riferisce alla capacità di apprendere e svolgere un’ampia gamma di attività intellettuali. La coscienza è una questione distinta e dibattuta, non un requisito condiviso.
Tra gli esempi di IA debole figurano assistenti virtuali come Siri o Alexa, algoritmi di raccomandazione usati dai servizi di streaming e chatbot progettati per specifiche attività di assistenza clienti.|Raggiungere l’IA forte è un obiettivo a lungo termine della ricerca sull’IA e richiederebbe lo sviluppo di sistemi capaci di ragionare, apprendere, comprendere e adattarsi a un’ampia gamma di attività e contesti.
L’IA debole è altamente specializzata e non possiede capacità cognitive simili a quelle umane né capacità generali di risoluzione dei problemi al di fuori del suo ambito ristretto.|L’IA forte è attualmente un concetto teorico e nessun sistema di IA ha raggiunto questo livello di intelligenza generale.

Per saperne di più, consulta **[Intelligenza artificiale generale](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## La definizione di intelligenza e il test di Turing

Uno dei problemi quando si tratta del termine **[intelligenza](https://en.wikipedia.org/wiki/Intelligence)** è che non esiste una definizione chiara di questo termine. Si può sostenere che l’intelligenza sia connessa al **pensiero astratto**, o alla **consapevolezza di sé**, ma non possiamo definirla adeguatamente.

![Foto di un gatto](../../../../translated_images/it/photo-cat.8c8e8fb760ffe457.webp)

> [Foto](https://unsplash.com/photos/75715CVEJhI) di [Amber Kipp](https://unsplash.com/@sadmax) da Unsplash

Per vedere l’ambiguità del termine *intelligenza*, prova a rispondere a questa domanda: «Un gatto è intelligente?». Persone diverse tendono a dare risposte diverse, poiché non esiste un test universalmente accettato per dimostrare se l’affermazione sia vera o falsa. E se pensi che esista, prova a far fare un test del QI al tuo gatto...

✅ Dedica un minuto a riflettere su come definisci l’intelligenza. Un corvo che sa risolvere un labirinto e procurarsi del cibo è intelligente? E un bambino?

---

Quando si parla di AGI, i ricercatori valutano come misurare le capacità di un sistema. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) propose un gioco dell’imitazione, oggi comunemente chiamato **[Test di Turing](https://en.wikipedia.org/wiki/Turing_test)**. In una delle sue versioni, un giudice umano cerca, tramite una conversazione testuale, di distinguere un computer da una persona. Il risultato misura le prestazioni in quel contesto; da solo non dimostra né l’intelligenza generale né la coscienza.

> Un chatbot chiamato [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), sviluppato a San Pietroburgo, nel 2014 si avvicinò al superamento del test di Turing ricorrendo a un astuto espediente legato alla sua personalità. Dichiarava fin da subito di essere un ragazzo ucraino di 13 anni, il che avrebbe spiegato la sua mancanza di conoscenze e alcune incongruenze nei testi. Dopo un dialogo di 5 minuti, il bot convinse il 30% dei giudici di essere umano: una percentuale che, secondo Turing, una macchina avrebbe potuto raggiungere entro il 2000. Tuttavia, è importante capire che ciò non indica che abbiamo creato un sistema intelligente o che un sistema informatico abbia ingannato l’interrogatore umano: il sistema non ingannò gli esseri umani, furono invece i creatori del bot a farlo.!

✅ Ti è mai capitato di essere ingannato da un chatbot e credere di parlare con una persona? Come ti ha convinto?

## Diversi approcci all’IA

Se vogliamo che un computer si comporti come un essere umano, dobbiamo in qualche modo modellare al suo interno il nostro modo di pensare. Di conseguenza, dobbiamo cercare di capire che cosa rende intelligente un essere umano.

> Per poter programmare l’intelligenza in una macchina, dobbiamo capire come funzionano i nostri processi decisionali. Se ti soffermi un po’ a esaminare te stesso, ti renderai conto che alcuni processi avvengono a livello inconscio — per esempio, distinguiamo un gatto da un cane senza pensarci — mentre altri richiedono ragionamento.

Esistono due possibili approcci a questo problema:

Approccio top-down (Ragionamento simbolico) | Approccio bottom-up (Reti neurali)
---------------------------------------|-------------------------------------
Un approccio top-down modella il modo in cui una persona ragiona per risolvere un problema. Consiste nell’estrarre **conoscenze** da una persona e rappresentarle in una forma leggibile dal computer. Dobbiamo anche sviluppare un modo per modellare il **ragionamento** all’interno di un computer. | Un approccio bottom-up modella la struttura del cervello umano, composto da un enorme numero di semplici unità chiamate **neuroni**. Ogni neurone agisce come una media ponderata dei suoi input e possiamo addestrare una rete di neuroni a risolvere problemi utili fornendole **dati di addestramento**.

Esistono anche altri possibili approcci all’intelligenza:

* Un approccio **emergentista**, **sinergico** o **multi-agente** si basa sul fatto che un comportamento intelligente complesso può emergere dall’interazione di un gran numero di agenti semplici. Secondo la [cibernetica evolutiva](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics), l’intelligenza può *emergere* da comportamenti più semplici e reattivi attraverso un processo di *transizione metasistemica*.

* Un **approccio evolutivo**, o **algoritmo genetico** è un processo di ottimizzazione basato sui principi dell’evoluzione.

Esamineremo questi approcci più avanti nel corso, ma per ora ci concentreremo sulle due direzioni principali: top-down e bottom-up.

### L’approccio top-down

Con un approccio **top-down**, cerchiamo di modellare il nostro ragionamento. Poiché possiamo seguire i nostri pensieri mentre ragioniamo, possiamo provare a formalizzare questo processo e a programmarlo nel computer. Questo si chiama **ragionamento simbolico**.

Le persone tendono ad avere in mente alcune regole che guidano i loro processi decisionali. Per esempio, quando un medico formula una diagnosi, può accorgersi che una persona ha la febbre e dedurne la possibile presenza di un’infiammazione. Applicando un ampio insieme di regole a un problema specifico, il medico può arrivare a una diagnosi definitiva.

Questo approccio si basa molto sulla **rappresentazione della conoscenza** e sul **ragionamento**. Estrarre conoscenze da un esperto umano può essere difficile, perché le persone non sempre sanno spiegare ogni passaggio di una decisione. Per attività come stimare l’età da una fotografia, scrivere un insieme di regole completo e affidabile può essere particolarmente difficile.

### Approccio bottom-up

In alternativa, possiamo provare a modellare gli elementi più semplici del nostro cervello: un neurone. Possiamo costruire nel computer una cosiddetta **rete neurale artificiale** e poi cercare di insegnarle a risolvere problemi fornendole degli esempi. Questo processo è simile al modo in cui un neonato impara a conoscere ciò che lo circonda attraverso l’osservazione.

✅ Fai una piccola ricerca su come imparano i neonati. Quali sono gli elementi fondamentali del cervello di un neonato?

> | E il ML?         |      |
> |--------------|-----------|
> | La parte dell’intelligenza artificiale che si basa sull’apprendimento del computer per risolvere un problema a partire da alcuni dati si chiama **apprendimento automatico**. In questo corso non tratteremo l’apprendimento automatico classico: ti rimandiamo a un corso separato, [Apprendimento automatico per principianti](http://aka.ms/ml-beginners) . |   ![Apprendimento automatico per principianti](../../../../translated_images/it/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Breve storia dell’IA

L’intelligenza artificiale è nata come campo di studio a metà del XX secolo. Inizialmente prevaleva l’approccio del ragionamento simbolico, che portò a diversi importanti successi, come i sistemi esperti: programmi informatici in grado di agire da esperti in alcuni ambiti circoscritti. Ben presto, tuttavia, fu chiaro che questo approccio non era facilmente scalabile. Estrarre le conoscenze da un esperto, rappresentarle in un computer e mantenere accurata la base di conoscenze si rivelò un compito molto complesso e, in molti casi, troppo costoso per essere pratico. Questo portò al cosiddetto [inverno dell’IA](https://en.wikipedia.org/wiki/AI_winter) negli anni Settanta.

<img alt="Brief History of AI" src="../../../../translated_images/it/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

Con il passare del tempo, le risorse informatiche sono diventate meno costose e sono stati resi disponibili più dati, così gli approcci basati sulle reti neurali hanno iniziato a ottenere risultati eccellenti rispetto agli esseri umani in molti ambiti, come la visione artificiale e il riconoscimento vocale. Nell’ultimo decennio, il termine intelligenza artificiale è stato usato soprattutto come sinonimo di reti neurali, perché molti dei successi dell’IA di cui sentiamo parlare si basano su di esse.

Possiamo osservare come siano cambiati gli approcci, per esempio nella creazione di un programma informatico per giocare a scacchi:

* I primi programmi di scacchi si basavano sulla ricerca: il programma cercava esplicitamente di stimare le possibili mosse dell’avversario per un certo numero di mosse successive e selezionava quella ottimale in base alla posizione migliore raggiungibile in poche mosse. Ciò portò allo sviluppo del cosiddetto [algoritmo di potatura alfa-beta](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) di ricerca.
* Le strategie di ricerca funzionano bene verso la fine della partita, quando lo spazio di ricerca è limitato da un numero ridotto di mosse possibili. All’inizio della partita, invece, lo spazio di ricerca è enorme e l’algoritmo può essere migliorato imparando dalle partite già disputate tra giocatori umani. Gli esperimenti successivi si sono avvalsi del cosiddetto [ragionamento basato sui casi](https://en.wikipedia.org/wiki/Case-based_reasoning), in cui il programma cercava nella base di conoscenze situazioni molto simili alla posizione corrente della partita.
* I moderni programmi capaci di battere i giocatori umani si basano sulle reti neurali e sull’ [apprendimento per rinforzo](https://en.wikipedia.org/wiki/Reinforcement_learning), grazie al quale imparano a giocare sfidando a lungo sé stessi e imparando dai propri errori, proprio come fanno gli esseri umani quando imparano a giocare a scacchi. Tuttavia, un programma informatico può giocare molte più partite in molto meno tempo e quindi imparare assai più in fretta.

✅ Fai una piccola ricerca su altri giochi a cui hanno giocato le IA.

Allo stesso modo, possiamo vedere come sia cambiato l’approccio alla creazione di «programmi parlanti» (che potrebbero superare il test di Turing) :

* I primi programmi di questo tipo, come [Eliza](https://en.wikipedia.org/wiki/ELIZA), si basavano su regole grammaticali molto semplici e sulla riformulazione della frase inserita sotto forma di domanda.
* Gli assistenti vocali, come Siri o Alexa, sono sistemi ibridi. Usano reti neurali per convertire il parlato in testo e riconoscere le nostre intenzioni, poi ricorrono a forme di ragionamento o ad algoritmi espliciti per eseguire le azioni richieste. I prodotti in questo settore cambiano rapidamente: Microsoft ha ritirato Cortana nel 2023 e nel 2024, mentre Google ha iniziato a sostituire Google Assistant con Gemini sui telefoni nel settembre 2026.
* I moderni modelli linguistici di grandi dimensioni possono generare dialoghi su molti argomenti. Le applicazioni possono combinarli con strumenti o altri componenti, ma le loro risposte scorrevoli possono comunque essere errate.

<img alt="the Turing test's evolution" src="../../../../translated_images/it/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Immagine di Dmitry Soshnikov, [foto](https://unsplash.com/photos/r8LmVbUKgns) di [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Ricerche recenti sull’IA

La grande crescita recente della ricerca sulle reti neurali è iniziata intorno al 2010, quando hanno cominciato a essere disponibili grandi insiemi di dati pubblici. Un’enorme raccolta di immagini chiamata [ImageNet](https://en.wikipedia.org/wiki/ImageNet), che contiene circa 14 milioni di immagini annotate, ha dato origine alla [ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![Precisione ILSVRC](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

Nel 2012, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) ha dimostrato l’efficacia delle [reti neurali convoluzionali profonde](../4-ComputerVision/07-ConvNets/README.md) per la classificazione di ImageNet. Le CNN erano già state utilizzate per la classificazione delle immagini prima del 2012. Nel 2015, l’architettura ResNet ha ottenuto un ulteriore miglioramento sul benchmark di classificazione di ImageNet ([articolo su ResNet](https://doi.org/10.1109/CVPR.2016.90)).

Da allora, le reti neurali hanno dimostrato prestazioni notevoli in molti compiti:

---

Anno | Confronti riportati con le prestazioni umane nei benchmark
-----|--------
2015 | [Classificazione delle immagini](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Riconoscimento vocale conversazionale](https://arxiv.org/abs/1610.05256)
2018 | [Traduzione automatica](https://arxiv.org/abs/1803.05567) (dal cinese all’inglese)
2020 | [Didascalie per immagini](https://arxiv.org/abs/2009.13682)

Questi confronti si riferiscono a specifici insiemi di dati, metodi di valutazione e compiti; non implicano che un sistema sia all’altezza delle capacità umane in ogni situazione.

I modelli linguistici di grandi dimensioni, come BERT e GPT, vengono addestrati su ampie raccolte di testi e possono essere adattati a compiti più specifici. I loro risultati devono essere valutati, soprattutto quando gli errori possono causare danni. Approfondiremo [l’elaborazione del linguaggio naturale](../5-NLP/README.md) più avanti in questo corso.

## 🚀 Sfida

Fai un giro su Internet per determinare dove, secondo te, l’IA viene utilizzata nel modo più efficace. In un’app di mappe, in un servizio di riconoscimento vocale o in un videogioco? Cerca informazioni su come è stato realizzato il sistema.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Ripasso e studio autonomo

Ripassa la storia dell’IA e dell’apprendimento automatico leggendo [questa lezione](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Scegli un elemento dallo sketchnote in cima a quella lezione o a questa e approfondiscilo per comprendere il contesto culturale che ne ha influenzato l’evoluzione.

**Compito**: [Game Jam](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->