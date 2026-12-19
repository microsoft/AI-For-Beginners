# Konvolúciós neurális hálózatok

Korábban már láttuk, hogy a neurális hálózatok jól boldogulnak a képekkel, és még az egyrétegű perceptron is képes elfogadható pontossággal felismerni az MNIST-adatkészlet kézzel írt számjegyeit. Az MNIST-adatkészlet azonban nagyon speciális: minden számjegy a kép közepén helyezkedik el, ami egyszerűbbé teszi a feladatot.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/13)

A való életben azt szeretnénk, hogy a képen látható objektumokat a pontos helyüktől függetlenül is felismerhessük. A számítógépes látás különbözik az általános osztályozástól, mert amikor egy bizonyos objektumot próbálunk megtalálni a képen, végigpásztázzuk a képet, és valamilyen konkrét **mintázatokat** és azok kombinációit keressük. Például egy macska keresésekor először vízszintes vonalakat kereshetünk, amelyek bajuszt alkothatnak, majd a bajuszszálak bizonyos kombinációjából kiderülhet, hogy valóban egy macska látható a képen. A mintázatok egymáshoz viszonyított helyzete és jelenléte fontos, nem pedig a kép pontos pozíciója.

A mintázatok kinyeréséhez a **konvolúciós szűrők**. fogalmát használjuk. Mint tudod, egy kép egy 2D-s mátrixként vagy színmélységgel rendelkező 3D-s tenzorként van ábrázolva. Egy szűrő alkalmazásakor egy viszonylag kis **szűrőkernel-** mátrixot veszünk, majd az eredeti kép minden egyes pixelénél kiszámítjuk a szomszédos pontok súlyozott átlagát. Ezt úgy képzelhetjük el, mint egy kis ablakot, amely végighalad a teljes képen, és a szűrőkernel-mátrixban megadott súlyok szerint átlagolja az összes pixelt.

![Függőleges élek szűrője](../../../../../translated_images/hu/filter-vert.b7148390ca0bc356.webp) | ![Vízszintes élek szűrője](../../../../../translated_images/hu/filter-horiz.59b80ed4feb946ef.webp)
----|----

> A kép Dmitry Soshnikov alkotása

Például, ha 3x3-as függőleges és vízszintes élszűrőket alkalmazunk az MNIST számjegyeire, kiemeléseket kaphatunk (pl. nagy értékeket) ott, ahol az eredeti képünkön függőleges és vízszintes élek találhatók. Így ez a két szűrő az élek „keresésére” használható. Hasonlóképpen más, alacsony szintű mintázatok keresésére is tervezhetünk különböző szűrőket:

<img src="../../../../../translated_images/hu/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Kép a következő műből: [Leung–Malik szűrőbank](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Ahelyett azonban, hogy kézzel terveznénk meg a mintázatok kinyerésére szolgáló szűrőket, úgy is kialakíthatjuk a hálózatot, hogy automatikusan tanulja meg a mintázatokat. Ez a CNN egyik fő alapgondolata.

## A CNN-ek alapgondolatai

A CNN-ek működése a következő fontos alapgondolatokon alapul:

* A konvolúciós szűrők képesek mintázatokat kinyerni
* Úgy alakíthatjuk ki a hálózatot, hogy a szűrők automatikusan betanuljanak
* Ugyanezt a megközelítést a magas szintű jellemzők mintázatainak keresésére is alkalmazhatjuk, nem csupán az eredeti képen. Így a CNN-ek jellemzőkinyerése a jellemzők hierarchiáján alapul: az alacsony szintű pixelkombinációktól a képrészletek magasabb szintű kombinációiig jut el.

![Hierarchikus jellemzőkinyerés](../../../../../translated_images/hu/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> A kép forrása: [Hislop-Lynch egyik tanulmánya](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), amely a [kutatásukon alapul](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Gyakorlatok: Konvolúciós neurális hálózatok

Folytassuk annak vizsgálatát, hogyan működnek a konvolúciós neurális hálózatok, és hogyan valósíthatunk meg tanítható szűrőket a kapcsolódó jegyzetfüzetek feldolgozásával:

* [Konvolúciós neurális hálózatok – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvolúciós neurális hálózatok – TensorFlow](ConvNetsTF.ipynb)

## Piramisarchitektúra

A képfeldolgozásban használt CNN-ek többsége az úgynevezett piramisarchitektúrát követi. Az eredeti képekre alkalmazott első konvolúciós rétegben jellemzően viszonylag kevés szűrő található (8-16), amelyek különböző pixelkombinációknak felelnek meg, például vízszintes/és függőleges vonalaknak. A következő szinten csökkentjük a hálózat térbeli dimenzióját, és növeljük a szűrők számát, ami az egyszerű jellemzők több lehetséges kombinációjának felel meg. Minden egyes réteggel, ahogy a végső osztályozó felé haladunk, csökken a kép térbeli mérete, a szűrők száma pedig növekszik.

Példaként nézzük meg a VGG-16 architektúráját. Ez a hálózat 2014-ben 92,7%-os pontosságot ért el az ImageNet top-5 osztályozási feladatában:

![ImageNet-rétegek](../../../../../translated_images/hu/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet-piramis](../../../../../translated_images/hu/vgg-16-arch.64ff2137f50dd49f.webp)

> A kép forrása: [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## A legismertebb CNN-architektúrák

[Folytasd a legismertebb CNN-architektúrák tanulmányozását](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->