# Reti generative

## [Quiz pre-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Le reti neurali ricorrenti (RNN) e le loro varianti con celle dotate di gate, come le celle Long Short-Term Memory (LSTM) e le Gated Recurrent Unit (GRU) fornivano un meccanismo per modellare il linguaggio, poiché possono apprendere l'ordine delle parole e prevedere la parola successiva in una sequenza. Questo ci permette di usare le RNN per **attività generative**, come la normale generazione di testo, la traduzione automatica e persino la creazione di didascalie per immagini.

> ✅ Pensa a tutte le volte in cui hai tratto beneficio da attività generative, come il completamento del testo mentre digiti. Fai qualche ricerca sulle tue applicazioni preferite per scoprire se utilizzano le RNN.

Nell'architettura RNN che abbiamo esaminato nell'unità precedente, ogni unità RNN produceva in uscita lo stato nascosto successivo. Tuttavia, possiamo aggiungere un'altra uscita a ogni unità ricorrente, così da produrre una **sequenza** (di lunghezza uguale a quella della sequenza originale). Inoltre, possiamo usare unità RNN che non accettano un input a ogni passaggio, ma ricevono solo un vettore di stato iniziale e producono poi una sequenza di output.

Questo consente di realizzare diverse architetture neurali, illustrate nell'immagine qui sotto:

![Immagine che mostra i più comuni schemi delle reti neurali ricorrenti.](../../../../../translated_images/it/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Immagine tratta dal post sul blog [L'incredibile efficacia delle reti neurali ricorrenti](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) di [Andrej Karpaty](http://karpathy.github.io/)

* **Uno-a-uno** è una rete neurale tradizionale con un input e un output
* **Uno-a-molti** è un'architettura generativa che accetta un valore di input e genera una sequenza di valori di output. Per esempio, se vogliamo addestrare una rete per la **creazione di didascalie per immagini** che produca una descrizione testuale di un'immagine, possiamo fornire un'immagine come input, passarla attraverso una CNN per ottenere il suo stato nascosto e poi usare una catena ricorrente per generare la didascalia, parola per parola
* **Molti-a-uno** corrisponde alle architetture RNN descritte nell'unità precedente, come la classificazione del testo
* **Molti-a-molti**, o **da sequenza a sequenza** corrisponde ad attività come la **traduzione automatica**, in cui una prima RNN raccoglie tutte le informazioni della sequenza di input nello stato nascosto e un'altra catena RNN dispiega questo stato nella sequenza di output.

In questa unità ci concentreremo su semplici modelli generativi che ci aiutano a generare testo. Per semplicità, useremo una tokenizzazione a livello di carattere.

Addestreremo questa RNN a generare testo passo dopo passo. A ogni passaggio, prenderemo una sequenza di caratteri di lunghezza `nchars`, e chiederemo alla rete di generare il carattere di output successivo per ciascun carattere di input:

![Immagine che mostra un esempio di generazione RNN della parola 'HELLO'.](../../../../../translated_images/it/rnn-generate.56c54afb52f9781d.webp)

Quando generiamo testo (durante l'inferenza), iniziamo con un **prompt**, che viene passato attraverso le celle RNN per generarne lo stato intermedio; poi, a partire da questo stato, inizia la generazione. Generiamo un carattere alla volta e passiamo lo stato e il carattere generato a un'altra cella RNN per generare quello successivo, finché non abbiamo generato un numero sufficiente di caratteri.

<img src="../../../../../translated_images/it/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Immagine dell'autore

## ✍️ Esercizi: reti generative

Prosegui il tuo percorso di apprendimento nei seguenti notebook:

* [Reti generative con PyTorch](GenerativePyTorch.ipynb)
* [Reti generative con TensorFlow](GenerativeTF.ipynb)

## Generazione soft del testo e temperatura

L'output di ogni cella RNN è una distribuzione di probabilità dei caratteri. Se scegliamo sempre il carattere con la probabilità più alta come carattere successivo del testo generato, il testo può spesso entrare in un ciclo e ripetere più e più volte le stesse sequenze di caratteri, come in questo esempio:

```
today of the second the company and a second the company ...
```

Tuttavia, se osserviamo la distribuzione di probabilità del carattere successivo, la differenza tra alcuni dei valori di probabilità più alti potrebbe non essere grande: per esempio, un carattere potrebbe avere probabilità 0,2, un altro 0,19 e così via. Per esempio, quando cerchiamo il carattere successivo nella sequenza '*gioca*', il carattere successivo potrebbe essere indifferentemente uno spazio oppure la lettera **e** (come nella parola *giocatore*).

Questo ci porta a concludere che non è sempre «corretto» scegliere il carattere con la probabilità più alta, perché anche la scelta del secondo carattere più probabile potrebbe comunque produrre un testo significativo. È più opportuno **campionare** i caratteri dalla distribuzione di probabilità fornita dall'output della rete. Possiamo anche usare un parametro, la **temperatura**, che appiattisce la distribuzione di probabilità se vogliamo aggiungere più casualità, oppure la rende più ripida se vogliamo privilegiare i caratteri con la probabilità più alta.

Esplora come viene implementata questa generazione soft del testo nei notebook collegati sopra.

## Conclusione

Sebbene la generazione di testo possa essere utile di per sé, i vantaggi principali derivano dalla possibilità di generare testo con le RNN a partire da un vettore di caratteristiche iniziale. Per esempio, la generazione di testo viene usata nella traduzione automatica (da sequenza a sequenza: in questo caso, il vettore di stato proveniente dall' *encoder* viene usato per generare o *decodificare* il messaggio tradotto), oppure per generare la descrizione testuale di un'immagine (nel qual caso il vettore di caratteristiche proviene da un estrattore CNN).

## 🚀 Sfida

Segui alcuni moduli di Microsoft Learn su questo argomento

* Generazione di testo con [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz post-lezione](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Ripasso e studio autonomo

Ecco alcuni articoli per ampliare le tue conoscenze

* Diversi approcci alla generazione di testo con catene di Markov, LSTM e GPT-2: [post sul blog](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Esempio di generazione di testo nella [documentazione di Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Compito](lab/README.md)

Abbiamo visto come generare testo carattere per carattere. Nel laboratorio esplorerai la generazione di testo a livello di parola.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->