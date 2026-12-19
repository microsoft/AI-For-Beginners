# Mélytanulási trükkök a tanításhoz

Ahogy a neurális hálózatok egyre mélyebbé válnak, a tanításuk egyre nagyobb kihívást jelent. Az egyik fő probléma az úgynevezett [eltűnő gradiensek](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) vagy [robbanó gradiensek](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Ez a bejegyzés](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) jó bevezetést nyújt ezekbe a problémákba.

A mély hálózatok hatékonyabb tanításához számos technika áll rendelkezésünkre.

## Az értékek ésszerű tartományban tartása

A numerikus számítások stabilabbá tétele érdekében biztosítanunk kell, hogy a neurális hálózatunkon belüli összes érték ésszerű nagyságrendű legyen, jellemzően [-1..1] vagy [0..1]. Ez nem túl szigorú követelmény, de a lebegőpontos számítások sajátossága, hogy a különböző nagyságrendű értékekkel nem lehet pontos műveleteket végezni. Ha például összeadjuk a 10<sup>-10</sup> és a 10<sup>10</sup>értéket, valószínűleg 10<sup>10</sup>-et kapunk, mivel a kisebb érték „átváltódik” a nagyobbéval azonos nagyságrendre, így a mantissza elveszik.

A legtöbb aktivációs függvény nemlinearitásai [-1..1]körül vannak, ezért érdemes minden bemeneti adatot [-1..1] vagy [0..1] tartományba skálázni.

## Kezdeti súlyinicializálás

Ideális esetben azt szeretnénk, hogy a hálózati rétegeken áthaladva az értékek ugyanabban a tartományban maradjanak. Ezért fontos úgy inicializálni a súlyokat, hogy az értékek eloszlása megőrződjön.

Normális eloszlás **N(0,1)** nem jó ötlet, mert ha *n* bemenetünk van, a kimenet szórása *&radic;n*, lesz, és az értékek várhatóan kikerülnek a [0..1] tartományból.

Gyakran a következő inicializálási módszereket használják:

 * Egyenletes eloszlás -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** biztosítja, hogy nulla átlagú és 1 szórású bemenetek esetén ugyanaz az átlag/és szórás maradjon
 * **N(0,&radic;2/(n_in+n_out))** -- az úgynevezett **Xavier-inicializálás** (`glorot`), amely segít a jeleket a tartományon belül tartani mind az előre-, mind a visszaterjesztés során

## Batch Normalization

Megfelelő súlyinicializálás mellett is előfordulhat, hogy a súlyok a tanítás során tetszőlegesen nagyra vagy kicsire nőnek, és a jeleket kimozdítják a megfelelő tartományból. A jeleket az alábbiak egyikével hozhatjuk vissza a megfelelő tartományba: **normalizálási** technikák. Többféle is létezik (súlynormalizálás, rétegnormalizálás), de a leggyakrabban használt a Batch Normalization.

Az **batch normalization** lényege, hogy figyelembe veszi a minibatch összes értékét, és normalizálja őket (azaz kivonja az átlagot, és elosztja a szórással) ezek alapján. Olyan hálózati rétegként valósítják meg, amely a súlyok alkalmazása után, de az aktivációs függvény előtt végzi ezt a normalizálást. Ennek eredményeként várhatóan nagyobb végső pontosságot érünk el, és gyorsabban tanítunk.

