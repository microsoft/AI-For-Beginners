# Addestramento di un modello Skip-Gram

Esercitazione dal [programma AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Attività

In questa esercitazione ti sfidiamo ad addestrare un modello Word2Vec usando la tecnica Skip-Gram. Addestra una rete con embedding per prevedere le parole vicine in una finestra Skip-Gram di $N$-token. Puoi usare il [codice di questa lezione](../CBoW-TF.ipynb), modificandolo leggermente.

## Il dataset

Puoi usare qualsiasi libro. Puoi trovare molti testi gratuiti su [Project Gutenberg](https://www.gutenberg.org/), ad esempio, ecco un link diretto a [Le avventure di Alice nel Paese delle Meraviglie](https://www.gutenberg.org/files/11/11-0.txt)) di Lewis Carroll. Oppure puoi usare le opere teatrali di Shakespeare, che puoi ottenere con il codice seguente:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Approfondisci!

Se hai tempo e vuoi approfondire l'argomento, prova a esplorare alcuni aspetti:

* In che modo la dimensione degli embedding influisce sui risultati?
* In che modo stili di testo diversi influiscono sul risultato?
* Scegli diverse parole molto diverse tra loro e i loro sinonimi, ottieni le loro rappresentazioni vettoriali, applica la PCA per ridurre le dimensioni a 2 e rappresentale in un grafico bidimensionale. Noti qualche schema?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->