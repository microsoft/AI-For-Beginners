# Uvod v računalniški vid

[Računalniški vid](https://wikipedia.org/wiki/Computer_vision) je področje, katerega cilj je omogočiti računalnikom visoko raven razumevanja digitalnih slik. To je precej široka opredelitev, saj *razumevanje* lahko pomeni veliko različnih stvari, med drugim iskanje predmeta na sliki (**zaznavanje predmetov**), razumevanje dogajanja (**zaznavanje dogodkov**), opisovanje slike z besedilom ali rekonstrukcijo prizora v 3D. Obstajajo tudi posebne naloge, povezane s človeškimi podobami: ocenjevanje starosti in čustev, zaznavanje in prepoznavanje obrazov ter ocenjevanje 3D-poze, če naštejemo le nekatere.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Ena najpreprostejših nalog računalniškega vida je **klasifikacija slik**.

Računalniški vid pogosto obravnavamo kot vejo umetne inteligence. Dandanes se večina nalog računalniškega vida rešuje z nevronskimi mrežami. Več bomo izvedeli o posebni vrsti nevronskih mrež, ki se uporabljajo za računalniški vid, [konvolucijske nevronske mreže](../07-ConvNets/README.md), v tem razdelku.

Vendar je v mnogih primerih pred podajanjem slike nevronski mreži smiselno uporabiti nekatere algoritemske tehnike za izboljšanje slike.

Za obdelavo slik je na voljo več knjižnic Python:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** lahko uporabljamo za branje/in zapisovanje različnih formatov slik. Podpira tudi ffmpeg, uporabno orodje za pretvorbo video sličic v slike.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (znan tudi kot PIL) je nekoliko zmogljivejši in podpira tudi nekatere manipulacije s slikami, kot so preoblikovanje, prilagajanje palete in drugo.
* **[OpenCV](https://opencv.org/)** je zmogljiva knjižnica za obdelavo slik, napisana v C++, ki je postala *de facto* standard za obdelavo slik. Ima priročen vmesnik za Python.
* **[dlib](http://dlib.net/)** je knjižnica C++, ki implementira številne algoritme strojnega učenja, vključno z nekaterimi algoritmi računalniškega vida. Ima tudi vmesnik za Python in se lahko uporablja za zahtevne naloge, kot sta zaznavanje obrazov in obraznih ključnih točk.

## OpenCV

[OpenCV](https://opencv.org/) velja za *de facto* standard za obdelavo slik. Vsebuje veliko uporabnih algoritmov, implementiranih v C++. OpenCV lahko uporabljate tudi iz Pythona.

Dobro mesto za učenje OpenCV je [ta tečaj Learn OpenCV](https://learnopencv.com/getting-started-with-opencv/). V našem učnem načrtu ni cilj, da bi se naučili OpenCV, temveč da vam pokažemo nekaj primerov, kdaj in kako ga je mogoče uporabiti.

### Nalaganje slik

V Pythonu lahko slike priročno predstavimo z matrikami NumPy. Na primer, sivinske slike velikosti 320x200 slikovnih pik bi bile shranjene v matriki velikosti 200x320, barvne slike enakih dimenzij pa bi imele obliko 200x320x3 (za 3 barvne kanale). Za nalaganje slike lahko uporabite naslednjo kodo:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tradicionalno OpenCV uporablja BGR (Modra-Zelena-Rdeča) kodiranje za barvne slike, medtem ko preostala orodja Python uporabljajo bolj tradicionalno RGB (Rdeča-Zelena-Modra). Da bo slika prikazana pravilno, jo morate pretvoriti v barvni prostor RGB, bodisi z zamenjavo dimenzij v matriki NumPy bodisi s klicem funkcije OpenCV:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Isto `cvtColor` funkcijo lahko uporabimo tudi za druge pretvorbe barvnih prostorov, na primer za pretvorbo slike v sivinsko ali v barvni prostor HSV (Odtenek-Nasičenost-Vrednost) barvni prostor.

OpenCV lahko uporabite tudi za nalaganje videa sličico za sličico – primer je prikazan v vaji [Zvezek OpenCV](OpenCV.ipynb).

### Obdelava slik

Preden sliko podate nevronski mreži, boste morda želeli izvesti več korakov predobdelave. OpenCV omogoča veliko stvari, med drugim:

* **Spreminjanje velikosti** slike z uporabo `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Zameglitev** slike z uporabo `im = cv2.medianBlur(im,3)` ali `im = cv2.GaussianBlur(im, (3,3), 0)`
* Spreminjanje **svetlosti in kontrasta** slike lahko izvedemo z manipulacijami matrike NumPy, kot je opisano [v tej opombi na Stackoverflow](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Uporaba [pragovanja](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) s klicem `cv2.threshold`/`cv2.adaptiveThreshold` funkcij, kar je pogosto bolje kot prilagajanje svetlosti ali kontrasta.
* Uporaba različnih [transformacij](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) slike:
    - **[Afine transformacije](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** so uporabne, če želite združiti vrtenje, spreminjanje velikosti in nagibanje slike ter poznate izvorne in ciljne položaje treh točk na sliki. Afine transformacije ohranjajo vzporedne premice vzporedne.
    - **[Perspektivne transformacije](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** so uporabne, če poznate izvorne in ciljne položaje 4 točk na sliki. Na primer, če fotografirate pravokoten dokument s kamero pametnega telefona iz določenega kota in želite ustvariti pravokotno sliko samega dokumenta.
* Razumevanje gibanja znotraj slike z uporabo **[optičnega toka](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Primeri uporabe računalniškega vida

V našem [Zvezku OpenCV](OpenCV.ipynb), podajamo nekaj primerov, kdaj je mogoče računalniški vid uporabiti za izvajanje določenih nalog:

* **Predobdelava fotografije knjige z Braillovo pisavo**. Osredotočimo se na to, kako lahko uporabimo pragovanje, zaznavanje značilk, perspektivno transformacijo in manipulacije z NumPy, da ločimo posamezne Braillove znake za nadaljnjo klasifikacijo z nevronsko mrežo.

![Slika Braillove pisave](../../../../../translated_images/sl/braille.341962ff76b1bd70.webp) | ![Predobdelana slika Braillove pisave](../../../../../translated_images/sl/braille-result.46530fea020b03c7.webp) | ![Braillovi znaki](../../../../../translated_images/sl/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Slika iz [OpenCV.ipynb](OpenCV.ipynb)

* **Zaznavanje gibanja v videu z razliko med sličicami**. Če je kamera nepremična, bi si morale biti sličice iz njenega prenosa precej podobne. Ker so sličice predstavljene kot matrike, že z odštevanjem matrik dveh zaporednih sličic dobimo razliko slikovnih pik, ki bi morala biti pri statičnih sličicah majhna, ob znatnem gibanju na sliki pa naraste.

![Slika video sličic in razlik med sličicami](../../../../../translated_images/sl/frame-difference.706f805491a0883c.webp)

> Slika iz [OpenCV.ipynb](OpenCV.ipynb)

* **Zaznavanje gibanja z optičnim tokom**. [Optični tok](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) nam omogoča razumeti, kako se posamezne slikovne pike premikajo med video sličicami. Obstajata dve vrsti optičnega toka:

   - **Gosti optični tok** izračuna vektorsko polje, ki za vsako slikovno piko prikazuje, kam se premika
   - **Redki optični tok** temelji na izbiri nekaterih značilnih značilk na sliki (npr. robov)in določanju njihove poti od sličice do sličice.

![Slika optičnega toka](../../../../../translated_images/sl/optical.1f4a94464579a83a.webp)

> Slika iz [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Primeri zvezkov: OpenCV [Preizkusite OpenCV v praksi](OpenCV.ipynb)

Izvedimo nekaj poskusov z OpenCV in raziščimo [Zvezek OpenCV](OpenCV.ipynb)

## Zaključek

Včasih je mogoče razmeroma zapletene naloge, kot sta zaznavanje gibanja ali konic prstov, rešiti zgolj z računalniškim vidom. Zato je zelo koristno poznati osnovne tehnike računalniškega vida in vedeti, kaj zmorejo knjižnice, kot je OpenCV.

## 🚀 Izziv

Oglejte si [ta videoposnetek](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) oddaje AI Show, da boste izvedeli več o projektu Cortic Tigers in o tem, kako so razvili rešitev na osnovi blokov za demokratizacijo nalog računalniškega vida prek robota. Raziščite še druge podobne projekte, ki pomagajo novim učencem vstopiti na to področje.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Ponovitev in samostojno učenje

Preberite več o optičnem toku [v tem odličnem priročniku](https://learnopencv.com/optical-flow-in-opencv/).

## [Naloga](lab/README.md)

V tej vaji boste posneli video s preprostimi kretnjami, vaš cilj pa bo z optičnim tokom izluščiti gibe navzgor,/navzdol,/levo,/desno

<img src="../../../../../translated_images/sl/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->