# Classificazione multiclasse con il perceptron

Esercitazione di laboratorio dal [programma di studi AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Attività

Usando il codice sviluppato in questa lezione per la classificazione binaria delle cifre manoscritte del dataset MNIST, crea un classificatore multiclasse in grado di riconoscere qualsiasi cifra. Calcola l'accuratezza della classificazione sui dataset di addestramento e di test e stampa la matrice di confusione.

## Suggerimenti

1. Per ogni cifra, crea un dataset per un classificatore binario «questa cifra contro tutte le altre»
1. Addestra 10 perceptron diversi per la classificazione binaria (uno per ogni cifra)
1. Definisci una funzione che classifichi una cifra in input

> **Suggerimento**: Se combiniamo i pesi di tutti e 10 i perceptron in un'unica matrice, dovremmo poter applicare tutti e 10 i perceptron alle cifre in input con un'unica moltiplicazione di matrici. La cifra più probabile può quindi essere individuata semplicemente applicando l'operazione `argmax` all'output.

## Avvio del notebook

Avvia il laboratorio aprendo [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->