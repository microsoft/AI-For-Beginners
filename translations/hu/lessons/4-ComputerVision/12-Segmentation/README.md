# Szegmentálás

Korábban megismerkedtünk az objektumdetektálással, amely lehetővé teszi, hogy azonosítsuk a képen lévő objektumokat az alábbiak előrejelzésével *határolókereteik*. Egyes feladatokhoz azonban nemcsak határolókeretekre, hanem az objektumok pontosabb lokalizálására is szükségünk van. Ezt a feladatot  **szegmentálásnak**.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/23)

A szegmentálás felfogható **pixelbesorolásként**, míg **a kép minden egyes** pixelének meg kell jósolnunk az osztályát (*háttér* pedig az egyik osztály). Két fő szegmentálási algoritmus létezik:

* **Szemantikus szegmentálás** csak a pixel osztályát határozza meg, és nem tesz különbséget az azonos osztályba tartozó különböző objektumok között
* **Példányszintű szegmentálás** az osztályokat különálló példányokra bontja.

Például a példányszintű szegmentálásnál ezek a juhok különböző objektumok, a szemantikus szegmentálásnál viszont az összes juh egyetlen osztályként jelenik meg.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/hu/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> A kép forrása: [ez a blogbejegyzés](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

A szegmentáláshoz különböző neurális hálózati architektúrák használhatók, de mindegyiknek azonos a felépítése. Bizonyos szempontból hasonlít a korábban megismert autoenkóderre, de az eredeti kép lebontása helyett a célunk egy **maszk**. A szegmentáló hálózat tehát a következő részekből áll:

* **Kódoló** jellemzőket nyer ki a bemeneti képből
* **Dekóder** ezeket a jellemzőket alakítja át a **maszk képévé**, amelynek mérete megegyezik a bemeneti képével, csatornáinak száma pedig az osztályok számának felel meg.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/hu/segm.92442f2cb42ff4fa.webp" width="80%">

> A kép forrása: [ez a publikáció](https://arxiv.org/pdf/2001.05566.pdf)

Különösen fontos megemlíteni a szegmentáláshoz használt veszteségfüggvényt. Hagyományos autoenkóderek esetén két kép hasonlóságát kell mérnünk, ehhez pedig használhatjuk a négyzetes középhibát (MSE) erre. Szegmentálásnál a célmaszk kép minden egyes pixele az osztály sorszámát jelöli (one-hot kódolással a harmadik dimenzió mentén), ezért osztályozásra specializált veszteségfüggvényeket kell használnunk: a keresztentrópia-veszteséget, amelyet az összes pixelre átlagolunk. Ha a maszk bináris, **bináris keresztentrópia-veszteséget** (BCE) használunk.

> ✅ Az one-hot kódolás egy olyan módszer, amellyel egy osztálycímkét az osztályok számával megegyező hosszúságú vektorrá alakíthatunk. Erről a technikáról [ebben a cikkben](https://datagy.io/sklearn-one-hot-encode/) olvashatsz.

## Szegmentálás orvosi képalkotásban

Ebben a leckében a szegmentálást a gyakorlatban is kipróbáljuk: a hálózatot arra tanítjuk, hogy felismerje az emberi anyajegyeket (más néven nevi) orvosi képeken. A képek a PH² dermatoszkópos képadatbázisból származnak, amelyet [Mendonça és munkatársai 2013-as tanulmánya](https://doi.org/10.1109/EMBC.2013.6610779)ismertet. Az előző archívumhivatkozás nem érhető el, és egy jelenleg engedélyezett letöltési forrást, valamint annak feltételeit nem sikerült ellenőrizni. A folytatás előtt olvasd el az adathalmaz beállításáról szóló megjegyzést az egyik jegyzetfüzetben. Az adathalmaz 200 képet tartalmaz, három osztályba sorolva: tipikus anyajegy, atipikus anyajegy és melanoma. Minden képhez tartozik egy megfelelő **maszk** amely körvonalazza az anyajegyet.

> ✅ Ez a technika különösen alkalmas az ilyen típusú orvosi képalkotásra, de milyen más valós alkalmazásokat tudnál elképzelni?

<img alt="navi" src="../../../../../translated_images/hu/navi.2f20b727910110ea.webp"/>

> Kép a PH<sup>2</sup> adatbázisból

Olyan modellt fogunk tanítani, amely bármelyik anyajegyet képes elkülöníteni a háttértől.

## ✍️ Gyakorlatok: szemantikus szegmentálás

Nyisd meg az alábbi jegyzetfüzeteket, hogy többet tudj meg a különböző szemantikus szegmentálási architektúrákról, gyakorold a használatukat, és lásd őket működés közben.

* [Szemantikus szegmentálás PyTorch segítségével](SemanticSegmentationPytorch.ipynb)
* [Szemantikus szegmentálás TensorFlow segítségével](SemanticSegmentationTF.ipynb)

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Összefoglalás

A szegmentálás rendkívül hatékony képosztályozási technika: a határolókereteken túl, pixelszintű osztályozást tesz lehetővé. Többek között az orvosi képalkotásban is alkalmazzák.

## 🚀 Kihívás

A testszegmentálás csak egyike azoknak a gyakori feladatoknak, amelyeket emberekről készült képeken végezhetünk. További fontos feladatok például a **vázdetektálás** és a **pózdetektálás**. Próbáld ki az [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) könyvtárat, és nézd meg, hogyan használható a pózdetektálás.

## Áttekintés és önálló tanulás

Ez a [Wikipédia-cikk](https://wikipedia.org/wiki/Image_segmentation) jó áttekintést nyújt a technika különféle alkalmazásairól. Ismerkedj meg önállóan a terület példányszintű szegmentálással és panoptikus szegmentálással foglalkozó részterületeivel.

## [Feladat](lab/README.md)

Ebben a laborfeladatban próbáld ki az **emberi test szegmentálását** a [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) adathalmazzal a Kaggle-ről.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->