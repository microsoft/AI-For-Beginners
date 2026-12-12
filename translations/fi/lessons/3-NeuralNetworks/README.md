# Johdatus neuroverkkoihin

![Yhteenveto johdantokurssin neuroverkkojen sisällöstä piirroksena](../../../../translated_images/fi/ai-neuralnetworks.1c687ae40bc86e83.webp)

Kuten johdannossa keskustelimme, yksi tapa saavuttaa älykkyyttä on kouluttaa **tietokonemallia** tai **keinotekoista aivoa**. 1900-luvun puolivälistä lähtien tutkijat ovat kokeilleet erilaisia matemaattisia malleja, kunnes viime vuosina tämä suuntaus on osoittautunut erittäin menestyksekkääksi. Tällaisia aivojen matemaattisia malleja kutsutaan **neuroverkoiksi**.

> Joskus neuroverkkoja kutsutaan *keinotekoisiksi neuroverkoiksi*, (ANN), jotta voidaan ilmaista, että puhumme malleista emmekä oikeista hermosoluverkostoista.

## Koneoppiminen

Neuroverkot ovat osa laajempaa tieteenalaa, jota kutsutaan **koneoppimiseksi**, ja jonka tavoitteena on käyttää dataa sellaisten tietokonemallien kouluttamiseen, jotka pystyvät ratkaisemaan ongelmia. Koneoppiminen muodostaa suuren osan tekoälystä, mutta tässä opetussuunnitelmassa emme käsittele perinteistä koneoppimista.

> Tutustu erilliseen **[Koneoppimista aloittelijoille](http://github.com/microsoft/ml-for-beginners)** -opetussuunnitelmaamme, jos haluat oppia lisää perinteisestä koneoppimisesta.

Koneoppimisessa oletamme, että meillä on esimerkeistä koostuva datajoukko **X**, ja niitä vastaavat tulosarvot **Y**. Esimerkit ovat usein N-ulotteisia vektoreita, jotka koostuvat **piirteistä**, ja tuloksia kutsutaan **tunnisteiksi**.

Tarkastelemme kahta yleisintä koneoppimisongelmaa:

* **Luokittelu**, jossa syöteolio on luokiteltava yhteen kahdesta tai useammasta luokasta.
* **Regressio**, jossa kullekin syötenäytteelle on ennustettava numeerinen arvo.

> Kun syötteet ja tulosteet esitetään tensoreina, syötedatajoukko on matriisi, jonka koko on M&times;N, missä M on näytteiden määrä ja N piirteiden määrä. Tulostetunnisteet Y muodostavat M:n kokoisen vektorin.

Tässä opetussuunnitelmassa keskitymme vain neuroverkkomalleihin.

## Neuronin malli

Biologiasta tiedämme, että aivomme koostuvat hermosoluista (neuroneista), joista jokaisella on useita ”syötteitä” (dendriittejä) ja yksi ”ulostulo” (aksoni). Sekä dendriitit että aksonit voivat johtaa sähköisiä signaaleja, ja niiden välisillä yhteyksillä eli synapseilla voi olla eriasteinen johtavuus, jota välittäjäaineet säätelevät.

![Neuronin malli](../../../../translated_images/fi/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Neuronin malli](../../../../translated_images/fi/artneuron.1a5daa88d20ebe6f.webp)
----|----
Oikea neuroni *([Kuva](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) Wikipediasta)* | Keinotekoinen neuroni *(Tekijän kuva)*

Näin ollen neuronin yksinkertaisin matemaattinen malli sisältää useita syötteitä X<sub>1</sub>, ..., X<sub>N</sub> sekä tulosteen Y ja joukon painoja W<sub>1</sub>, ..., W<sub>N</sub>. Tuloste lasketaan seuraavasti:

<img src="../../../../translated_images/fi/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

missä f on jokin epälineaarinen **aktivointifunktio**.

> Neuronien varhaisia malleja kuvattiin klassisessa artikkelissa [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) jonka Warren McCullock ja Walter Pitts julkaisivat vuonna 1943. Donald Hebb esitti kirjassaan ”[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)tavan, jolla näitä verkkoja voidaan kouluttaa.”

## Tässä osiossa

Tässä osiossa opimme seuraavista aiheista:
* [Perseptroni](03-Perceptron/README.md), yksi varhaisimmista neuroverkk malleista kahden luokan luokitteluun
* [Monikerroksiset verkot](04-OwnFramework/README.md) niihin liittyvän muistikirjan avulla [miten rakennamme oman kehyksemme](04-OwnFramework/OwnFramework.ipynb)
* [Neuroverkkojen kehykset](05-Frameworks/README.md), näiden muistikirjojen avulla: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) ja [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Ylisovittaminen](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->