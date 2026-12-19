# Johdanto neuroverkkoihin

![Yhteenveto neuroverkkojen johdannon sisällöstä piirroskuvassa](../../../../translated_images/fi/ai-neuralnetworks.1c687ae40bc86e83.webp)

Kuten johdannossa keskustelimme, yksi tapa saavuttaa älykkyys on kouluttaa **tietokonemallia** tai **keinotekoisia aivoja**. 1900-luvun puolivälistä lähtien tutkijat kokeilivat erilaisia matemaattisia malleja, kunnes tämä lähestymistapa osoittautui viime vuosina erittäin menestyksekkääksi. Tällaisia aivojen matemaattisia malleja kutsutaan **neuroverkoiksi**.

> Joskus neuroverkkoja kutsutaan nimellä *keinotekoiset neuroverkot*, ANN-lyhenne ilmaisee, että puhumme malleista emmekä oikeista neuroniverkoista.

## Koneoppiminen

Neuroverkot ovat osa laajempaa tieteenalaa, jota kutsutaan **koneoppimiseksi**, jonka tavoitteena on käyttää dataa sellaisten tietokonemallien kouluttamiseen, jotka pystyvät ratkaisemaan ongelmia. Koneoppiminen muodostaa suuren osan tekoälystä, mutta tässä opetuskokonaisuudessa emme käsittele perinteistä koneoppimista.

> Tutustu erilliseen **[Koneoppimista aloittelijoille](http://github.com/microsoft/ml-for-beginners)** opetuskokonaisuuteen, jos haluat oppia lisää perinteisestä koneoppimisesta.

Koneoppimisessa oletamme, että käytettävissämme on esimerkkiaineisto **X**, ja niitä vastaavat tulosarvot **Y**. Esimerkit ovat usein N-ulotteisia vektoreita, jotka koostuvat **piirteistä**, ja tuloksia kutsutaan **tunnisteiksi**.

Tarkastelemme kahta yleisintä koneoppimisongelmaa:

* **Luokittelu**, jossa syöteolio on luokiteltava yhteen kahdesta tai useammasta luokasta.
* **Regressio**, jossa jokaiselle syötenäytteelle on ennustettava numeerinen arvo.

> Kun syötteet ja tulosteet esitetään tensoreina, syötedatajoukko on M&times;N-kokoinen matriisi, jossa M on näytteiden määrä ja N piirteiden määrä. Tulostetunnisteet Y ovat M:n kokoinen vektori.

Tässä opetuskokonaisuudessa keskitymme vain neuroverkk malleihin.

## Neuronin malli

Biologiasta tiedämme, että aivomme koostuvat hermosoluista (eli neuroneista)joista jokaisella on useita ”syötteitä” (dendriittejä) ja yksi ”ulostulo” (aksoni)Sekä dendriitit että aksonit johtavat sähköisiä signaaleja, ja niiden väliset yhteydet eli synapsit voivat johtaa sähköä eri tavoin; välittäjäaineet säätelevät tätä johtavuutta.

![Neuronin malli](../../../../translated_images/fi/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Neuronin malli](../../../../translated_images/fi/artneuron.1a5daa88d20ebe6f.webp)
----|----
Oikea neuroni *([Kuva](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) Wikipediasta)* | Keinotekoinen neuroni *(Kuva: tekijä)*

Näin ollen yksinkertaisin neuronin matemaattinen malli sisältää useita syötteitä X<sub>1</sub>, ..., X<sub>N</sub> ja tulosteen Y sekä painokertoimien W sarjan<sub>1</sub>, ..., W<sub>N</sub>. Tuloste lasketaan seuraavasti:

<img src="../../../../translated_images/fi/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

jossa f on jokin epälineaarinen **aktivointifunktio**.

> Varhaisia neuronimalleja kuvattiin klassisessa artikkelissa [Looginen laskenta hermostollisessa toiminnassa ilmenevistä ideoista](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) jonka Warren McCullock ja Walter Pitts kirjoittivat vuonna 1943. Donald Hebb esitti kirjassaan ”[Käyttäytymisen organisointi: neuropsykologinen teoria](https://books.google.com/books?id=VNetYrB8EBoC)” tavan kouluttaa näitä verkkoja.

## Tässä osiossa

Tässä osiossa opimme seuraavista aiheista:
* [Perceptroni](03-Perceptron/README.md), yksi varhaisimmista neuroverkk malleista kaksiluokkaiseen luokitteluun
* [Monikerrosverkot](04-OwnFramework/README.md) sekä niihin liittyvän muistikirjan kanssa [kuinka rakentaa oma ohjelmistokehyksemme](04-OwnFramework/OwnFramework.ipynb)
* [Neuroverkkojen ohjelmistokehykset](05-Frameworks/README.md), seuraavien muistikirjojen avulla: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) ja [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Ylisovittaminen](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->