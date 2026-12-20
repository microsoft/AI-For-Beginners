# Algoritmi genetici

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Gli algoritmi genetici** (AG) si basano su un **approccio evolutivo** all’IA, in cui una popolazione di soluzioni candidate evolve alla ricerca di una buona soluzione. Gli algoritmi genetici non garantiscono un risultato ottimale. Il metodo fu proposto nel 1975 da [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Gli algoritmi genetici si basano sulle seguenti idee:

* Le soluzioni valide al problema possono essere rappresentate come **geni**
* **L’incrocio** ci permette di combinare due soluzioni per ottenerne una nuova valida
* **La selezione** viene utilizzata per selezionare soluzioni più ottimali mediante una **funzione di fitness**
* **Le mutazioni** vengono introdotte per destabilizzare l’ottimizzazione e aiutarci a uscire dai minimi locali

Per implementare un algoritmo genetico, è necessario quanto segue:

 * Trovare un metodo per codificare le soluzioni del nostro problema usando **geni** g&in;&Gamma;
 * Sull’insieme dei geni &Gamma; dobbiamo definire una **funzione di fitness** fit: &Gamma;&rightarrow;**R**. Valori più piccoli della funzione corrispondono a soluzioni migliori.
 * Definire un **crossover** meccanismo per combinare due geni e ottenere una nuova soluzione valida crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Definire un **operatore di mutazione** meccanismo mutate: &Gamma;&rightarrow;&Gamma;.

In molti casi, crossover e mutazione sono algoritmi piuttosto semplici che manipolano i geni come sequenze numeriche o vettori di bit.

L’implementazione specifica di un algoritmo genetico può variare da un caso all’altro, ma la struttura generale è la seguente:

1. Seleziona una popolazione iniziale G&subset;&Gamma;
2. Seleziona casualmente una delle operazioni da eseguire in questo passaggio: crossover o mutazione
3. **Crossover**:
  * Seleziona casualmente due geni g<sub>1</sub>, g<sub>2</sub> &in; G
  * Calcola il crossover g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Se fit(g)<fit(g<sub>1</sub>) oppure fit(g)<fit(g<sub>2</sub>) - sostituisci il gene corrispondente nella popolazione con g.
4. **Mutazione** - seleziona un gene casuale g&in;G e sostituiscilo con mutate(g)
5. Ripeti dal passaggio 2 finché il valore di fit non diventa sufficientemente piccolo o finché non viene raggiunto il limite di passaggi.

## Attività tipiche

Tra le attività tipicamente risolte dagli algoritmi genetici ci sono:

1. Ottimizzazione della pianificazione
1. Ottimizzazione del riempimento
1. Ottimizzazione del taglio
1. Accelerazione della ricerca esaustiva

## ✍️ Esercizi: algoritmi genetici

Continua ad apprendere con i seguenti notebook:

Vai a [questo notebook](Genetic.ipynb) per vedere due esempi di utilizzo degli algoritmi genetici:

1. Divisione equa del tesoro
1. Problema delle 8 regine

## Conclusione

Gli algoritmi genetici vengono utilizzati per risolvere molti problemi, inclusi quelli logistici e di ricerca. Il campo è ispirato a ricerche che hanno unito temi della psicologia e dell’informatica. 

## 🚀 Sfida

«Gli algoritmi genetici sono semplici da implementare, ma il loro comportamento è difficile da comprendere.» [fonte](https://wikipedia.org/wiki/Genetic_algorithm) Fai una ricerca per trovare un’implementazione di un algoritmo genetico, ad esempio per risolvere un sudoku, e spiega come funziona con uno schema o un diagramma di flusso.

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Ripasso e studio autonomo

Guarda [questo fantastico video](https://www.youtube.com/watch?v=qv6UVOQ0F44) che spiega come un computer può imparare a giocare a Super Mario usando reti neurali addestrate con algoritmi genetici. Impareremo di più su come i computer imparano a giocare a giochi di questo tipo [nella prossima sezione](../22-DeepRL/README.md).

## [Compito: equazione diofantea](Diophantine.ipynb)

Il tuo obiettivo è risolvere la cosiddetta **equazione diofantea** - un’equazione con radici intere. Per esempio, considera l’equazione a+2b+3c+4d=30. Devi trovare le radici intere che soddisfano questa equazione.

*Questo compito si ispira a [questo post](https://habr.com/post/128704/).*

Suggerimenti:

1. Puoi considerare le radici nell’intervallo [0;30]
1. Come gene, puoi usare l’elenco dei valori delle radici

Usa [Diophantine.ipynb](Diophantine.ipynb) come punto di partenza.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->