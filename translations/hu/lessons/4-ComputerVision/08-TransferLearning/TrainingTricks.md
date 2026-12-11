# Mélytanulási trükkök a tanításhoz

Ahogy a neurális hálózatok egyre mélyebbé válnak, a tanításuk folyamata egyre nagyobb kihívást jelent. Az egyik fő probléma az úgynevezett [eltűnő gradiensek](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) vagy [felrobbanó gradiensek](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Ez a bejegyzés](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) jó bevezetést nyújt ezekbe a problémákba.

A mély hálózatok hatékonyabb tanításához néhány technika áll rendelkezésünkre.

## Az értékek ésszerű tartományban tartása

A numerikus számítások stabilabbá tételéhez biztosítanunk kell, hogy a neurális hálózatunkban szereplő összes érték ésszerű nagyságrendbe essen, jellemzően [-1..1] vagy [0..1]. Ez nem túl szigorú követelmény, de a lebegőpontos számítások természetéből adódóan a különböző nagyságrendű értékek nem kezelhetők együtt pontosan. Például ha összeadunk 10<sup>-10</sup> -et és 10<sup>10</sup>-et, valószínűleg 10<sup>10</sup>-et kapunk, mert a kisebb érték „átalakul” a nagyobbéval azonos nagyságrendűvé, így a mantissza elvész.

A legtöbb aktivációs függvény nemlinearitása a [-1..1]körül van, ezért érdemes az összes bemeneti adatot erre skálázni: [-1..1] vagy [0..1] tartományba.

## Kezdeti súlyok inicializálása

Ideális esetben azt szeretnénk, hogy az értékek a hálózat rétegein való áthaladás után is ugyanabba a tartományba essenek. Ezért fontos úgy inicializálni a súlyokat, hogy megőrizzék az értékek eloszlását.

A normális eloszlás **N(0,1)** nem jó ötlet, mert ha *n* bemenetünk van, akkor a kimenet szórása *&radic;n*, lesz, és az értékek könnyen kikerülhetnek a [0..1] tartományból.

Gyakran a következő inicializálásokat használják:

 * Egyenletes eloszlás -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garantálja, hogy nulla várható értékű és 1 szórású bemenetek esetén ugyanaz a várható érték és/szórás maradjon
 * **N(0,&radic;2/(n_in+n_out))** -- az úgynevezett **Xavier-inicializálás** (`glorot`), amely segít a jeleket tartományon belül tartani mind az előre-, mind a visszaterjesztés során

## Kötegelt normalizálás

Megfelelő súlyinicializálás mellett is előfordulhat, hogy a súlyok a tanítás során tetszőlegesen nagyra vagy kicsire változnak, és a jelek kikerülnek a megfelelő tartományból. A jeleket az alábbi **normalizálási** technikák egyikével visszahozhatjuk a megfelelő tartományba. Többféle ilyen technika létezik (például a súly-, illetve réteg-normalizálás), de leggyakrabban a kötegelt normalizálást használják.

A **kötegelt normalizálás** lényege, hogy figyelembe veszi a minibatch összes értékét, és normalizálást végez rajtuk (vagyis kivonja az átlagot, majd elosztja a szórással) ezen értékek alapján. Ezt egy olyan hálózati réteg valósítja meg, amely a súlyok alkalmazása után, de az aktivációs függvény előtt normalizál. Ennek eredményeként várhatóan nagyobb végső pontosságot érünk el, és gyorsabban tanítunk.

