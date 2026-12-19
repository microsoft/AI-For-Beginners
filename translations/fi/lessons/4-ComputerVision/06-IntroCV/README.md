# Johdanto tietokonenäköön

[Tietokonenäkö](https://wikipedia.org/wiki/Computer_vision) on ala, jonka tavoitteena on antaa tietokoneille kyky ymmärtää digitaalisia kuvia korkealla tasolla. Määritelmä on varsin laaja, sillä *ymmärtäminen* voi tarkoittaa monia eri asioita, kuten kohteen löytämistä kuvasta (**kohteen tunnistus**), sen ymmärtämistä, mitä tapahtuu (**tapahtuman tunnistus**), kuvan kuvailemista tekstinä tai näkymän rekonstruoimista kolmiulotteisesti. Ihmiskuviin liittyy myös erityistehtäviä, kuten iän ja tunnetilan arviointi, kasvojen tunnistus ja yksilöinti sekä kolmiulotteisen asennon arviointi.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Yksi tietokonenäön yksinkertaisimmista tehtävistä on **kuvan luokittelu**.

Tietokonenäköä pidetään usein tekoälyn osa-alueena. Nykyään useimmat tietokonenäön tehtävät ratkaistaan neuroverkkojen avulla. Tässä osiossa tutustumme tietokonenäköön käytettäviin neuroverkkoihin, joita kutsutaan [konvoluutioneuroverkoiksi](../07-ConvNets/README.md).

Ennen kuvan syöttämistä neuroverkkoon kannattaa kuitenkin monissa tapauksissa parantaa sitä algoritmisin menetelmin.

Kuvankäsittelyyn on saatavilla useita Python-kirjastoja:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** soveltuu eri kuvamuotojen lukemiseen/ja kirjoittamiseen. Se tukee myös ffmpeg-työkalua, jolla videoruudut voi kätevästi muuntaa kuviksi.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (tunnetaan myös nimellä PIL) on hieman monipuolisempi ja tukee myös kuvan muokkaamista esimerkiksi muodonmuutosten ja väripalettien säätämisen avulla.
* **[OpenCV](https://opencv.org/)** on tehokas C++:lla kirjoitettu kuvankäsittelykirjasto, josta on tullut *de facto* -standardi kuvankäsittelyssä. Sillä on kätevä Python-rajapinta.
* **[dlib](http://dlib.net/)** on C++-kirjasto, joka toteuttaa monia koneoppimisalgoritmeja, myös joitakin tietokonenäön algoritmeja. Sillä on myös Python-rajapinta, ja sitä voi käyttää haastaviin tehtäviin, kuten kasvojen ja kasvojen maamerkkien tunnistamiseen.

## OpenCV

[OpenCV:tä](https://opencv.org/) pidetään *de facto* -standardina kuvankäsittelyssä. Se sisältää runsaasti hyödyllisiä C++:lla toteutettuja algoritmeja. OpenCV:tä voi käyttää myös Pythonista käsin.

Hyvä paikka OpenCV:hen tutustumiseen on [tämä Learn OpenCV -kurssi](https://learnopencv.com/getting-started-with-opencv/). Opetussuunnitelmassamme tavoitteena ei ole oppia OpenCV:tä, vaan näyttää esimerkkejä sen käyttökohteista ja sen käytöstä.

### Kuvien lataaminen

Pythonissa kuvat voidaan esittää kätevästi NumPy-taulukoina. Esimerkiksi 320 × 200 pikselin harmaasävykuva tallennettaisiin 200 × 320 -taulukkoon, ja samankokoisen värikuvan muoto olisi 200 × 320 × 3 (kolmea värikanavaa varten). Kuvan voi ladata seuraavalla koodilla:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Perinteisesti OpenCV käyttää BGR (sininen-vihreä-punainen) -koodausta värikuvissa, kun taas muissa Python-työkaluissa käytetään perinteisempää RGB (punainen-vihreä-sininen)-koodausta. Jotta kuva näkyisi oikein, se on muunnettava RGB-väriavaruuteen joko vaihtamalla NumPy-taulukon ulottuvuuksien järjestystä tai kutsumalla OpenCV-funktiota:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Samaa `cvtColor` funktiota voi käyttää myös muihin väriavaruusmuunnoksiin, kuten kuvan muuntamiseen harmaasävykuvaksi tai HSV- (sävy-kylläisyys-arvo) -väriavaruuteen.

OpenCV:tä voi käyttää myös videon ruutujen lataamiseen yksi kerrallaan – esimerkki löytyy harjoituksesta [OpenCV-muistikirja](OpenCV.ipynb).

### Kuvankäsittely

Ennen kuvan syöttämistä neuroverkkoon voit haluta suorittaa sille useita esikäsittelyvaiheita. OpenCV:llä voi tehdä monia asioita, kuten:

* **koon muuttaminen** kuvan kokoa käyttämällä `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **sumentaminen** kuvaa käyttämällä `im = cv2.medianBlur(im,3)` tai `im = cv2.GaussianBlur(im, (3,3), 0)`
* Kuvan **kirkkautta ja kontrastia** voi säätää NumPy-taulukkoa muokkaamalla, kuten kuvataan [tässä Stackoverflow-muistiinpanossa](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Käyttämällä [kynnystystä](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) kutsumalla `cv2.threshold`/`cv2.adaptiveThreshold` funktioita, mikä on usein parempi vaihtoehto kuin kirkkauden tai kontrastin säätäminen.
* Erilaisten [muunnosten](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) soveltaminen kuvaan:
    - **[Affiinimuunnokset](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** ovat hyödyllisiä, jos haluat yhdistää kuvan kiertämisen, koon muuttamisen ja vinouttamisen ja tiedät kuvan kolmen pisteen lähde- ja kohdesijainnit. Affiinimuunnokset säilyttävät yhdensuuntaiset viivat yhdensuuntaisina.
    - **[Perspektiivimuunnokset](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** ovat hyödyllisiä, kun tiedät kuvan neljän pisteen lähde- ja kohdesijainnit. Jos esimerkiksi kuvaat suorakulmaista asiakirjaa älypuhelimen kameralla vinosta kulmasta ja haluat muodostaa itse asiakirjasta suorakulmaisen kuvan.
* Kuvan sisäisen liikkeen ymmärtäminen käyttämällä **[optista virtausta](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Esimerkkejä tietokonenäön käytöstä

Meidän [OpenCV-muistikirjassamme](OpenCV.ipynb)annamme esimerkkejä siitä, miten tietokonenäköä voi käyttää tiettyjen tehtävien suorittamiseen:

* **Pistekirjaa esittävän valokuvan esikäsittely**. Keskitymme siihen, miten kynnystystä, piirteiden tunnistusta, perspektiivimuunnosta ja NumPy-taulukon muokkauksia voidaan käyttää yksittäisten pistekirjamerkkien erottamiseen myöhempää neuroverkkoluokittelua varten.

![Pistekirjakuva](../../../../../translated_images/fi/braille.341962ff76b1bd70.webp) | ![Esikäsitelty pistekirjakuva](../../../../../translated_images/fi/braille-result.46530fea020b03c7.webp) | ![Pistekirjamerkit](../../../../../translated_images/fi/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Kuva lähteestä [OpenCV.ipynb](OpenCV.ipynb)

* **Liikkeen tunnistaminen videosta ruutujen erotuksen avulla**. Jos kamera on paikallaan, kameran kuvavirran ruutujen pitäisi olla melko samanlaisia. Koska ruudut esitetään taulukkoina, kahden peräkkäisen ruudun taulukoiden vähentäminen antaa pikselierot, joiden pitäisi olla pieniä paikallaan pysyvissä ruuduissa ja kasvaa, kun kuvassa tapahtuu merkittävää liikettä.

![Kuva videoruuduista ja niiden erotuksista](../../../../../translated_images/fi/frame-difference.706f805491a0883c.webp)

> Kuva lähteestä [OpenCV.ipynb](OpenCV.ipynb)

* **Liikkeen tunnistaminen optisen virtauksen avulla**. [Optinen virtaus](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) auttaa ymmärtämään, miten yksittäiset pikselit liikkuvat videoruuduissa. Optista virtausta on kahta tyyppiä:

   - **Tiheä optinen virtaus** laskee vektorikentän, joka näyttää kunkin pikselin liikesuunnan
   - **Harva optinen virtaus** perustuu joidenkin kuvassa erottuvien piirteiden valitsemiseen (esim. reunat)ja niiden liikeradan määrittämiseen ruudusta toiseen.

![Optisen virtauksen kuva](../../../../../translated_images/fi/optical.1f4a94464579a83a.webp)

> Kuva lähteestä [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Esimerkkimuistikirjat: OpenCV [kokeile OpenCV:tä käytännössä](OpenCV.ipynb)

Tehdään kokeita OpenCV:llä tutustumalla [OpenCV-muistikirjaan](OpenCV.ipynb)

## Yhteenveto

Joskus suhteellisen monimutkaiset tehtävät, kuten liikkeen tai sormenpäiden tunnistaminen, voidaan ratkaista pelkän tietokonenäön avulla. Siksi tietokonenäön perustekniikoiden ja OpenCV:n kaltaisten kirjastojen tarjoamien mahdollisuuksien tuntemisesta on paljon hyötyä.

## 🚀 Haaste

Katso [tämä video](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) AI Show -sarjasta ja opi Cortic Tigers -projektista sekä siitä, miten siinä rakennettiin lohkopohjainen ratkaisu tietokonenäkötehtävien demokratisoimiseksi robotin avulla. Tutki muita samankaltaisia projekteja, jotka auttavat uusia oppijoita pääsemään mukaan alalle.

## [Luentoa seuraava kysely](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Kertaus ja itsenäinen opiskelu

Lue lisää optisesta virtauksesta [tästä erinomaisesta opetusohjelmasta](https://learnopencv.com/optical-flow-in-opencv/).

## [Tehtävä](lab/README.md)

Tässä laboratoriossa kuvaat videon, jossa tehdään yksinkertaisia eleitä, ja tavoitteesi on poimia optisen virtauksen avulla liikkeet: ylös/alas/vasemmalle/oikealle

<img src="../../../../../translated_images/fi/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->