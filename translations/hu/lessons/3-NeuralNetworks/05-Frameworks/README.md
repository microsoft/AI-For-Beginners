# Neurális hálózati keretrendszerek

Mint már megtanultuk, a neurális hálózatok hatékony betanításához két dolgot kell tennünk:

* Műveleteket kell végeznünk tenzorokon, például szoroznunk, összeadnunk, és függvényeket, például szigmoidot vagy softmaxot kell kiszámítanunk
* Ki kell számítanunk minden kifejezés gradiensét, hogy gradienscsökkentéssel optimalizálhassunk

## [Óra előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Bár a `numpy` könyvtár képes az első rész elvégzésére, szükségünk van valamilyen módszerre a gradiensek kiszámításához. Az [általunk készített keretrendszerben](../04-OwnFramework/OwnFramework.ipynb) az előző részben manuálisan kellett megírnunk az összes deriváltfüggvényt a `backward` metódusban, amely a visszaterjesztést végzi. Ideális esetben egy keretrendszer lehetővé teszi számunkra, hogy bármilyen kifejezés gradiensét kiszámítsuk, *bármilyen kifejezését* amit definiálni tudunk.

Egy másik fontos szempont, hogy GPU-n vagy más speciális számítási egységeken, például [TPU-n](https://en.wikipedia.org/wiki/Tensor_Processing_Unit)is tudjunk számításokat végezni. A mély neurális hálózatok betanítása *sok* számítást igényel, és nagyon fontos, hogy ezeket a számításokat párhuzamosítani tudjuk a GPU-kon.

> ✅ A **párhuzamosítás** egy számítás esetében azt jelenti, hogy a független részeket egyszerre hajtjuk végre, például egy GPU több feldolgozóegységén vagy több eszközön.

Két széles körben használt neurális hálózati keretrendszer a [TensorFlow](https://www.tensorflow.org/) és a [PyTorch](https://pytorch.org/). Mindkettő biztosít tenzorműveleteket és automatikus deriválást. [A Keras](https://keras.io/keras_3/) magasabb szintű modellépítési és betanítási API-kat kínál; a Keras 3 a TensorFlow-t, a PyTorchot vagy a JAX-ot is használhatja háttérrendszerként. [A PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) magasabb szintű betanítási eszközöket biztosít a PyTorchhoz.

Alacsony szintű API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
Magas szintű API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> A Keras 3 PyTorchon vagy JAX-on is futtatható, ezért ez a táblázat a szokásos párosítást mutatja, nem az egyetlen lehetségeset.

**Mindkét keretrendszer alacsony szintű API-jai** lehetővé teszik úgynevezett **számítási gráfok**. létrehozását. Ez a gráf határozza meg, hogyan számítjuk ki a kimenetet, (általában a veszteségfüggvényt,) a megadott bemeneti paraméterekkel, és számításra küldhető a GPU-ra, ha az rendelkezésre áll. Léteznek függvények a számítási gráf deriválására és a gradiensek kiszámítására, amelyek aztán a modellparaméterek optimalizálására használhatók.

**A magas szintű API-k** megkönnyítik a neurális hálózatok felépítését és betanítását. Egy egyszerű modell rétegek sorozata lehet, az összetettebb modellek pedig elágazásokat vagy megosztott rétegeket is tartalmazhatnak. A Keras biztosít egy `fit` metódust; más könyvtárak eltérően szervezhetik a betanítási felületeiket.

A magas szintű API segítségével nagyon gyorsan összeállíthatók a szokásos neurális hálózatok, anélkül hogy sok apró részlettel kellene foglalkoznunk. Ugyanakkor az alacsony szintű API sokkal nagyobb irányítást biztosít a betanítási folyamat felett, ezért gyakran használják kutatásban, amikor új neurális hálózati architektúrákkal dolgozunk.

Azt is fontos megérteni, hogy a két API együtt is használható: például alacsony szintű API-val kidolgozhatjuk saját hálózati rétegarchitektúránkat, majd felhasználhatjuk egy magas szintű API-val összeállított és betanított nagyobb hálózatban. Vagy definiálhatunk egy hálózatot magas szintű API-val, rétegek sorozataként, majd saját, alacsony szintű betanítási ciklussal optimalizálhatjuk. Mindkét API ugyanazokat az alapvető fogalmakat használja, és úgy tervezték őket, hogy jól működjenek együtt.

## Tanulás

A kurzus legtöbb tananyagát PyTorchhoz és TensorFlow-hoz is biztosítjuk. Kiválaszthatod a számodra megfelelő keretrendszert, és csak a hozzá tartozó jegyzetfüzeteket dolgozhatod fel. Ha nem tudod, melyik keretrendszert válaszd, olvass el néhány internetes beszélgetést a következő témáról: **PyTorch kontra TensorFlow**. Mindkét keretrendszert kipróbálhatod, hogy jobban megismerd őket.

Ahol lehet, az egyszerűség kedvéért magas szintű API-kat használunk. Fontosnak tartjuk azonban, hogy megértsük, hogyan működnek a neurális hálózatok az alapoktól, ezért kezdetben alacsony szintű API-val és tenzorokkal dolgozunk. Ha viszont gyorsan szeretnél haladni, és nem akarsz sok időt tölteni ezeknek a részleteknek a tanulásával, kihagyhatod őket, és egyből a magas szintű API-kat bemutató jegyzetfüzetekkel kezdhetsz.

## ✍️ Gyakorlatok: keretrendszerek

A tanulást a következő jegyzetfüzetekkel folytasd:

Alacsony szintű API | [TensorFlow+Keras-jegyzetfüzet](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
Magas szintű API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Miután elsajátítottuk a keretrendszereket, tekintsük át a túlillesztés fogalmát.

# Túlillesztés

A túlillesztés rendkívül fontos fogalom a gépi tanulásban, és nagyon fontos, hogy helyesen értsük!

Tekintsük az alábbi feladatot: közelítsünk meg 5 pontot, amelyeket (a `x` lenti grafikonok):

![lineáris](../../../../../translated_images/hu/overfit1.f24b71c6f652e59e.webp) | ![túlillesztett](../../../../../translated_images/hu/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineáris modell, 2 paraméter** | **Nemlineáris modell, 7 paraméter**
Betanítási hiba = 5,3 | Betanítási hiba = 0
Validációs hiba = 5,1 | Validációs hiba = 20

* A bal oldalon jó egyenes vonalú közelítést látunk. Mivel a paraméterek száma megfelelő, a modell helyesen ragadja meg a pontok eloszlásának lényegét.
* A jobb oldalon a modell túl nagy kapacitású. Mivel csak 5 pontunk van, a modellnek pedig 7 paramétere, úgy tudja beállítani magát, hogy minden ponton áthaladjon, így a betanítási hiba 0 lesz. Ez azonban megakadályozza, hogy a modell felismerje az adatok mögötti helyes mintázatot, ezért a validációs hiba nagyon magas.

Nagyon fontos megtalálni a megfelelő egyensúlyt a modell összetettsége, (a paraméterek száma) és a betanítási minták száma között.

## Miért fordul elő túlillesztés?

  * Nincs elég betanítási adat
  * Túl nagy kapacitású modell
  * Túl sok zaj a bemeneti adatokban

## Hogyan ismerhető fel a túlillesztés?

Ahogy a fenti grafikonon látható, a túlillesztést a nagyon alacsony betanítási hiba és a magas validációs hiba jelezheti. A betanítás során általában azt látjuk, hogy a betanítási és a validációs hiba is csökkenni kezd, majd egy bizonyos ponton a validációs hiba csökkenése megállhat, és növekedni kezdhet. Ez a túlillesztés jele, és arra utal, hogy valószínűleg ezen a ponton kell leállítanunk a betanítást (vagy legalább pillanatfelvételt kell készítenünk a modellről).

![túlillesztés](../../../../../translated_images/hu/Overfitting.408ad91cd90b4371.webp)

## Hogyan előzhető meg a túlillesztés?

Ha azt látod, hogy túlillesztés történik, a következők egyikét teheted:

 * Növeld a betanítási adatok mennyiségét
 * Csökkentsd a modell összetettségét
 * Használj valamilyen [regularizációs technikát](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), például [Dropoutot](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), amelyet később tárgyalunk.

## Túlillesztés és a torzítás-variancia kompromisszum

A túlillesztés valójában egy általánosabb, a statisztikában ismert probléma egyik esete, amelynek neve: [torzítás-variancia kompromisszum](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Ha megvizsgáljuk a modellünk hibájának lehetséges forrásait, kétféle hibát különböztethetünk meg:

* **Torzításból eredő hibák** akkor keletkeznek, ha az algoritmusunk nem képes helyesen megragadni a betanítási adatok közötti kapcsolatot. Ennek oka lehet, hogy a modellünk nem elég nagy kapacitású (**alulillesztés**).
* **Varianciából eredő hibák**, akkor keletkeznek, ha a modell a bemeneti adatok zaját közelíti ahelyett, hogy az értelmes összefüggést tanulná meg (**túlillesztés**).

A torzítás-variancia felosztás szerint a nagy varianciájú modell illeszkedik a betanítási adatok zajához, ezért a betanítási hiba tovább csökkenhet, miközben a validációs hiba növekedni kezd. **Korai leállítás** azt jelenti, hogy akkor fejezzük be a betanítást, amikor a validációs hiba már nem javul. A regularizáció a túlillesztés csökkentésének egy másik módja. Egyik módszer sem garantálja, hogy a modell jól általánosít majd.

## Összefoglalás

Ebben a leckében megismerted a két legnépszerűbb MI-keretrendszer, a TensorFlow és a PyTorch különböző API-jai közötti eltéréseket. Emellett egy nagyon fontos témáról, a túlillesztésről is tanultál.

## 🚀 Kihívás

A kapcsolódó jegyzetfüzetek alján „feladatokat” találsz; dolgozd végig a jegyzetfüzeteket, és oldd meg a feladatokat.

## [Óra utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Áttekintés és önálló tanulás

Nézz utána a következő témáknak:

- TensorFlow
- PyTorch
- Túlillesztés

Gondold végig a következő kérdéseket:

- Mi a különbség a TensorFlow és a PyTorch között?
- Mi a különbség a túlillesztés és az alulillesztés között?

## [Feladat](lab/README.md)

Ebben a laborfeladatban két osztályozási problémát kell megoldanod egyrétegű és többrétegű, teljesen összekapcsolt hálózatokkal, PyTorch vagy TensorFlow használatával.

* [Útmutató](lab/README.md)
* [Jegyzetfüzet](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->