Itt található az [eredeti cikk](https://arxiv.org/pdf/1502.03167.pdf) a kötegelt normalizálásról, a [magyarázat a Wikipédián](https://en.wikipedia.org/wiki/Batch_normalization), valamint [egy jó bevezető blogbejegyzés](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (és annak [orosz nyelvű változata](https://habrahabr.ru/post/309302/)).

## Dropout

**A dropout** egy érdekes technika, amely a tanítás során véletlenszerűen eltávolítja a neuronok egy bizonyos százalékát. Ezt is egy réteg valósítja meg, egy paraméterrel: (az eltávolítandó neuronok százalékos aránya, jellemzően 10–50%), a tanítás során pedig nullára állítja a bemeneti vektor véletlenszerű elemeit, mielőtt továbbadná azokat a következő rétegnek.

Bár ez furcsa ötletnek tűnhet, megnézheted a dropout hatását az MNIST számjegy-osztályozó tanítására ebben a [`Dropout.ipynb`](Dropout.ipynb) jegyzetfüzetben. Felgyorsítja a tanítást, és kevesebb tanítási epoch alatt is nagyobb pontosságot tesz lehetővé.

Ennek a hatásnak többféle magyarázata van:

 * Felfogható a modellt érő véletlenszerű sokkhatásként, amely kimozdítja az optimalizálást a lokális minimumból
 * Felfogható úgy is, mint *implicit modellátlagolás*, mivel azt mondhatjuk, hogy dropout közben kissé eltérő modelleket tanítunk

> *Egyesek szerint ha egy részeg ember megpróbál megtanulni valamit, másnap reggel jobban emlékszik rá, mint egy józan ember, mert az olyan agy, amelyben néhány neuron nem működik megfelelően, jobban igyekszik alkalmazkodni a jelentés megértéséhez. Soha nem teszteltük, hogy ez igaz-e*

## A túlillesztés megelőzése

A mélytanulás egyik nagyon fontos szempontja, hogy képesek legyünk megelőzni a [túlillesztést](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Bár csábító lehet egy nagyon nagy teljesítményű neurális hálózati modellt használni, mindig egyensúlyba kell hoznunk a modellparaméterek számát a tanítóminták számával.

> Fontos, hogy értsd a [túlillesztés](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) korábban bemutatott fogalmát!

A túlillesztés megelőzésére többféle módszer létezik:

 * Korai leállítás -- folyamatosan figyeljük a validációs halmazon mért hibát, és leállítjuk a tanítást, amikor a validációs hiba növekedni kezd.
 * Explicit súlycsökkentés / Regularizáció -- további büntetőtagot adunk a veszteségfüggvényhez a súlyok nagy abszolút értékeiért, így megakadályozzuk, hogy a modell nagyon instabil eredményeket adjon
 * Modellátlagolás -- több modellt tanítunk, majd átlagoljuk az eredményeket. Ez segít a variancia minimalizálásában.
 * Dropout (Implicit modellátlagolás)

## Optimalizálók / Tanítási algoritmusok

A tanítás másik fontos szempontja a megfelelő tanítási algoritmus kiválasztása. Bár a klasszikus **gradienscsökkenés** ésszerű választás, néha túl lassú lehet, vagy más problémákhoz vezethet.

A mélytanulásban **sztochasztikus gradienscsökkenést** ((SGD))használunk: ez a gradienscsökkenés olyan változata, amelyet véletlenszerűen kiválasztott minibatch-eken alkalmazunk a tanítóhalmazból. A súlyokat a következő képlet alapján módosítjuk:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

A **momentumos SGD-ben**, megőrzünk valamennyit a korábbi lépések gradienséből. Ez ahhoz hasonlít, amikor tehetetlenséggel haladunk valamerre, majd egy másik irányból ütés ér minket: a pályánk nem változik meg azonnal, hanem megtartja az eredeti mozgás egy részét. Itt egy újabb v vektort vezetünk be a *sebesség*:

* jelölésére<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Itt a paraméter &gamma; azt mutatja, milyen mértékben vesszük figyelembe a tehetetlenséget: &gamma;=0 esetén a klasszikus SGD-t kapjuk; &gamma;=1 esetén pedig tiszta mozgásegyenletet.

### Adam, Adagrad stb.

Mivel minden rétegben megszorozzuk a jeleket egy W mátrixszal<sub>i</sub>, a ||W<sub>i</sub>||függvényében a gradiens vagy csökkenhet, és közel kerülhet a 0-hoz, vagy korlátlanul növekedhet. Ez a felrobbanó és az/eltűnő gradiensek problémájának lényege.

A probléma egyik megoldása, hogy az egyenletben csak a gradiens irányát használjuk, az abszolút értékét pedig figyelmen kívül hagyjuk, vagyis

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), ahol ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ezt az algoritmust **Adagradnak**. nevezzük. Ugyanezt az ötletet használja többek között a **RMSProp**, **és az**

> **Adam** . Az Adamet számos alkalmazásban nagyon hatékony algoritmusnak tartják, ezért ha nem vagy biztos benne, melyiket használd, válaszd az Adamet.

### Gradiensvágás

A gradiensvágás a fenti ötlet továbbfejlesztése. Ha a ||&nabla;&lagran;|| &le; &theta;, akkor az eredeti gradienst használjuk a súlyok optimalizálásakor, ha pedig ||&nabla;&lagran;|| > &theta; - akkor a gradienst elosztjuk a normájával. Itt &theta; egy paraméter; a legtöbb esetben választhatjuk a &theta;=1 értéket, vagy &theta;=10.

### A tanulási ráta csökkentése

A tanítás sikeressége gyakran a tanulási ráta paraméterétől &eta;függ. Ésszerű feltételezés, hogy a nagyobb &eta; értékek gyorsabb tanítást eredményeznek, amire általában a tanítás elején van szükségünk, míg a kisebb &eta; értékek lehetővé teszik a hálózat finomhangolását. Ezért a legtöbb esetben csökkenteni szeretnénk a &eta; értékét a tanítás során.

Ez megtehető a &eta; paraméter bizonyos számmal ((például 0,98-cal)) való megszorzásával minden tanítási epoch után, vagy összetettebb **tanulásiráta-ütemezés**.

## Különböző hálózati architektúrák

A megfelelő hálózati architektúra kiválasztása a feladatodhoz nem mindig egyszerű. Általában olyan architektúrát választunk, amelyről már bebizonyosodott, hogy beválik az adott feladathoz (vagy egy hasonlóhoz). Itt található egy [jó áttekintés](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) a számítógépes látás neurális hálózati architektúráiról.

> Fontos olyan architektúrát választani, amely kellően nagy teljesítményű az adott számú tanítómintához. A túl nagy teljesítményű modell választása [túlillesztéshez](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

vezethet. Egy másik jó megoldás olyan architektúra használata, amely automatikusan alkalmazkodik a szükséges összetettséghez. Bizonyos mértékig a **ResNet** architektúra és az **Inception** önmagukhoz igazodnak. [További információk a számítógépes látás architektúráiról](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->