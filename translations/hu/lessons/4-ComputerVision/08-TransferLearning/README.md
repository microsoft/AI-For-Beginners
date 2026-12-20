# Előre betanított hálózatok és transzfertanulás

A CNN-ek betanítása sok időt vehet igénybe, és ehhez a feladathoz sok adatra van szükség. Az idő nagy részét azonban annak megtanulása teszi ki, hogy melyek azok az alacsony szintű szűrők, amelyekkel a hálózat mintákat tud kinyerni a képekből. Felmerül a kérdés: használhatunk-e egy másik adathalmazon betanított neurális hálózatot, és alakíthatjuk át úgy, hogy teljes betanítási folyamat nélkül osztályozzon különböző képeket?

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Ezt a megközelítést **transzfertanulásnak**, nevezzük, mert az egyik neurális hálózati modelltől bizonyos ismereteket átviszünk egy másikba. A transzfertanulás során általában egy előre betanított modellel kezdünk, amelyet valamilyen nagyméretű képadathalmazon, például az **ImageNet**. adathalmazon tanítottak be. Ezek a modellek már jól ki tudják nyerni az általános képek különféle jellemzőit, és sok esetben jó eredményt érhetünk el, ha egyszerűen osztályozót építünk a kinyert jellemzőkre.

> ✅ A transzfertanulás kifejezéssel más tudományterületeken is találkozhatunk, például az oktatásban. Azt a folyamatot jelöli, amikor az egyik területen megszerzett ismereteket egy másik területen alkalmazzuk.

## Előre betanított modellek jellemzőkinyerőként

Az előző részben tárgyalt konvolúciós hálózatok több rétegből álltak, amelyek mindegyikének az a feladata, hogy jellemzőket nyerjen ki a képből. Ez az alacsony szintű pixelkombinációktól indul (például a vízszintes/vonalak vagy vonások)felismerésétől egészen a jellemzők magasabb szintű kombinációiig, amelyek például egy szemnek vagy lángnak felelnek meg. Ha egy CNN-t kellően nagy, általános és változatos képadathalmazon tanítunk be, akkor a hálózatnak meg kell tanulnia kinyerni ezeket a közös jellemzőket.

A Keras és a PyTorch is tartalmaz olyan függvényeket, amelyekkel könnyen betölthetők egyes elterjedt architektúrák előre betanított neurális hálózati súlyai; a legtöbbet ImageNet-képeken tanították be. A leggyakrabban használt modelleket az előző lecke [CNN-architektúrák](../07-ConvNets/CNN_Architectures.md) oldala ismerteti. Érdemes lehet megfontolni az alábbiak egyikének használatát:

* **VGG-16/VGG-19** viszonylag egyszerű modellek, amelyek mégis jó pontosságot nyújtanak, ezért jó kiindulópontot jelentenek a transzfertanulás működésének megismeréséhez. Ugyanakkor nagy méretűek (a VGG-16 súlyai körülbelül 500 MB-ot foglalnak), ezért éles projektekben az újabb modellekkel, például a ResNettel gyakran jobb pontosság érhető el adott méret mellett.
* **A ResNet** a Microsoft Research által 2015-ben javasolt modellek családja. Több rétegük van, mint a VGG-nek, de általában pontosabbak, és kevesebb paramétert igényelnek.
* **A MobileNet** csökkentett méretű modellek családja, amely alkalmas mobileszközökön való használatra. Akkor használd őket, ha korlátozottak az erőforrásaid, és egy kis pontosságvesztés elfogadható.

Íme néhány példa a VGG-16 hálózat által egy macskáról készült képből kinyert jellemzőkre:

![A VGG-16 által kinyert jellemzők](../../../../../translated_images/hu/features.6291f9c7ba3a0b95.webp)

## Macskák és kutyák adathalmaz

Ebben a példában a [Cats and Dogs](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste)adathalmazt használjuk, amely nagyon közel áll egy valós életbeli képosztályozási feladathoz.

## ✍️ Gyakorlat: transzfertanulás

Nézzük meg a transzfertanulást működés közben a megfelelő jegyzetfüzetekben:

* [Transzfertanulás – PyTorch](TransferLearningPyTorch.ipynb)
* [Transzfertanulás – TensorFlow](TransferLearningTF.ipynb)

## Ellenséges macska vizualizálása

