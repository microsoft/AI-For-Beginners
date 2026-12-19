# Bevezetés a számítógépes látásba

[Számítógépes látás](https://wikipedia.org/wiki/Computer_vision) olyan tudományterület, amelynek célja, hogy a számítógépek magas szintű megértésre tegyenek szert a digitális képek kapcsán. Ez meglehetősen tág meghatározás, mert *megértés* sokféle dolgot jelenthet, például egy objektum megtalálását a képen (**objektumfelismerés**)vagy annak megértését, hogy mi történik (**eseményfelismerés**), egy kép szöveges leírását vagy egy jelenet 3D-s rekonstrukcióját. Az emberi képekhez kapcsolódó speciális feladatok is léteznek: például az életkor és az érzelmek becslése, az arcok felismerése és azonosítása, valamint a 3D-s póz becslése.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/11)

A számítógépes látás egyik legegyszerűbb feladata a **képosztályozás**.

A számítógépes látást gyakran a mesterséges intelligencia egyik ágának tekintik. Manapság a legtöbb számítógépes látási feladatot neurális hálózatok segítségével oldják meg. Ebben a részben többet is megtudunk a számítógépes látáshoz használt neurális hálózatok speciális típusáról, a [konvolúciós neurális hálózatokról](../07-ConvNets/README.md).

Mielőtt azonban betáplálnád a képet egy neurális hálózatba, sok esetben érdemes algoritmikus módszerekkel javítani a képen.

Számos Python-könyvtár áll rendelkezésre képfeldolgozáshoz:

* **[imageio](https://imageio.readthedocs.io/en/stable/)** különböző képformátumok olvasására/és írására használható. Az ffmpeg-et is támogatja, amely hasznos eszköz videóképkockák képekké alakítására.
* **[Pillow](https://pillow.readthedocs.io/en/stable/index.html)** (más néven PIL) valamivel nagyobb tudású, és olyan képmódosításokat is támogat, mint például a morfálás és a paletta beállítása.
* **[OpenCV](https://opencv.org/)** egy C++ nyelven írt, nagy teljesítményű képfeldolgozó könyvtár, amely a képfeldolgozás *de facto* szabványává vált. Kényelmes Python-felülettel rendelkezik.
* **[dlib](http://dlib.net/)** egy C++ könyvtár, amely számos gépi tanulási algoritmust valósít meg, köztük a számítógépes látás algoritmusait is. Python-felülettel is rendelkezik, és olyan összetett feladatokhoz is használható, mint az arc- és arcpontfelismerés.

## OpenCV

[Az OpenCV](https://opencv.org/) a képfeldolgozás *de facto* szabványának tekinthető. Számos hasznos, C++ nyelven megvalósított algoritmust tartalmaz. Az OpenCV Pythonból is meghívható.

Az OpenCV elsajátításához jó kiindulópont [ez az OpenCV-t bemutató tanfolyam](https://learnopencv.com/getting-started-with-opencv/). A tananyagunk célja nem az OpenCV megtanítása, hanem annak bemutatása, hogy mikor és hogyan használható.

### Képek betöltése

A képek Pythonban kényelmesen ábrázolhatók NumPy-tömbökként. Például egy 320×200 képpontos szürkeárnyalatos kép egy 200×320-as tömbben tárolható, az azonos méretű színes képek alakja pedig 200×320×3 (a 3 színcsatorna miatt). Egy kép betöltéséhez a következő kódot használhatod:

```python
import cv2
import matplotlib.pyplot as plt

im = cv2.imread('image.jpeg')
plt.imshow(im)
```

Az OpenCV hagyományosan a BGR (kék-zöld-piros) kódolást használja a színes képekhez, míg a többi Python-eszköz a hagyományosabb RGB- (piros-zöld-kék)kódolást használja. Ahhoz, hogy a kép helyesen jelenjen meg, át kell alakítanod az RGB színtérbe: vagy felcseréled a NumPy-tömb dimenzióit, vagy meghívsz egy OpenCV-függvényt:

```python
im = cv2.cvtColor(im,cv2.COLOR_BGR2RGB)
```

Ugyanez a `cvtColor` függvény más színtér-átalakításokra is használható, például a kép szürkeárnyalatossá vagy HSV-vé (árnyalat-telítettség-érték) színtérbe alakítására.

Az OpenCV segítségével videóképkockákat is betölthetsz egymás után – erre példát találsz a feladatban, a [OpenCV-jegyzetfüzetben](OpenCV.ipynb).

### Képfeldolgozás

Mielőtt betáplálnád a képet egy neurális hálózatba, érdemes lehet néhány előfeldolgozási lépést alkalmazni. Az OpenCV sok mindenre képes, például:

* **Átméretezés** a kép átméretezése a `im = cv2.resize(im, (320,200),interpolation=cv2.INTER_LANCZOS)`
* **Elmosás** a kép elmosása a `im = cv2.medianBlur(im,3)` vagy a `im = cv2.GaussianBlur(im, (3,3), 0)`
* A kép **fényerejének és kontrasztjának** módosítása NumPy-tömbműveletekkel végezhető el, ahogyan azt [ez a Stackoverflow-bejegyzés ismerteti](https://stackoverflow.com/questions/39308030/how-do-i-increase-the-contrast-of-an-image-in-python-opencv).
* A [küszöbölés](https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html) alkalmazása a `cv2.threshold`/`cv2.adaptiveThreshold` függvények meghívásával gyakran előnyösebb, mint a fényerő vagy a kontraszt beállítása.
* Különböző [transzformációk](https://docs.opencv.org/4.5.5/da/d6e/tutorial_py_geometric_transformations.html) alkalmazása a képre:
    - **[Affin transzformációk](https://docs.opencv.org/4.5.5/d4/d61/tutorial_warp_affine.html)** akkor lehetnek hasznosak, ha forgatást, átméretezést és nyírást szeretnél kombinálni a képen, és ismered a kép három pontjának forrás- és célhelyét. Az affin transzformációk megőrzik a párhuzamos egyenesek párhuzamosságát.
    - **[Perspektivikus transzformációk](https://medium.com/analytics-vidhya/opencv-perspective-transformation-9edffefb2143)** akkor lehetnek hasznosak, ha ismered a kép négy pontjának forrás- és célhelyét. Például ha egy téglalap alakú dokumentumról okostelefonnal, ferdén készítesz képet, és magáról a dokumentumról szeretnél egy téglalap alakú képet készíteni.
* A képen belüli mozgás megértése **[optikai áramlás használatával](https://docs.opencv.org/4.5.5/d4/dee/tutorial_optical_flow.html)**.

## Példák a számítógépes látás használatára

Az [OpenCV-jegyzetfüzetünkben](OpenCV.ipynb)néhány példát mutatunk arra, hogyan használható a számítógépes látás konkrét feladatok elvégzésére:

* **Braille-írást tartalmazó könyv fényképének előfeldolgozása**. Bemutatjuk, hogyan használhatunk küszöbölést, jellemzőfelismerést, perspektivikus transzformációt és NumPy-műveleteket az egyes Braille-jelek elkülönítésére, hogy azokat egy neurális hálózat osztályozhassa.

![Braille-kép](../../../../../translated_images/hu/braille.341962ff76b1bd70.webp) | ![Előfeldolgozott Braille-kép](../../../../../translated_images/hu/braille-result.46530fea020b03c7.webp) | ![Braille-jelek](../../../../../translated_images/hu/braille-symbols.0159185ab69d5339.webp)
----|-----|-----

> Kép innen: [OpenCV.ipynb](OpenCV.ipynb)

* **Mozgás érzékelése videón képkockakülönbségek alapján**. Ha a kamera rögzített, akkor a kamerából érkező képkockák meglehetősen hasonlóak lesznek egymáshoz. Mivel a képkockákat tömbök ábrázolják, két egymást követő képkocka tömbjeinek kivonásával megkapjuk a képpontok különbségét. Ez álló képkockák esetén kicsi lesz, jelentős mozgás esetén pedig megnő.

![Videóképkockák és a képkockák közötti különbségek képe](../../../../../translated_images/hu/frame-difference.706f805491a0883c.webp)

> Kép innen: [OpenCV.ipynb](OpenCV.ipynb)

* **Mozgás érzékelése optikai áramlással**. [Az optikai áramlás](https://docs.opencv.org/3.4/d4/dee/tutorial_optical_flow.html) segítségével megérthetjük, hogyan mozognak az egyes képpontok a videóképkockákon. Az optikai áramlásnak két típusa van:

   - **Sűrű optikai áramlás** kiszámítja azt a vektormezőt, amely minden képponthoz megmutatja, merre mozog
   - **Ritka optikai áramlás** a kép néhány jellegzetes jellemzőpontjának kiválasztásán (például éleken)alapul, majd képkockáról képkockára meghatározza a pályájukat.

![Az optikai áramlás képe](../../../../../translated_images/hu/optical.1f4a94464579a83a.webp)

> Kép innen: [OpenCV.ipynb](OpenCV.ipynb)

## ✍️ Példajegyzetfüzetek: OpenCV [Próbáld ki az OpenCV-t működés közben](OpenCV.ipynb)

Végezzünk néhány kísérletet az OpenCV-vel, és fedezzük fel az [OpenCV-jegyzetfüzetet](OpenCV.ipynb)

## Összefoglalás

A viszonylag összetett feladatok, például a mozgás vagy az ujjbegyek felismerése, néha kizárólag számítógépes látással is megoldhatók. Ezért nagyon hasznos ismerni a számítógépes látás alapvető módszereit, és azt, hogy mire képesek az olyan könyvtárak, mint az OpenCV.

## 🚀 Kihívás

Nézd meg [ezt a videót](https://docs.microsoft.com/shows/ai-show/ai-show--2021-opencv-ai-competition--grand-prize-winners--cortic-tigers--episode-32?WT.mc_id=academic-77998-cacaste) az AI Show-ból, amelyből megismerheted a Cortic Tigers projektet, és azt, hogyan készítettek egy blokkalapú megoldást a számítógépes látási feladatok robot segítségével történő, széles körű elérhetővé tételére. Keress további hasonló projekteket, amelyek segítik az új tanulókat a terület megismerésében.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/12)

## Áttekintés és önálló tanulás

Olvass többet az optikai áramlásról [ebben a nagyszerű útmutatóban](https://learnopencv.com/optical-flow-in-opencv/).

## [Feladat](lab/README.md)

Ebben a laborfeladatban egy egyszerű mozdulatokat tartalmazó videóval dolgozol, és az a célod, hogy optikai áramlással felismerd a felfelé,/lefelé,/balra és/jobbra irányuló mozgásokat.

<img src="../../../../../translated_images/hu/palm-movement.341495f0e9c47da3.webp" width="30%" alt="Palm Movement Frame"/>

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->