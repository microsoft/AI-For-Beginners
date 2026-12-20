# Rappresentazione della conoscenza e sistemi esperti

![Riepilogo dei contenuti sull’IA simbolica](../../../../translated_images/it/ai-symbolic.715a30cb610411a6.webp)

> Schizzo di [Tomomi Imura](https://twitter.com/girlie_mac)

La ricerca dell’intelligenza artificiale si basa sulla ricerca della conoscenza, per comprendere il mondo in modo simile agli esseri umani. Ma come si può fare?

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Agli albori dell’IA, l’approccio top-down per creare sistemi intelligenti (discusso nella lezione precedente) era popolare. L’idea era estrarre la conoscenza dalle persone e convertirla in una forma leggibile da una macchina, per poi usarla per risolvere automaticamente i problemi. Questo approccio si basava su due grandi idee:

* Rappresentazione della conoscenza
* Ragionamento

## Rappresentazione della conoscenza

Uno dei concetti importanti dell’IA simbolica è la **conoscenza**. È importante distinguere la conoscenza dall’ *informazione* e dai *dati*. Per esempio, si può dire che i libri contengono conoscenza, perché studiandoli si può diventare esperti. Tuttavia, ciò che contengono i libri si chiama in realtà *dati*, e leggendo i libri e integrando questi dati nel nostro modello del mondo, li convertiamo in conoscenza.

> ✅ **La conoscenza** è qualcosa che risiede nella nostra mente e rappresenta la nostra comprensione del mondo. Si acquisisce attraverso un processo attivo di **apprendimento** , che integra le informazioni che riceviamo nel nostro modello attivo del mondo.

Spesso non definiamo la conoscenza in modo rigoroso, ma la mettiamo in relazione con altri concetti affini usando la [Piramide DIKW](https://en.wikipedia.org/wiki/DIKW_pyramid). Comprende i seguenti concetti:

* **Dati** sono qualcosa di rappresentato su supporti fisici, come il testo scritto o le parole pronunciate. I dati esistono indipendentemente dagli esseri umani e possono essere trasmessi tra le persone.
* **Informazione** è il modo in cui interpretiamo i dati nella nostra mente. Per esempio, quando sentiamo la parola *computer*, abbiamo una certa comprensione di ciò che è.
* **Conoscenza** è l’informazione integrata nel nostro modello del mondo. Per esempio, una volta appreso cos’è un computer, iniziamo a farci un’idea di come funziona, quanto costa e a cosa può servire. Questa rete di concetti interconnessi costituisce la nostra conoscenza.
* **Saggezza** è un ulteriore livello della nostra comprensione del mondo e rappresenta la *metaconoscenza*, cioè, per esempio, una certa idea di come e quando usare la conoscenza.

<img src="../../../../translated_images/it/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Immagine [da Wikipedia](https://commons.wikimedia.org/w/index.php?curid=37705247), di Longlivetheux - Opera propria, CC BY-SA 4.0*

Pertanto, il problema della **rappresentazione della conoscenza** consiste nel trovare un modo efficace per rappresentare la conoscenza all’interno di un computer sotto forma di dati, così da renderla utilizzabile automaticamente. Si può pensare a uno spettro:

![Spettro della rappresentazione della conoscenza](../../../../translated_images/it/knowledge-spectrum.b60df631852c0217.webp)

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

* A sinistra troviamo forme molto semplici di rappresentazione della conoscenza, che i computer possono usare efficacemente. La più semplice è quella algoritmica, in cui la conoscenza è rappresentata da un programma per computer. Tuttavia, questo non è il modo migliore di rappresentare la conoscenza, perché non è flessibile. La conoscenza nella nostra mente spesso non è algoritmica.
* A destra troviamo rappresentazioni come il testo in linguaggio naturale. È la forma più potente, ma non può essere usata per il ragionamento automatico.

> ✅ Dedica un minuto a pensare a come rappresenti la conoscenza nella tua mente e la trasformi in appunti. C’è un formato particolare che ti aiuta a ricordare?

## Classificazione delle rappresentazioni della conoscenza nei computer

Possiamo classificare i diversi metodi di rappresentazione della conoscenza nei computer nelle seguenti categorie:

* **Le rappresentazioni a rete** si basano sul fatto che nella nostra mente abbiamo una rete di concetti interconnessi. Possiamo provare a riprodurre reti analoghe in un computer sotto forma di grafo: la cosiddetta **rete semantica**.

1. **Terne Oggetto-Attributo-Valore** oppure **coppie attributo-valore**. Poiché un grafo può essere rappresentato in un computer come un elenco di nodi e archi, possiamo rappresentare una rete semantica con un elenco di terne, contenenti oggetti, attributi e valori. Per esempio, costruiamo le seguenti terne sulle lingue di programmazione:

Oggetto | Attributo | Valore
-------|-----------|------
Python | è | Dynamically-Typed-Language
Python | invented-by | Guido van Rossum
Python | block-syntax | indentation
Dynamically-Typed-Language | associa | i tipi ai valori in fase di esecuzione

> ✅ Pensa a come si possono usare le terne per rappresentare altri tipi di conoscenza.

2. **Le rappresentazioni gerarchiche** mettono in evidenza il fatto che spesso costruiamo nella nostra mente una gerarchia di oggetti. Per esempio, sappiamo che il canarino è un uccello e che tutti gli uccelli hanno le ali. Abbiamo anche un’idea del colore che ha di solito un canarino e della sua velocità di volo.

   - **La rappresentazione a frame** si basa sulla rappresentazione di ogni oggetto o classe di oggetti come un **frame** che contiene **slot**. Gli slot possono avere valori predefiniti, vincoli sui valori o procedure memorizzate che possono essere chiamate per ottenere il valore di uno slot. Tutti i frame formano una gerarchia simile a quella degli oggetti nei linguaggi di programmazione orientati agli oggetti.
   - **Gli scenari** sono un tipo particolare di frame che rappresenta situazioni complesse che possono evolvere nel tempo.

**Python**

Slot | Valore | Valore predefinito | Intervallo |
-----|-------|---------------|----------|
Nome | Python | | |
È-un | Dynamically-Typed-Language | | |
Maiuscole e minuscole delle variabili | | CamelCase | |
Lunghezza del programma | | | 5-5000 righe |
Sintassi a blocchi | Indent | | |

3. **Le rappresentazioni procedurali** si basano sulla rappresentazione della conoscenza tramite un elenco di azioni che possono essere eseguite al verificarsi di una determinata condizione.
   - Le regole di produzione sono istruzioni if-then che ci consentono di trarre conclusioni. Per esempio, una regola giocattolo potrebbe dire: **IF** un animale ha le piume **THEN** classificalo come uccello. Le regole del mondo reale hanno solitamente delle eccezioni, quindi gli esperti devono esaminarle prima che un sistema possa basarsi su di esse.
   - Gli algoritmi possono essere considerati un’altra forma di rappresentazione procedurale, anche se quasi mai vengono usati direttamente nei sistemi basati sulla conoscenza.

4. **La logica** fu proposta originariamente da Aristotele come metodo per rappresentare la conoscenza umana universale.
   - La logica dei predicati, intesa come teoria matematica, è troppo ricca per essere calcolabile; perciò normalmente se ne usa un sottoinsieme, come le clausole di Horn utilizzate in Prolog.
   - La logica descrittiva è una famiglia di sistemi logici usati per rappresentare e ragionare sulle gerarchie di oggetti e sulle rappresentazioni distribuite della conoscenza, come il *Web semantico*.

## Sistemi esperti

Uno dei primi successi dell’IA simbolica furono i cosiddetti **sistemi esperti** : sistemi informatici progettati per agire da esperti in un ambito problematico circoscritto. Si basavano su una **base di conoscenza** estratta da uno o più esperti umani e contenevano un **motore inferenziale** che eseguiva ragionamenti su di essa.

![Architettura umana](../../../../translated_images/it/arch-human.5d4d35f1bba3ab1c.webp) | ![Sistema basato sulla conoscenza](../../../../translated_images/it/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Struttura semplificata del sistema neurale umano | Architettura di un sistema basato sulla conoscenza

I sistemi esperti sono costruiti come il sistema di ragionamento umano, che comprende **memoria a breve termine** e **memoria a lungo termine**. Analogamente, nei sistemi basati sulla conoscenza distinguiamo i seguenti componenti:

* **Memoria del problema**: contiene le informazioni sul problema attualmente in fase di risoluzione, per esempio la temperatura o la pressione sanguigna di un paziente, la presenza o meno di un’infiammazione e così via. Questa conoscenza è detta anche **conoscenza statica**, perché contiene un’istantanea di ciò che sappiamo attualmente del problema, ovvero il cosiddetto *stato del problema*.
* **Base di conoscenza**: rappresenta la conoscenza a lungo termine relativa a un ambito problematico. Viene estratta manualmente da esperti umani e non cambia da una consultazione all’altra. Poiché ci consente di passare da uno stato del problema a un altro, viene anche chiamata **conoscenza dinamica**.
* **Motore inferenziale**: coordina l’intero processo di ricerca nello spazio degli stati del problema, ponendo domande all’utente quando necessario. È anche responsabile di individuare le regole appropriate da applicare a ciascuno stato.

Consideriamo, per esempio, il seguente sistema esperto, che identifica un animale in base alle sue caratteristiche fisiche:

![Albero AND-OR](../../../../translated_images/it/AND-OR-Tree.5592d2c70187f283.webp)

> Immagine di [Dmitry Soshnikov](http://soshnikov.com)

Questo diagramma è chiamato **albero AND-OR**, ed è una rappresentazione grafica di un insieme di regole di produzione. Disegnare un albero è utile nelle fasi iniziali dell’estrazione della conoscenza dall’esperto. Per rappresentare la conoscenza nel computer è più comodo usare delle regole:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Si può notare che ciascuna condizione sul lato sinistro della regola e l’azione sono essenzialmente terne oggetto-attributo-valore, o (OAV) . **La memoria di lavoro** contiene l’insieme delle terne OAV che corrispondono al problema attualmente in fase di risoluzione. Un **motore di regole** cerca le regole le cui condizioni sono soddisfatte e le applica, aggiungendo un’altra terna alla memoria di lavoro.

> ✅ Disegna un tuo albero AND-OR su un argomento che ti piace!

### Inferenza in avanti e all’indietro

Il processo descritto sopra si chiama **inferenza in avanti**. . Parte da alcuni dati iniziali sul problema disponibili nella memoria di lavoro, quindi esegue il seguente ciclo di ragionamento:

1. Se l’attributo obiettivo è presente nella memoria di lavoro, fermati e fornisci il risultato
2. Cerca tutte le regole la cui condizione è attualmente soddisfatta: ottieni l’ **insieme di conflitto** delle regole.
3. Esegui la **risoluzione dei conflitti** : seleziona una regola da eseguire in questo passaggio. Esistono diverse strategie di risoluzione dei conflitti:
   - Seleziona la prima regola applicabile nella base di conoscenza
   - Seleziona una regola casuale
   - Seleziona una regola *più specifica* , cioè quella che soddisfa il maggior numero di condizioni sul «lato sinistro» (LHS)
4. Applica la regola selezionata e inserisci una nuova informazione nello stato del problema
5. Riparti dal passaggio 1.

Tuttavia, in alcuni casi potremmo voler partire senza alcuna conoscenza sul problema e porre domande che ci aiutino a raggiungere una conclusione. Per esempio, quando si effettua una diagnosi medica, di solito non si eseguono tutte le analisi in anticipo, prima di iniziare a diagnosticare il paziente. È preferibile eseguire le analisi quando occorre prendere una decisione.

Questo processo può essere modellato usando l’ **inferenza all’indietro**. È guidata dall’ **obiettivo** , ovvero il valore dell’attributo che vogliamo trovare:

1. Seleziona tutte le regole che possono fornire il valore di un obiettivo (cioè quelle che hanno l’obiettivo sul RHS («lato destro»)) : un insieme di conflitto
1. Se non esistono regole per questo attributo, oppure una regola indica che occorre chiedere il valore all’utente, chiedilo; altrimenti:
1. Usa una strategia di risoluzione dei conflitti per selezionare una regola da usare come *ipotesi* : cercheremo di dimostrarla
1. Ripeti ricorsivamente il processo per tutti gli attributi nell’LHS della regola, cercando di dimostrarli come obiettivi
1. Se il processo fallisce in qualsiasi momento, usa un’altra regola nel passaggio 3.

> ✅ In quali situazioni è più appropriata l’inferenza in avanti? E quella all’indietro?

### Implementazione dei sistemi esperti

I sistemi esperti possono essere implementati con strumenti diversi:

* Programmandoli direttamente in un linguaggio di programmazione di alto livello. Non è la soluzione migliore, perché il vantaggio principale di un sistema basato sulla conoscenza è che la conoscenza è separata dall’inferenza e, potenzialmente, un esperto dell’ambito problematico dovrebbe poter scrivere regole senza conoscere i dettagli del processo inferenziale
* Usando una **shell per sistemi esperti**, , cioè un sistema progettato appositamente per essere popolato di conoscenza tramite un linguaggio di rappresentazione della conoscenza.

## ✍️ Esercizio: inferenza sugli animali

Vedi [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) per un esempio di implementazione di un sistema esperto con inferenza in avanti e all’indietro.

> **Nota**: Questo esempio è piuttosto semplice e serve solo a dare un’idea di come si presenta un sistema esperto. Quando inizierai a crearne uno, noterai che il suo comportamento diventa *intelligente* solo quando raggiungi un certo numero di regole, circa 200 o più. A un certo punto le regole diventano troppo complesse per tenerle tutte a mente e potresti iniziare a chiederti perché il sistema prende determinate decisioni. Tuttavia, la caratteristica importante dei sistemi basati sulla conoscenza è che puoi sempre *spiegare* esattamente come è stata presa ciascuna decisione.

## Ontologie e Web semantico

Alla fine del XX secolo nacque l’iniziativa di usare la rappresentazione della conoscenza per annotare le risorse Internet, in modo da poter trovare quelle corrispondenti a query molto specifiche. Questa iniziativa fu chiamata **Web semantico**, e si basava su diversi concetti:

- Una rappresentazione della conoscenza specifica basata sulle **[logiche descrittive](https://en.wikipedia.org/wiki/Description_logic)** (DL). È simile alla rappresentazione della conoscenza tramite frame, perché costruisce una gerarchia di oggetti con proprietà, ma dispone di semantica logica formale e di inferenza. Esiste un’intera famiglia di DL che bilancia la capacità espressiva e la complessità algoritmica dell’inferenza.
- Rappresentazione distribuita della conoscenza, in cui tutti i concetti sono rappresentati da un identificatore globale chiamato IRI, che rende possibile creare gerarchie di conoscenza estese a tutta Internet.
- Una famiglia di standard per la descrizione della conoscenza: RDF (Resource Description Framework), RDFS (RDF Schema), e OWL (Web Ontology Language). RDF può essere scritto in diversi formati testuali, come Turtle e RDF/XML, quindi non è limitato a XML.

Un concetto fondamentale del Web semantico è quello di **Ontologia**. Si riferisce a una specifica esplicita di un dominio problematico mediante una qualche rappresentazione formale della conoscenza. L'ontologia più semplice può essere soltanto una gerarchia di oggetti in un dominio problematico, ma le ontologie più complesse includono regole utilizzabili per fare inferenze.

RDF memorizza ogni fatto come una **tripla**: soggetto, predicato, oggetto. I soggetti e i predicati sono solitamente identificati da IRI, che hanno l'aspetto di indirizzi web. L'oggetto può essere un IRI o un valore semplice, come una data. Per esempio, queste triple illustrative indicano una data di creazione e un creatore:

<img src="../../../../translated_images/it/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ L'identificatore della `example.com` data di creazione è illustrativo, non un termine standardizzato. L'identificatore del creatore è un termine del vocabolario Dublin Core.

Le triple RDF ricordano le terne oggetto-attributo-valore presentate in precedenza in questa lezione, ma usano nomi diversi. Il soggetto RDF svolge il ruolo del precedente oggetto, il predicato quello dell'attributo e l'oggetto RDF quello del valore.

In un caso più complesso, se vogliamo definire un elenco di creatori, possiamo usare alcune strutture dati definite in RDF.

<img src="../../../../translated_images/it/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Diagrammi sopra di [Dmitry Soshnikov](http://soshnikov.com)

Il progresso nella realizzazione del Web semantico è stato in qualche modo rallentato dal successo dei motori di ricerca e delle tecniche di elaborazione del linguaggio naturale, che consentono di estrarre dati strutturati dal testo. Tuttavia, in alcuni ambiti si continua a investire notevolmente nella manutenzione di ontologie e basi di conoscenza. Ecco alcuni progetti degni di nota:

* [WikiData](https://wikidata.org/) è una raccolta di basi di conoscenza leggibili dalle macchine, associate a Wikipedia. La maggior parte dei dati è stata estratta da Wikipedia *riquadri informativi*, di contenuti strutturati all'interno delle pagine di Wikipedia. È possibile [interrogare](https://query.wikidata.org/) wikidata con SPARQL, uno speciale linguaggio di interrogazione per il Web semantico. Ecco una query di esempio che mostra i colori degli occhi più comuni tra gli esseri umani:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) è un altro progetto simile a WikiData.

> ✅ Se vuoi sperimentare creando le tue ontologie o aprendo quelle esistenti, esiste un ottimo editor visuale di ontologie chiamato [Protégé](https://protege.stanford.edu/). Scaricalo oppure usalo online.

<img src="../../../../translated_images/it/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Editor Web Protégé aperto sull'ontologia della famiglia Romanov. Schermata di Dmitry Soshnikov*

## ✍️ Esercizio: un'ontologia familiare


Consulta il [notebook sull'ontologia familiare](FamilyOntology.ipynb) per un esempio di utilizzo delle tecniche del Web semantico per ragionare sulle relazioni familiari. Partiremo da un albero genealogico rappresentato nel comune formato GEDCOM e da un'ontologia delle relazioni familiari, e costruiremo un grafo di tutte le relazioni familiari per un insieme di individui.

## Microsoft Concept Graph

Nella maggior parte dei casi, le ontologie vengono create con cura a mano. Tuttavia, è anche possibile **estrarre** ontologie da dati non strutturati, per esempio da testi in linguaggio naturale.

Un tentativo in questo senso è stato realizzato da Microsoft Research e ha portato al [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (il progetto di ricerca Probase).

È una vasta raccolta di entità raggruppate utilizzando relazioni di `is-a` ereditarietà. Consente di rispondere a domande come «Che cos'è Microsoft?», con risposte del tipo «un'azienda con probabilità 0,87 e un marchio con probabilità 0,75».

Il progetto originale ha anche pubblicato un file di testo scaricabile contenente coppie di entità. L'esercizio seguente usa ConceptNet invece dell'API originale di Microsoft Concept Graph.

## ✍️ Esercizio: un grafo di concetti

Prova il [notebook Concept Graph](MSConceptGraph.ipynb) per esplorare come le relazioni di ConceptNet possano aiutare a raggruppare articoli di notizie in diverse categorie.

## Conclusione

Oggi, spesso si considera l'IA sinonimo di *apprendimento automatico* o di *reti neurali*. Tuttavia, anche gli esseri umani sono capaci di ragionamento esplicito, una capacità che attualmente le reti neurali non riescono a gestire. Nei progetti reali, il ragionamento esplicito viene ancora usato per svolgere compiti che richiedono spiegazioni o la possibilità di modificare il comportamento del sistema in modo controllato.

## 🚀 Sfida

Nel notebook sull'ontologia familiare associato a questa lezione, puoi sperimentare con altre relazioni familiari. Prova a scoprire nuovi legami tra le persone dell'albero genealogico.

## [Quiz di fine lezione](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Ripasso e studio autonomo

Fai qualche ricerca su Internet per scoprire in quali ambiti gli esseri umani hanno cercato di quantificare e codificare la conoscenza. Dai un'occhiata alla tassonomia di Bloom e torna indietro nella storia per scoprire come gli esseri umani abbiano cercato di dare un senso al mondo. Esplora il lavoro di Linneo per creare una tassonomia degli organismi e osserva come Dmitri Mendeleev abbia elaborato un metodo per descrivere e raggruppare gli elementi chimici. Quali altri esempi interessanti riesci a trovare?

**Compito**: [Costruisci un'ontologia](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->