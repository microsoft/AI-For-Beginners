# Jól ismert CNN-architektúrák

### VGG-16

A VGG-16 egy olyan hálózat, amely 2014-ben 92,7%-os pontosságot ért el az ImageNet top-5 osztályozásában. Rétegei a következőképpen épülnek fel:

![ImageNet-rétegek](../../../../../translated_images/hu/vgg-16-arch1.d901a5583b3a51ba.webp)

Amint látható, a VGG hagyományos piramisarchitektúrát követ, amely konvolúciós és poolingrétegek sorozatából áll.

![ImageNet-piramis](../../../../../translated_images/hu/vgg-16-arch.64ff2137f50dd49f.webp)

> A kép forrása: [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

A ResNet a Microsoft Research által 2015-ben javasolt modellek családja. A ResNet alapötlete az, hogy **reziduális blokkokat**:

<img src="../../../../../translated_images/hu/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> A kép forrása: [ez a tanulmány](https://arxiv.org/pdf/1512.03385.pdf)

Az identitás-átvezetés használatának az az oka, hogy a réteg megbecsülje **a különbséget** egy korábbi réteg eredménye és a reziduális blokk kimenete között – innen ered a *reziduális*. Ezeket a blokkokat sokkal könnyebb tanítani, és számos ilyen blokk egymásra építésével nagyon mély hálózatok hozhatók létre (a leggyakoribb változatok a ResNet-50, a ResNet-101 és a ResNet-152; a szám a rétegek számát jelöli).

Úgy is tekinthetsz erre a hálózatra, mintha képes lenne a komplexitását az adatkészlethez igazítani. A hálózat tanításának kezdetén a súlyok értékei kicsik, és a jel nagy része az identitás-átvezető rétegeken halad keresztül. A tanítás előrehaladtával és a súlyok növekedésével a hálózati paraméterek jelentősége is nő, a hálózat pedig alkalmazkodik ahhoz, hogy elegendő kifejezőerővel rendelkezzen a tanítóképek helyes osztályozásához.

### Google Inception

A Google Inception architektúra egy lépéssel továbbviszi ezt az elképzelést: minden hálózati réteget több különböző útvonal kombinációjaként épít fel:

<img src="../../../../../translated_images/hu/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> A kép forrása: [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Itt érdemes kiemelni az 1x1-es konvolúciók szerepét, mert elsőre nem tűnik értelmesnek a használatuk. Miért futtatnánk végig a képen egy 1x1-es szűrőt? Ne feledd azonban, hogy a konvolúciós szűrők több mélységi csatornával is dolgoznak (kezdetben az RGB-színekkel, a későbbi rétegekben pedig a különböző szűrőkhöz tartozó csatornákkal), az 1x1-es konvolúció pedig különböző tanulható súlyokkal keveri össze ezeket a bemeneti csatornákat. Alulmintavételezésnek is tekinthető (poolingnak) a csatornadimenzió mentén.

Íme [egy remek blogbejegyzés](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) a témáról, valamint [az eredeti tanulmány](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

A MobileNet csökkentett méretű modellek családja, amely mobil eszközökön való használatra alkalmas. Akkor használd őket, ha kevés erőforrás áll rendelkezésedre, és hajlandó vagy egy kis pontosságvesztésre. Az alapjuk az úgynevezett **mélységi szeparálható konvolúció**, amely lehetővé teszi, hogy a konvolúciós szűrőket térbeli konvolúciók és a mélységi csatornákon végzett 1x1-es konvolúciók kombinációjaként írjuk le. Ez jelentősen csökkenti a paraméterek számát, így a hálózat kisebb lesz, és kevesebb adattal is könnyebben tanítható.

Íme [egy remek blogbejegyzés a MobileNet-ről](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Összefoglalás

Ebben a leckében megismerted a számítógépes látás neurális hálózatainak alapötletét: a konvolúciós hálózatokat. A képosztályozást, objektumfelismerést, sőt képgenerálást végző valós architektúrák mind CNN-eken alapulnak, csupán több réteggel és néhány további tanítási trükkel.

## 🚀 Kihívás

A kapcsolódó jegyzetfüzetek alján tippeket találsz a pontosság növeléséhez. Kísérletezz, és nézd meg, sikerül-e nagyobb pontosságot elérned.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Ismétlés és önálló tanulás

Bár a CNN-eket leggyakrabban számítógépes látási feladatokra használják, általában jól alkalmazhatók rögzített méretű mintázatok kinyerésére. Ha például hangokkal dolgozunk, a CNN-ekkel az audiojel bizonyos mintázatait is kereshetjük – ilyenkor a szűrők egydimenziósak (és ezt a CNN-t 1D-CNN-nek nevezik). Előfordul az is, hogy 3D-CNN-t használnak többdimenziós tér jellemzőinek kinyerésére, például videóban előforduló események felismerésére – a CNN képes megragadni a jellemzők időbeli változásának bizonyos mintázatait. Ismételj, és tanulj önállóan a CNN-ekkel megoldható egyéb feladatokról.

## [Feladat](lab/README.md)

Ebben a laborfeladatban különböző macska- és kutyafajtákat kell osztályoznod. Ezek a képek összetettebbek és nagyobb méretűek, mint az MNIST adatkészlet képei, és több mint 10 osztályba tartoznak.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->