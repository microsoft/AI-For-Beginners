# Skip-Gram modelio mokymas

Praktinė užduotis iš [Dirbtinio intelekto pradedantiesiems mokymo programos](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Šioje praktinėje užduotyje kviečiame jus išmokyti Word2Vec modelį naudojant Skip-Gram metodą. Išmokykite tinklą su įterpiniais prognozuoti gretimus žodžius $N$-žodžių pločio Skip-Gram lange. Galite naudoti [šios pamokos kodą](../CBoW-TF.ipynb), šiek tiek jį pakeitę.

## Duomenų rinkinys

Galite naudoti bet kurią knygą. Daug nemokamų tekstų rasite svetainėje [Project Gutenberg](https://www.gutenberg.org/), pavyzdžiui, štai tiesioginė nuoroda į [Alisos nuotykius Stebuklų šalyje](https://www.gutenberg.org/files/11/11-0.txt)) , kurią parašė Lewisas Carrollas. Arba galite naudoti Shakespeare'o pjeses, kurias galite gauti naudodami šį kodą:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Panagrinėkite!

Jei turite laiko ir norite geriau įsigilinti į temą, pabandykite panagrinėti kelis dalykus:

* Kaip įterpinių dydis veikia rezultatus?
* Kaip skirtingi teksto stiliai veikia rezultatą?
* Pasirinkite kelis labai skirtingų tipų žodžius ir jų sinonimus, gaukite jų vektorines reprezentacijas, pritaikykite PCA, kad sumažintumėte dimensijų skaičių iki 2, ir pavaizduokite juos 2D erdvėje. Ar pastebite kokių nors dėsningumų?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->