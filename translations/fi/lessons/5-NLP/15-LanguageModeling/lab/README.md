# Skip-Gram-mallin kouluttaminen

Harjoitustehtävä [AI for Beginners -opetussuunnitelmasta](https://github.com/microsoft/ai-for-beginners).

## Tehtävä

Tässä harjoituksessa haastamme sinut kouluttamaan Word2Vec-mallin Skip-Gram-tekniikalla. Kouluta upotuksia käyttävä verkko ennustamaan vierekkäisiä sanoja $N$-tokenin levyisessä Skip-Gram-ikkunassa. Voit käyttää [tämän oppitunnin koodia](../CBoW-TF.ipynb), ja muokata sitä hieman.

## Aineisto

Voit käyttää mitä tahansa kirjaa. Löydät paljon maksuttomia tekstejä osoitteesta [Project Gutenberg](https://www.gutenberg.org/), esimerkiksi tässä on suora linkki teokseen [Liisan seikkailut ihmemaassa](https://www.gutenberg.org/files/11/11-0.txt)) , jonka on kirjoittanut Lewis Carroll. Voit myös käyttää Shakespearen näytelmiä, jotka saat seuraavalla koodilla:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Tutki!

Jos sinulla on aikaa ja haluat perehtyä aiheeseen syvemmin, kokeile tutkia muutamaa asiaa:

* Miten upotuksen koko vaikuttaa tuloksiin?
* Miten erilaiset tekstityylit vaikuttavat tuloksiin?
* Valitse useita hyvin erilaisia sanatyyppejä ja niiden synonyymejä, hanki niiden vektoriedustukset, pienennä ulottuvuudet PCA:n avulla kahteen ja piirrä ne kaksiulotteiseen avaruuteen. Näetkö kaavoja?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->