Az előre betanított neurális hálózat különféle mintákat tartalmaz a *„agyában”,*, köztük az **ideális macska** (elképzelését, valamint az ideális kutyáét, zebráét stb.). Érdekes lenne valahogyan **láthatóvá tenni ezt a képet**. Ez azonban nem egyszerű, mert a minták a hálózat súlyai között szétszórva helyezkednek el, és hierarchikus struktúrába rendeződnek.

Az egyik lehetséges megközelítés, hogy egy véletlenszerű képből indulunk ki, majd megpróbáljuk a **gradienscsökkenéses optimalizálás** módszerével úgy módosítani a képet, hogy a hálózat macskának kezdje felismerni. 

![Képoptimalizálási ciklus](../../../../../translated_images/hu/ideal-cat-loop.999fbb8ff306e044.webp)

Ha azonban ezt tesszük, valami olyasmit kapunk, ami nagyon hasonlít a véletlenszerű zajra. Ennek oka, hogy *sokféleképpen elérhetjük, hogy a hálózat macskának gondolja a bemeneti képet,*, köztük olyan módokon is, amelyek vizuálisan értelmetlenek. Bár ezek a képek sok, macskákra jellemző mintázatot tartalmaznak, semmi sem biztosítja, hogy vizuálisan megkülönböztethetőek legyenek.

Az eredmény javítására egy újabb tagot adhatunk a veszteségfüggvényhez, amelyet **variációs veszteségnek**. nevezünk. Ez egy olyan mérőszám, amely megmutatja, mennyire hasonlítanak egymásra a kép szomszédos képpontjai. A variációs veszteség minimalizálásával simábbá tehető a kép, és eltávolítható belőle a zaj, így tetszetősebb mintázatok válnak láthatóvá. Íme néhány példa ilyen „ideális” képekre, amelyeket a modell nagy valószínűséggel macskának, illetve zebrának osztályoz:

![Ideális macska](../../../../../translated_images/hu/ideal-cat.203dd4597643d6b0.webp) | ![Ideális zebra](../../../../../translated_images/hu/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideális macska* | *Ideális zebra*

Hasonló megközelítéssel úgynevezett **ellenséges támadásokat** is végrehajthatunk egy neurális hálózat ellen. Tegyük fel, hogy be akarjuk csapni a neurális hálózatot, hogy a kutyát macskának lássa. Ha veszünk egy képet egy kutyáról, amelyet a hálózat kutyaként ismer fel, akkor a gradienscsökkenéses optimalizálással kissé módosíthatjuk, amíg a hálózat macskaként nem kezdi osztályozni:

![Egy kutya képe](../../../../../translated_images/hu/original-dog.8f68a67d2fe0911f.webp) | ![Macskaként osztályozott kutya képe](../../../../../translated_images/hu/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Egy kutya eredeti képe* | *Macskaként osztályozott kutya képe*

Az eredmények reprodukálásához szükséges kódot az alábbi jegyzetfüzetben találod:

* [Ideális és ellenséges macska – TensorFlow](AdversarialCat_TF.ipynb)
## Összegzés

A transzfertanulással gyorsan összeállíthatsz egy egyedi objektumosztályozási feladathoz használható osztályozót, és nagy pontosságot érhetsz el. Láthatod, hogy az általunk most megoldott összetettebb feladatok nagyobb számítási teljesítményt igényelnek, és CPU-n nem oldhatók meg könnyen. A következő egységben egy könnyebb megvalósítással próbáljuk meg ugyanazt a modellt kisebb számítási erőforrások felhasználásával betanítani, ami csak kissé alacsonyabb pontosságot eredményez.

## 🚀 Kihívás

A kísérő jegyzetfüzetek alján megjegyzések találhatók arról, hogy a transzfertanulás valamivel hasonlóbb betanító adatokkal működik a legjobban (például egy új állatfajjal). Kísérletezz teljesen új típusú képekkel, és nézd meg, milyen jól vagy rosszul teljesítenek a transzfertanulási modelljeid.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Áttekintés és önálló tanulás

Olvasd el a [TrainingTricks.md](TrainingTricks.md) fájlt, hogy többet tudj meg a modellek betanításának más módszereiről.

## [Feladat](lab/README.md)

Ebben a laborban valós életből származó [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets adathalmazt használunk, amely 37 macska- és kutyafajtát tartalmaz, és transzfertanulásos osztályozót készítünk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->