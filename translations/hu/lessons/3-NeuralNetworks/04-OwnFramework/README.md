# Bevezetés a neurális hálózatokba. Többrétegű perceptron

Az előző részben megismerkedtél a legegyszerűbb neurális hálózati modellel – az egyrétegű perceptronnal, egy lineáris, kétosztályos osztályozási modellel.

Ebben a részben ezt a modellt egy rugalmasabb keretrendszerré bővítjük, amely lehetővé teszi, hogy:

* végezzünk **többosztályos osztályozást** a kétosztályos osztályozás mellett
* megoldjunk **regressziós feladatokat** az osztályozás mellett
* elkülönítsünk nem lineárisan elválasztható osztályokat

Saját moduláris keretrendszert is fejlesztünk Pythonban, amely különböző neurális hálózati architektúrák létrehozását teszi lehetővé.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## A gépi tanulás formalizálása

Kezdjük a gépi tanulási probléma formalizálásával. Tegyük fel, hogy rendelkezésünkre áll egy tanító adathalmaz **X** címkékkel **Y**, és olyan modellt kell építenünk, *f* amely a lehető legpontosabb előrejelzéseket adja. Az előrejelzések minőségét a **veszteségfüggvény** &lagran;méri. Gyakran a következő veszteségfüggvényeket használják:

* Regressziós feladat esetén, amikor egy számot kell megjósolnunk, használhatjuk az **abszolút hibát** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|vagy a **négyzetes hibát** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Osztályozás esetén a **0–1-es veszteséget** (használjuk, amely lényegében megegyezik a modell **pontosságával** a modell)vagy a **logisztikus veszteséget**.

Az egyrétegű perceptron esetében az *f* függvényt lineáris függvényként definiáltuk *f(x)=wx+b* (ahol *w* a súlymátrix, *x* a bemeneti jellemzők vektora, *b* pedig a bias vektor). Különböző neurális hálózati architektúrák esetén ez a függvény összetettebb alakú lehet.

> Osztályozás esetén gyakran kívánatos, hogy a hálózat kimeneteként a megfelelő osztályok valószínűségeit kapjuk. Tetszőleges számok valószínűségekké alakításához (például a kimenet normalizálásához)gyakran a **softmax** függvényt használjuk, &sigma;és a függvény *f* alakja *f(x)=&sigma;(wx+b)*

A *f* fentebbi *w* és *b* paramétereknek **nevezzük** &theta;=⟨*w,b*⟩. Az adathalmaz ismeretében ⟨**X**,**Y**⟩, kiszámíthatjuk a teljes adathalmazra vonatkozó összesített hibát a paraméterek függvényében &theta;.

> ✅ **A neurális hálózat tanításának célja a hiba minimalizálása a paraméterek változtatásával &theta;**

## Gradienscsökkenéses optimalizálás

Létezik egy jól ismert függvényoptimalizálási módszer, amelynek neve **gradienscsökkenés**. Az az alapötlet, hogy kiszámíthatjuk a deriváltat ((többdimenziós esetben ezt **gradiensnek**) nevezzük) a veszteségfüggvény paraméterek szerinti deriváltját, majd úgy változtathatjuk a paramétereket, hogy a hiba csökkenjen. Ez a következőképpen formalizálható:

* Inicializáljuk a paramétereket néhány véletlen értékkel: w<sup>(0)</sup>, b<sup>(0)</sup>
* Ismételjük meg sokszor a következő lépést:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

A tanítás során az optimalizálási lépéseket a teljes adathalmaz figyelembevételével kell kiszámítani (ne feledd, hogy a veszteséget az összes tanítómintára összegezve számítjuk ki). A gyakorlatban azonban az adathalmaz kisebb részeit használjuk, amelyeket **minibatch-eknek**, nevezünk, és a gradienseket az adatok egy részhalmaza alapján számítjuk ki. Mivel a részhalmazt minden alkalommal véletlenszerűen választjuk ki, ezt a módszert **sztochasztikus gradienscsökkenésnek** ((SGD)).

## Többrétegű perceptronok és visszaterjesztés

Ahogy fentebb láttuk, az egyrétegű hálózat képes lineárisan elválasztható osztályok osztályozására. Gazdagabb modell létrehozásához több hálózati réteget kapcsolhatunk össze. Matematikailag ez azt jelenti, hogy a függvény *f* összetettebb alakú lesz, és több lépésben számítjuk ki:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Itt &alpha; az **nemlineáris aktivációs függvény**, &sigma; pedig softmax függvény, a paraméterek pedig &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

A gradienscsökkenéses algoritmus változatlan marad, de a gradiensek kiszámítása bonyolultabb lesz. A láncszabály alapján a deriváltakat a következőképpen számíthatjuk ki:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ A láncszabályt a veszteségfüggvény paraméterek szerinti deriváltjainak kiszámítására használjuk.

Figyeld meg, hogy ezeknek a kifejezéseknek a bal szélső része azonos, ezért a deriváltakat hatékonyan kiszámíthatjuk a veszteségfüggvénytől kiindulva, majd „visszafelé” haladva a számítási gráfon. Ezért a többrétegű perceptron tanítási módszerét **visszaterjesztésnek**, vagy „backpropnak” nevezzük.

<img alt="compute graph" src="../../../../../translated_images/hu/ComputeGraphGrad.4626252c0de03507.webp"/>

> A kép forrása: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ A backproppal a jegyzetfüzetes példánkban sokkal részletesebben foglalkozunk.  

## Összefoglalás

Ebben a leckében létrehoztuk a saját neurálishálózat-könyvtárunkat, és egy egyszerű, kétdimenziós osztályozási feladathoz használtuk.

## 🚀 Kihívás

A mellékelt jegyzetfüzetben saját keretrendszert valósítasz meg többrétegű perceptronok létrehozására és tanítására. Részletesen megfigyelheted, hogyan működnek a modern neurális hálózatok.

Folytasd a [OwnFramework](OwnFramework.ipynb) jegyzetfüzettel, és végezd el a benne leírt feladatokat.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Áttekintés és önálló tanulás

A visszaterjesztés a MI-ben és a gépi tanulásban gyakran használt algoritmus, érdemes tanulmányozni [részletesebben](https://wikipedia.org/wiki/Backpropagation)

## [Feladat](lab/README.md)

Ebben a laborban az a feladatod, hogy az ebben a leckében elkészített keretrendszerrel megoldd a kézzel írt számjegyek MNIST-adathalmazon végzett osztályozását.

* [Útmutató](lab/README.md)
* [Jegyzetfüzet](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->