Itt található a [eredeti tanulmány](https://arxiv.org/pdf/1502.03167.pdf) a batch normalizationről, a [magyarázat a Wikipédián](https://en.wikipedia.org/wiki/Batch_normalization), valamint [egy jó bevezető blogbejegyzés](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (és annak [orosz nyelvű változata](https://habrahabr.ru/post/309302/)).

## Dropout

**A dropout** érdekes technika, amely a tanítás során véletlenszerűen eltávolítja a neuronok egy bizonyos százalékát. Ezt is rétegként valósítják meg, egy paraméterrel: (az eltávolítandó neuronok aránya, jellemzően 10–50%), a tanítás során pedig nullázza a bemeneti vektor véletlenszerű elemeit, mielőtt továbbadná a következő rétegnek.

Bár ez furcsa ötletnek tűnhet, a dropout hatását az MNIST számjegy-osztályozó tanításán [`Dropout.ipynb`](Dropout.ipynb) bemutató notebookban láthatjuk. Felgyorsítja a tanítást, és kevesebb tanítási epoch alatt teszi lehetővé nagyobb pontosság elérését.

Ennek a hatásnak többféle magyarázata lehet:

 * Felfogható a modellre gyakorolt véletlenszerű sokkhatásként, amely kimozdítja az optimalizálást a lokális minimumból
 * Felfogható úgy is, mint *implicit modellátlagolás*, mivel azt mondhatjuk, hogy dropout használatakor egy kissé eltérő modellt tanítunk

> *Egyesek szerint ha egy részeg ember megpróbál megtanulni valamit, másnap reggel jobban emlékszik rá, mint egy józan ember, mert a részben működésképtelen neuronokkal rendelkező agy jobban alkalmazkodik a jelentés megragadásához. Magunk még nem teszteltük, hogy ez igaz-e.*

## A túlillesztés megelőzése

A mélytanulás egyik nagyon fontos szempontja a [túlillesztés](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)megelőzése. Bár csábító lehet egy nagyon nagy teljesítményű neurálishálózat-modell használata, mindig egyensúlyban kell tartanunk a modellparaméterek számát és a tanítóminták számát.

> Győződj meg róla, hogy érted a korábban bemutatott [túlillesztés](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) fogalmát!

A túlillesztés megelőzésére többféle módszer létezik:

 * Korai leállítás -- folyamatosan figyeljük a validációs halmazon mért hibát, és leállítjuk a tanítást, amikor a validációs hiba növekedni kezd.
 * Explicit súlycsökkentés / Regularizáció -- további büntetőtagot adunk a veszteségfüggvényhez a súlyok nagy abszolút értékeiért, ami megakadályozza, hogy a modell nagyon instabil eredményeket adjon
 * Modellátlagolás -- több modellt tanítunk, majd átlagoljuk az eredményeket. Ez segít a variancia csökkentésében.
 * Dropout (Implicit modellátlagolás)

## Optimalizálók / Tanítási algoritmusok

A tanítás másik fontos szempontja a megfelelő tanítási algoritmus kiválasztása. Bár a klasszikus **gradienscsökkenés** ésszerű választás, néha túl lassú lehet, vagy más problémákat okozhat.

A mélytanulásban **sztochasztikus gradienscsökkenést** ((SGD))használunk, amely a tanítóhalmazból véletlenszerűen kiválasztott minibatch-ekre alkalmazott gradienscsökkenés. A súlyokat a következő képlettel módosítjuk:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

A **momentum SGD-ben**, az előző lépések gradiensének egy részét megtartjuk. Ez hasonlít ahhoz, mintha tehetetlenséggel mozognánk valamerre, majd egy másik irányból ütés érne minket: a pályánk nem változik meg azonnal, hanem megmarad az eredeti mozgás egy része. Itt bevezetünk egy újabb v vektort, amely a *sebességet*:

* jelöli<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Itt a paraméter &gamma; azt jelzi, milyen mértékben vesszük figyelembe a tehetetlenséget: &gamma;=0 a klasszikus SGD-nek felel meg; &gamma;=1 tiszta mozgásegyenletet jelent.

### Adam, Adagrad stb.

Mivel minden rétegben egy W mátrixszal szorozzuk meg a jeleket<sub>i</sub>, a ||W<sub>i</sub>||értékétől függően a gradiens vagy csökken, és közel kerül a 0-hoz, vagy korlátlanul növekszik. Ez a robbanó/és eltűnő gradiensek problémájának lényege.

A probléma egyik megoldása, hogy az egyenletben csak a gradiens irányát használjuk, és figyelmen kívül hagyjuk az abszolút értékét, vagyis

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), ahol ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ezt az algoritmust úgy hívják, hogy **Adagrad**. Ugyanezt az ötletet használó további algoritmusok: **RMSProp**, **Adam**

> **Az Adam** számos alkalmazás esetén nagyon hatékony algoritmusnak számít, ezért ha nem tudod, melyiket használd, válaszd az Adamet.

### Gradiensklippelés

A gradiensklippelés a fenti ötlet kiterjesztése. Ha a ||&nabla;&lagran;|| &le; &theta;, a súlyoptimalizálás során az eredeti gradienst vesszük figyelembe, ha pedig ||&nabla;&lagran;|| > &theta; akkor elosztjuk a gradienst a normájával. Itt a &theta; egy paraméter; a legtöbb esetben választhatjuk a &theta;=1 értéket vagy &theta;=10.

### A tanulási ráta csökkentése

A tanítás sikere gyakran a tanulási ráta paraméterétől, &eta;függ. Ésszerű feltételezés, hogy a &eta; nagyobb értékei gyorsabb tanítást eredményeznek, amire általában a tanítás elején van szükségünk, míg a &eta; kisebb értékei lehetővé teszik a hálózat finomhangolását. Ezért a legtöbb esetben csökkenteni szeretnénk a &eta; értékét a tanítás során.

Ez úgy érhető el, hogy a &eta; értékét megszorozzuk egy számmal (például 0,98-cal) minden tanítási epoch után, vagy bonyolultabb **tanulásiráta-ütemezést**.

## Különböző hálózati architektúrák

A feladathoz megfelelő hálózati architektúra kiválasztása nehéz lehet. Általában olyan architektúrát választunk, amelyről már bebizonyosodott, hogy jól működik az adott feladatunkhoz (vagy egy hasonlóhoz). Itt található egy [jó áttekintés](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) a számítógépes látás neurális hálózati architektúráiról.

> Fontos olyan architektúrát választani, amely kellően nagy teljesítményű a rendelkezésre álló tanítóminták számához. Egy túl nagy teljesítményű modell kiválasztása [túlillesztéshez](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

vezethet. Egy másik jó megoldás olyan architektúra használata, amely automatikusan alkalmazkodik a szükséges komplexitáshoz. Bizonyos mértékig a **ResNet** architektúra és az **Inception** önmagukat igazítják. [További információk a számítógépes látás architektúráiról](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->