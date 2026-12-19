# Sissejuhatus arvutinägemisse

[Arvutinägemine](https://wikipedia.org/wiki/Computer_vision) on valdkond, mille eesmärk on võimaldada arvutitel digipiltidest kõrgetasemelist arusaamist. See on üsna lai määratlus, sest *mõistmine* võib tähendada paljusid eri asju, sealhulgas pildil oleva objekti leidmist (**objekti tuvastamine**)või pildil toimuva mõistmist (**sündmuste tuvastamine**), pildi kirjeldamist tekstina või stseeni rekonstrueerimist 3D-s. On ka spetsiaalseid, inimeste kujutistega seotud ülesandeid: vanuse ja emotsioonide hindamine, nägude tuvastamine ja identifitseerimine ning 3D-poosi hindamine, kui nimetada vaid mõnda.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/11)

Üks lihtsamaid arvutinägemise ülesandeid on **piltide klassifitseerimine**.

Arvutinägemist peetakse sageli tehisintellekti haruks. Tänapäeval lahendatakse enamik arvutinägemise ülesandeid närvivõrkude abil. Selles jaotises õpime lähemalt tundma arvutinägemises kasutatavat spetsiaalset närvivõrkude tüüpi: [konvolutsioonilised närvivõrgud](../07-ConvNets/README.md).

Enne pildi närvivõrku sisestamist on siiski paljudel juhtudel mõistlik pilti algoritmiliste meetoditega täiustada.

Pilditöötluseks on saadaval mitu Pythoni teeki:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** saab kasutada eri pildivormingute lugemiseks/ja kirjutamiseks. See toetab ka ffmpeg-i, kasulikku tööriista videokaadrite piltideks teisendamiseks.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (tuntud ka kui PIL,) on veidi võimekam ning toetab ka mõningaid pilditöötlustoiminguid, näiteks morfimist, paleti reguleerimist ja muud.
* **[OpenCV](https://opencv.org/)** on võimas C++-s kirjutatud pilditöötlusteek, millest on saanud *de facto* pilditöötluse standard. Sellel on mugav Pythoni liides.
* **[dlib](http://dlib.net/)** on C++ teek, mis rakendab paljusid masinõppe algoritme, sealhulgas mõningaid arvutinägemise algoritme. Sellel on ka Pythoni liides ning seda saab kasutada keerukate ülesannete jaoks, näiteks nägude ja näojoonte tuvastamiseks.

## OpenCV

[OpenCV](https://opencv.org/) peetakse *de facto* pilditöötluse standardiks. See sisaldab paljusid kasulikke, C++-s rakendatud algoritme. OpenCV-d saab kasutada ka Pythonist.

Hea koht OpenCV õppimiseks on [see Learn OpenCV kursus](https://learnopencv.com/getting-started-with-opencv/). Meie õppekava eesmärk pole OpenCV-d õppida, vaid näidata teile mõningaid näiteid selle kasutusvõimalustest ja sellest, kuidas seda kasutada.

### Piltide laadimine

Pilte saab Pythonis mugavalt esitada NumPy massiividena. Näiteks 320 × 200 piksli suurune halltoonides pilt salvestatakse 200 × 320 massiivina ning sama mõõtmetega värvipildi kuju on 200 × 320 × 3 (kolme värvikanali jaoks). Pildi laadimiseks saab kasutada järgmist koodi:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Tavapäraselt kasutab OpenCV värvipiltide jaoks BGR (sinine-roheline-punane) kodeeringut, samal ajal kui ülejäänud Pythoni tööriistad kasutavad tavapärasemat RGB (punane-roheline-sinine)kodeeringut. Pildi õigeks kuvamiseks tuleb see teisendada RGB-värviruumi, kas NumPy massiivi mõõtmeid vahetades või OpenCV funktsiooni kutsudes:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Sama `cvtColor` funktsiooni saab kasutada ka muudeks värviruumiteisendusteks, näiteks pildi teisendamiseks halltoonidesse või HSV (toon-küllastus-väärtus) värviruumi.

OpenCV abil saab laadida ka videokaadreid ükshaaval – näite leiate harjutusest [OpenCV Notebook](OpenCV.ipynb).

### Pilditöötlus

Enne pildi närvivõrku andmist võib olla vaja teha mitu eeltöötlusetappi. OpenCV võimaldab teha palju, sealhulgas järgmist:

* **Suuruse muutmine** pildi puhul, kasutades `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Hägustamine** pildi puhul, kasutades `im = cv2.medianBlur(im,3)` või `im = cv2.GaussianBlur(im, (3,3), 0)`
* Pildi **heleduse ja kontrasti** muutmiseks võib töödelda NumPy massiive, nagu on kirjeldatud [selles Stackoverflow märkuses](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* Kasutada saab [lävendamist](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) funktsioone kutsudes, mis on sageli eelistatav heleduse või kontrasti reguleerimisele. `cv2.threshold`/`cv2.adaptiveThreshold` .
* Pildile saab rakendada eri [teisendusi](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) :
    - **[Afiinsed teisendused](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** on kasulikud, kui soovite ühendada pildi pööramise, suuruse muutmise ja kallutamise ning teate pildil kolme punkti lähte- ja sihtasukohti. Afiinsed teisendused säilitavad paralleelsete sirgete paralleelsuse.
    - **[Perspektiivteisendused](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** on kasulikud, kui teate pildil nelja punkti lähte- ja sihtasukohti. Näiteks kui pildistate nurga all oleva nutitelefoni kaameraga ristkülikukujulist dokumenti ja soovite muuta selle dokumendi kujutise ristkülikukujuliseks.
* Pildi sees liikumise mõistmine, kasutades **[optilist voogu](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Arvutinägemise kasutamise näiteid

Meie [OpenCV Notebookis](OpenCV.ipynb)toome näiteid selle kohta, milliste konkreetsete ülesannete lahendamiseks saab arvutinägemist kasutada:

* **Punktkirjaraamatu foto eeltöötlemine**. Keskendume sellele, kuidas kasutada lävendamist, tunnuste tuvastamist, perspektiivteisendust ja NumPy massiividega töötlemist, et eraldada üksikud punktkirjasümbolid närvivõrgu abil edasiseks klassifitseerimiseks.

![Punktkirjapilt](../../../../../translated_images/et/braille.341962ff76b1bd70.webp) | ![Eeltöödeldud punktkirjapilt](../../../../../translated_images/et/braille-result.46530fea020b03c7.webp) | ![Punktkirjasümbolid](../../../../../translated_images/et/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Pilt failist [OpenCV.ipynb](OpenCV.ipynb)

* **Liikumise tuvastamine videos kaadrite erinevuse abil**. Kui kaamera on paigal, peaksid kaameravoo kaadrid olema üksteisega üsna sarnased. Kuna kaadrid on esitatud massiividena, annab kahe järjestikuse kaadri massiivide lahutamine pikslite erinevuse, mis peaks staatiliste kaadrite puhul olema väike ja pildil märkimisväärse liikumise korral suurenema.

![Videokaadrite ja kaadrite erinevuste pilt](../../../../../translated_images/et/frame-difference.706f805491a0883c.webp)

> Pilt failist [OpenCV.ipynb](OpenCV.ipynb)

* **Liikumise tuvastamine optilise voo abil**. [Optiline voog](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) võimaldab mõista, kuidas üksikud pikslid videokaadrites liiguvad. Optilist voogu on kahte tüüpi:

   - **Tihe optiline voog** arvutab vektorvälja, mis näitab iga piksli puhul, kuhu see liigub
   - **Hõre optiline voog** põhineb pildil mõne eristuva tunnuse valimisel (nt servad)ning nende trajektoori koostamisel kaadrist kaadrisse.

![Optilise voo pilt](../../../../../translated_images/et/optical.1f4a94464579a83a.webp)

> Pilt failist [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Näidisvihikud: OpenCV [proovi OpenCV-d praktikas](OpenCV.ipynb)

Teeme OpenCV-ga katseid, uurides [OpenCV Notebooki](OpenCV.ipynb)

## Kokkuvõte

Mõnikord saab suhteliselt keerukaid ülesandeid, näiteks liikumise või sõrmeotsa tuvastamist, lahendada üksnes arvutinägemise abil. Seetõttu on väga kasulik tunda arvutinägemise põhivõtteid ja teada, mida sellised teegid nagu OpenCV võimaldavad teha.

## 🚀 Väljakutse

Vaata [seda videot](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) AI Show’st, et saada teada Cortic Tigersi projektist ja sellest, kuidas nad lõid plokkidel põhineva lahenduse arvutinägemise ülesannete demokratiseerimiseks roboti abil. Uuri ka teisi sarnaseid projekte, mis aitavad valdkonnaga tutvuda uutel õppijatel.

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Kordamine ja iseseisev õppimine

Loe optilise voo kohta lähemalt [sellest suurepärasest õpetusest](https://learnopencv.com/optical-flow-in-opencv/).

## [Ülesanne](lab/README.md)

Selles laboris filmid lihtsaid žeste ning sinu eesmärk on optilise voo abil eraldada liikumised üles/alla/vasakule/paremale

<img src="../../../../../translated_images/et/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->