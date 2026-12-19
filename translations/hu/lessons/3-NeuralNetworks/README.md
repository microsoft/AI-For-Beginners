# Bevezetés a neurális hálózatokba

![A neurális hálózatok bevezető anyagának összefoglalása egy firkán](../../../../translated_images/hu/ai-neuralnetworks.1c687ae40bc86e83.webp)

Ahogy a bevezetőben említettük, az intelligencia elérésének egyik módja egy **számítógépes modell** vagy egy **mesterséges agy**. A 20. század közepe óta a kutatók különféle matematikai modellekkel kísérleteztek, mígnem az utóbbi években ez az irány rendkívül sikeresnek bizonyult. Az agy ilyen matematikai modelljeit **neurális hálózatoknak**.

> A neurális hálózatokat néha *mesterséges neurális hálózatoknak*, (ANNs) is nevezik, jelezve, hogy modellekről, nem pedig valódi neuronhálózatokról beszélünk.

## Gépi tanulás

A neurális hálózatok a következő, tágabb terület részét képezik: **Gépi tanulás**, amelynek célja, hogy adatok segítségével olyan számítógépes modelleket tanítson be, amelyek képesek problémákat megoldani. A gépi tanulás a mesterséges intelligencia jelentős részét teszi ki, a klasszikus gépi tanulással azonban ebben a tananyagban nem foglalkozunk.

> Tekintse meg különálló **[Gépi tanulás kezdőknek](http://github.com/microsoft/ml-for-beginners)** tananyagunkat, ha többet szeretne megtudni a klasszikus gépi tanulásról.

A gépi tanulásban feltételezzük, hogy rendelkezésünkre áll példák valamely adathalmaza, **X**, és a hozzájuk tartozó kimeneti értékek, **Y**. A példák gyakran N dimenziós vektorok, amelyek **jellemzőkből**, állnak, a kimeneteket pedig **címkéknek**.

nevezzük. A két leggyakoribb gépi tanulási feladattal foglalkozunk:

* **Osztályozás**, amikor egy bemeneti objektumot két vagy több osztály valamelyikébe kell sorolnunk.
* **Regresszió**, amikor minden bemeneti mintához egy numerikus értéket kell előre jeleznünk.

> A bemeneteket és kimeneteket tenzorként ábrázolva, a bemeneti adathalmaz egy M méretű&times;N mátrix, ahol M a minták száma, N pedig a jellemzők száma. A kimeneti címkék, Y, egy M méretű vektort alkotnak.

Ebben a tananyagban csak a neurális hálózati modellekre összpontosítunk.

## Egy neuron modellje

A biológiából tudjuk, hogy az agyunk idegsejtekből, azaz (neuronokból)áll; mindegyiknek több „bemenete”, azaz (dendritje) és egyetlen „kimenete”, azaz (axonja)van. Mind a dendritek, mind az axonok képesek elektromos jeleket vezetni, a köztük lévő kapcsolatok – amelyeket szinapszisoknak nevezünk – pedig különböző mértékű vezetőképességet mutathatnak, amelyet neurotranszmitterek szabályoznak.

![Egy neuron modellje](../../../../translated_images/hu/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Egy neuron modellje](../../../../translated_images/hu/artneuron.1a5daa88d20ebe6f.webp)
----|----
Valódi neuron *([Kép](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) a Wikipédiáról)* | Mesterséges neuron *(A szerző képe)*

Így egy neuron legegyszerűbb matematikai modellje több bemenetet tartalmaz: X<sub>1</sub>, ..., X<sub>N</sub> és egy Y kimenetet, valamint W súlyok sorozatát<sub>1</sub>, ..., W<sub>N</sub>. A kimenet kiszámítása:

<img src="../../../../translated_images/hu/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

ahol f egy nemlineáris **aktivációs függvény**.

> A neuron korai modelljeit a klasszikus tanulmányban írták le: [Az idegi tevékenységben rejlő eszmék logikai kalkulusa](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) Warren McCullock és Walter Pitts 1943-ban megjelent munkájában. Donald Hebb „[A viselkedés szerveződése: neuropszichológiai elmélet](https://books.google.com/books?id=VNetYrB8EBoC)” című könyvében javasolta, hogyan lehet ezeket a hálózatokat betanítani.

## Ebben a fejezetben

Ebben a fejezetben a következőkről lesz szó:
* [Perceptron](03-Perceptron/README.md), az egyik legkorábbi neurális hálózati modell kétosztályos osztályozáshoz
* [Többrétegű hálózatok](04-OwnFramework/README.md) egy hozzájuk tartozó jegyzetfüzettel [hogyan készíthetjük el saját keretrendszerünket](04-OwnFramework/OwnFramework.ipynb)
* [Neurális hálózati keretrendszerek](05-Frameworks/README.md), a következő jegyzetfüzetekkel: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) és [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Túlillesztés](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->