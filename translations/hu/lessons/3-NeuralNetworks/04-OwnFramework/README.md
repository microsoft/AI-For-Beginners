# Bevezetés a neurális hálózatokba: többrétegű perceptron

Az előző részben megismerted a legegyszerűbb neurális hálózati modellt: az egyrétegű perceptront, egy lineáris, kétosztályos osztályozási modellt.

Ebben a részben rugalmasabb keretrendszerré bővítjük ezt a modellt, hogy lehetővé tegyük a következőket:

* végrehajtsunk **többosztályos osztályozást** a kétosztályos osztályozás mellett
* megoldjunk **regressziós feladatokat** az osztályozás mellett
* szétválasszuk a lineárisan nem szétválasztható osztályokat

Saját moduláris keretrendszert is fejlesztünk Pythonban, amely lehetővé teszi különböző neurális hálózati architektúrák létrehozását.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## A gépi tanulás formalizálása

Kezdjük a gépi tanulási probléma formalizálásával. Tegyük fel, hogy rendelkezésünkre áll egy tanító adathalmaz, **X** címkékkel **Y**, és létre kell hoznunk egy modellt, *f* amely a lehető legpontosabb előrejelzéseket adja. Az előrejelzések minőségét a **veszteségfüggvény** &lagran;méri. Gyakran a következő veszteségfüggvényeket használjuk:

* Regressziós feladat esetén, amikor egy számot kell megjósolnunk, használhatjuk az **abszolút hibát** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|vagy a **négyzetes hibát** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Osztályozás esetén mérhetjük a **0–1-es veszteséget**, a hibás előrejelzések arányaként. Egyszerű, egycímkés osztályozás esetén ez 1 mínusz a pontosság. Gradienscsökkenéssel történő tanításhoz általában egy differenciálható veszteséget, például a **logisztikus veszteséget** használják helyette.

Az egyrétegű perceptron esetében az *f* lineáris függvényként volt definiálva *f(x)=wx+b* (ahol *w* a súlymátrix, *x* a bemeneti jellemzők vektora, *b* pedig az eltolásvektor). Különböző neurális hálózati architektúrák esetén ez a függvény összetettebb alakú lehet.

> Osztályozás esetén gyakran kívánatos, hogy a hálózat kimenete az egyes osztályokhoz tartozó valószínűségeket adja meg. Ahhoz, hogy tetszőleges számokat valószínűségekké alakítsunk (például a kimenet normalizálásához), gyakran a **softmax** függvényt használjuk &sigma;, és az *f* függvény így alakul: *f(x)=&sigma;(wx+b)*

A fent megadott *f* függvényben a *w* és a *b* paramétereknek **nevezzük** &theta;=⟨*w,b*⟩. Az adathalmaz ⟨**X**,**Y**⟩, ismeretében a teljes adathalmazra vonatkozó összesített hibát a paraméterek függvényében számíthatjuk ki &theta;.

> ✅ **A neurális hálózat tanításának célja a hiba minimalizálása a paraméterek változtatásával &theta;**

## Gradienscsökkenéses optimalizálás

A függvényoptimalizálás egyik jól ismert módszere az úgynevezett **gradienscsökkenés**. Az az alapötlet, hogy kiszámíthatunk egy deriváltat (amelyet többdimenziós esetben **gradiensnek**) nevezünk, a veszteségfüggvény paraméterek szerinti deriváltját, majd úgy módosíthatjuk a paramétereket, hogy a hiba csökkenjen. Ez a következőképpen formalizálható:

* Inicializáljuk a paramétereket néhány véletlenszerű értékkel: w<sup>(0)</sup>, b<sup>(0)</sup>
* Sokszor ismételjük meg a következő lépést:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

A tanítás során az optimalizálási lépéseket a teljes adathalmaz figyelembevételével kell kiszámítani ((ne feledd, hogy a veszteséget az összes tanítómintára összegezve számítjuk)). A gyakorlatban azonban az adathalmaz kis részeit használjuk, amelyeket **minibatch-eknek**, nevezünk, és ezek egy részhalmazán alapuló gradienseket számítunk. Mivel a részhalmazt minden alkalommal véletlenszerűen választjuk ki, ezt a módszert **sztochasztikus gradienscsökkenésnek** ((SGD)).

## Többrétegű perceptronok és visszaterjesztés

Az egyrétegű hálózat, amint fentebb láttuk, képes lineárisan szétválasztható osztályok osztályozására. Gazdagabb modell létrehozásához a hálózat több rétegét kombinálhatjuk. Matematikailag ez azt jelenti, hogy a függvény *f* összetettebb alakú lesz, és több lépésben számítjuk ki:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Itt az &alpha; egy **nemlineáris aktivációs függvény**, &sigma; egy softmax függvény, a paraméterek pedig &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

A gradienscsökkenéses algoritmus változatlan marad, de a gradiensek kiszámítása nehezebb lesz. A láncszabály segítségével a deriváltak a következőképpen számíthatók ki:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ A láncszabályt a veszteségfüggvény paraméterek szerinti deriváltjainak kiszámítására használjuk.

Figyeld meg, hogy ezeknek a kifejezéseknek a legbaloldalibb része azonos, ezért hatékonyan kiszámíthatjuk a deriváltakat a veszteségfüggvénytől indulva, a számítási gráfon „visszafelé” haladva. Ezt a gradiensszámítást **visszaterjesztésnek**, vagy „backprop”-nak nevezzük; ezután egy optimalizáló, például a gradienscsökkenés, a gradiensek segítségével frissíti a paramétereket.

<img alt="compute graph" src="../../../../../translated_images/hu/ComputeGraphGrad.4626252c0de03507.webp"/>

> A kép forrása: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ A backpropot sokkal részletesebben tárgyaljuk a jegyzetfüzetes példánkban.  

## Összefoglalás

Ebben a leckében létrehoztuk saját neurális hálózati könyvtárunkat, és egy egyszerű, kétdimenziós osztályozási feladatra használtuk.

## 🚀 Kihívás

A mellékelt jegyzetfüzetben saját keretrendszert készítesz többrétegű perceptronok létrehozásához és tanításához. Részletesen megfigyelheted, hogyan működnek a modern neurális hálózatok.

Lépj tovább a [OwnFramework](OwnFramework.ipynb) jegyzetfüzethez, és dolgozd végig.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Ismétlés és önálló tanulás

A visszaterjesztés a mesterséges intelligenciában és a gépi tanulásban gyakran használt algoritmus, amelyet érdemes tanulmányozni [részletesebben](https://wikipedia.org/wiki/Backpropagation)

## [Feladat](lab/README.md)

Ebben a laborfeladatban az ebben a leckében felépített keretrendszert kell használnod a kézzel írott MNIST-számjegyek osztályozására.

* [Útmutató](lab/README.md)
* [Jegyzetfüzet](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->