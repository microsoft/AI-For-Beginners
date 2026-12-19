# Antrenarea unui model Skip-Gram

Temă de laborator din [Programa AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Sarcină

În acest laborator, vă provocăm să antrenați un model Word2Vec folosind tehnica Skip-Gram. Antrenați o rețea cu embedding pentru a prezice cuvintele învecinate într-o fereastră Skip-Gram de $N$-tokenuri. Puteți folosi [codul din această lecție](../CBoW-TF.ipynb), modificându-l ușor.

## Setul de date

Puteți folosi orice carte. Găsiți multe texte gratuite pe [Project Gutenberg](https://www.gutenberg.org/), de exemplu, iată un link direct către [Aventurile lui Alice în Țara Minunilor](https://www.gutenberg.org/files/11/11-0.txt)) de Lewis Carroll. Sau puteți folosi piesele lui Shakespeare, pe care le puteți obține cu ajutorul următorului cod:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Explorați!

Dacă aveți timp și doriți să aprofundați subiectul, încercați să explorați câteva aspecte:

* Cum influențează dimensiunea embeddingului rezultatele?
* Cum influențează diferitele stiluri de text rezultatul?
* Alegeți câteva tipuri foarte diferite de cuvinte și sinonimele lor, obțineți reprezentările lor vectoriale, aplicați PCA pentru a reduce dimensiunile la 2 și reprezentați-le într-un spațiu 2D. Observați vreun tipar?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->