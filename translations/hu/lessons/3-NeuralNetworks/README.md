# Bevezetés a neurális hálózatokba

![A neurális hálózatok bevezetőjének összefoglalása rajzos formában](../../../../translated_images/hu/ai-neuralnetworks.1c687ae40bc86e83.webp)

Ahogy a bevezetőben is tárgyaltuk, az intelligencia elérésének egyik módja egy **számítógépes modell** vagy egy **mesterséges agy**. betanítása. A 20. század közepe óta a kutatók különböző matematikai modellekkel kísérleteztek, míg az utóbbi években ez az irány rendkívül sikeresnek bizonyult. Az agy ilyen matematikai modelljeit **neurális hálózatoknak**.

> Neurális hálózatokat néha *mesterséges neurális hálózatoknak*, is neveznek, hogy jelezzék: modellekről beszélünk, nem valódi neuronhálózatokról.

## Gépi tanulás

A neurális hálózatok a tágabb, úgynevezett **gépi tanulás**, részét képezik, amelynek célja adatok felhasználásával olyan számítógépes modellek betanítása, amelyek képesek problémákat megoldani. A gépi tanulás a mesterséges intelligencia jelentős részét alkotja, a klasszikus gépi tanulással azonban ebben a tananyagban nem foglalkozunk.

> Látogass el különálló **[Gépi tanulás kezdőknek](http://github.com/microsoft/ml-for-beginners)** tananyagunkhoz, hogy többet tudj meg a klasszikus gépi tanulásról.

A gépi tanulásban feltételezzük, hogy rendelkezésünkre áll példák valamely adathalmaza, **X**, és a hozzájuk tartozó kimeneti értékek **Y**. A példák gyakran N-dimenziós vektorok, amelyek **jellemzőkből**, állnak; a kimeneteket pedig **címkéknek nevezik**.

A gépi tanulás két leggyakoribb problémáját vizsgáljuk meg:

* **Osztályozás**, amikor egy bemeneti objektumot két vagy több osztály valamelyikébe kell sorolnunk.
* **Regresszió**, amikor minden bemeneti mintához egy számértéket kell megjósolnunk.

> Ha a bemeneteket és kimeneteket tenzorként ábrázoljuk, a bemeneti adathalmaz egy M&times;×N méretű mátrix, ahol M a minták száma, N pedig a jellemzők száma. A kimeneti címkék, Y, egy M méretű vektort alkotnak.

Ebben a tananyagban kizárólag a neurális hálózati modellekre összpontosítunk.

## Egy neuron modellje

A biológiából tudjuk, hogy az agyunk idegsejtekből áll (neuronokból), amelyek mindegyikének több „bemenete” van (dendritje) és egyetlen „kimenete” (axonja). A dendritek és az axonok egyaránt képesek elektromos jeleket vezetni, a közöttük lévő kapcsolatok – az úgynevezett szinapszisok – vezetőképessége pedig változó lehet; ezt a neurotranszmitterek szabályozzák.

![Egy neuron modellje](../../../../translated_images/hu/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Egy neuron modellje](../../../../translated_images/hu/artneuron.1a5daa88d20ebe6f.webp)
----|----
Valódi neuron *([Kép](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) a Wikipédiáról)* | Mesterséges neuron *(A szerző képe)*

Így egy neuron legegyszerűbb matematikai modellje több bemenetet tartalmaz: X<sub>1</sub>, ..., X<sub>N</sub> és egy Y kimenetet, valamint a W súlyok sorozatát<sub>1</sub>, ..., W<sub>N</sub>. A kimenet kiszámítása a következőképpen történik:

<img src="../../../../translated_images/hu/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

ahol f egy nemlineáris **aktivációs függvény**.

> A neuron korai modelljeit a klasszikus tanulmány írta le: [Az idegi tevékenységben rejlő eszmék logikai kalkulusa](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) Warren McCullock és Walter Pitts 1943-as munkája. Donald Hebb „[A viselkedés szerveződése: neuropszichológiai elmélet](https://books.google.com/books?id=VNetYrB8EBoC)” című könyvében javaslatot tett arra, hogyan lehet betanítani ezeket a hálózatokat.

## Ebben a részben

Ebben a részben a következőkről tanulunk:
* [Perceptron](03-Perceptron/README.md), a kétosztályos osztályozás egyik legkorábbi neurálishálózat-modellje
* [Többrétegű hálózatok](04-OwnFramework/README.md) egy hozzájuk tartozó jegyzetfüzettel [hogyan építsük fel saját keretrendszerünket](04-OwnFramework/OwnFramework.ipynb)
* [Neurálishálózat-keretrendszerek](05-Frameworks/README.md), a következő jegyzetfüzetekkel: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) és [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Túltanulás](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->