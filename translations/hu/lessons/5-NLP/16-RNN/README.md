# Rekurens neurális hálózatok

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Az előző részekben szövegek gazdag szemantikai reprezentációit és a beágyazásokra épülő egyszerű lineáris osztályozót használtunk. Ez az architektúra megragadja a mondat szavainak összesített jelentését, de nem veszi figyelembe a **szavak sorrendjét** , mivel a beágyazásokra épülő összesítő művelet eltávolította ezt az információt az eredeti szövegből. Mivel ezek a modellek nem képesek a szavak sorrendjét modellezni, nem oldanak meg olyan összetettebb vagy kétértelmű feladatokat, mint a szöveggenerálás vagy a kérdések megválaszolása.

A szövegsorozatok jelentésének megragadásához egy másik neurális hálózati architektúrát kell használnunk, amelyet **rekurens neurális hálózatnak**, vagy RNN-nek nevezünk. Az RNN-ben mondatunkat egyszerre egy szimbólummal vezetjük át a hálózaton, amely valamilyen **állapotot**, állít elő, majd ezt a következő szimbólummal együtt ismét a hálózat bemenetére adjuk.

![RNN](../../../../../translated_images/hu/rnn.27f5c29c53d727b5.webp)

> A kép a szerző alkotása

A bemeneti X tokenek<sub>0</sub>, ..., X<sub>n</sub>sorozata alapján az RNN neurális hálózati blokkok sorozatát hozza létre, és ezt a sorozatot végponttól végpontig, visszaterjesztéssel tanítja. Minden hálózati blokk egy párt kap bemenetként: (X<sub>i</sub>, S<sub>i</sub>) ; eredményként pedig S<sub>i+1</sub> állapotot állítja elő. Az utolsó, S<sub>n</sub> állapot vagy az (Y kimenet<sub>n</sub>) egy lineáris osztályozóba kerül, amely előállítja az eredményt. A hálózati blokkok ugyanazokat a súlyokat használják, és egyetlen visszaterjesztési menetben, végponttól végpontig tanulnak.

Mivel az S állapotvektorok<sub>0</sub>, ..., S<sub>n</sub> áthaladnak a hálózaton, az képes megtanulni a szavak közötti sorrendi függőségeket. Ha például a sorozat valamely pontján megjelenik a *nem* szó, a hálózat megtanulhatja, hogy az állapotvektor bizonyos elemeit negálja, így kifejezve a tagadást.

> ✅ Mivel a fenti ábrán az összes RNN-blokk ugyanazokat a súlyokat használja, ugyanez a hálózat egyetlen blokkal is ábrázolható (a jobb oldalon) egy visszacsatolási hurokkal, amely a hálózat kimeneti állapotát visszavezeti a bemenetére.

## Egy RNN-sejt felépítése

Nézzük meg, hogyan épül fel egy egyszerű RNN-sejt. Bemenetként megkapja az előző S állapotot<sub>i-1</sub> és az aktuális X szimbólumot<sub>i</sub> ; ezekből előállítja a kimeneti S állapotot<sub>i</sub> (és esetenként egy másik Y kimenetre is szükségünk lehet<sub>i</sub>– például generatív hálózatok esetén.).

Egy egyszerű RNN-sejt belsejében két súlymátrix található: az egyik a bemeneti szimbólumot alakítja át (nevezzük W-nek), a másik pedig a bemeneti állapotot alakítja át (H). Ebben az esetben a hálózat kimenetét a következőképpen számítjuk ki: &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), ahol &sigma; az aktivációs függvény, b pedig egy további eltolás.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/hu/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> A kép a szerző alkotása

Sok esetben a bemeneti tokeneket az RNN-be lépés előtt beágyazási rétegen vezetjük át a dimenziószám csökkentése érdekében. Ebben az esetben, ha a bemeneti vektorok dimenziója *emb_size*, és az állapotvektoré *hid_size* – a W mérete *emb_size*&times;*hid_size*, és a H mérete. *hid_size*&times;*hid_size*.

## Hosszú rövid távú memória (LSTM)

A klasszikus RNN-ek egyik fő problémája az úgynevezett **eltűnő gradiensek** problémája. Mivel az RNN-eket egyetlen visszaterjesztési menetben, végponttól végpontig tanítjuk, nehézséget okoz a hiba visszajuttatása a hálózat első rétegeihez, ezért a hálózat nem képes megtanulni a távoli tokenek közötti kapcsolatokat. A probléma elkerülésének egyik módja a **kifejezett állapotkezelés** bevezetése az úgynevezett **kapuk**. használatával. Két jól ismert ilyen architektúra létezik: **Hosszú rövid távú memória** (LSTM) és **Kapuzott reléegység** (GRU).

![Példa egy hosszú rövid távú memória-sejtre](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> A kép forrása még meghatározandó

Az LSTM-hálózat az RNN-hez hasonló felépítésű, de két állapot halad rétegről rétegre: a tényleges C állapot és a H rejtett vektor. Minden egységnél a H rejtett vektor<sub>i</sub> összefűződik a bemeneti X<sub>i</sub>vektorral, és ezek szabályozzák, mi történik a C állapottal az úgynevezett **kapukon**. keresztül. Minden kapu egy szigmoid aktivációjú neurális hálózat (kimenete, amelynek értéktartománya [0,1]); az állapotvektorral összeszorozva bitenkénti maszkként fogható fel. A következő kapuk találhatók (a fenti képen balról jobbra haladva:):

* A **felejtőkapu** egy rejtett vektort kap, és meghatározza, hogy a C vektor mely összetevőit kell elfelejtenünk, illetve melyeket kell továbbvinnünk.
* A **bemeneti kapu** információt vesz át a bemeneti és a rejtett vektorból, majd beilleszti azt az állapotba.
* A **kimeneti kapu** lineáris rétegen keresztül alakítja át az állapotot, amelynek aktivációja a *tanh* aktiváció, majd a H rejtett vektor segítségével kiválasztja annak egyes összetevőit<sub>i</sub> egy új C állapot létrehozásához<sub>i+1</sub>.

A C állapot összetevőire úgy gondolhatunk, mint be- és kikapcsolható jelzőkre. Ha például egy sorozatban találkozunk az *Alice* névvel, feltételezhetjük, hogy női szereplőre utal, és bekapcsolhatjuk az állapotban azt a jelzőt, hogy a mondatban nőnemű főnév szerepel. Ha később olyan kifejezésekkel találkozunk, mint *és Tom*, , bekapcsoljuk azt a jelzőt, hogy többes számú főnév szerepel. Így az állapot módosításával elvileg nyomon követhetjük a mondatrészek nyelvtani tulajdonságait.

> ✅ Az LSTM belső működésének megértéséhez kiváló forrás ez a nagyszerű cikk: [Az LSTM-hálózatok működésének megértése](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) Christopher Olahtól.

## Kétirányú és többrétegű RNN-ek

Az eddigiekben olyan rekurens hálózatokról beszéltünk, amelyek egy irányban, a sorozat elejétől a végéig működnek. Ez természetesnek tűnik, mivel hasonlít arra, ahogyan olvasunk és beszédet hallgatunk. Sok gyakorlati esetben azonban a bemeneti sorozat tetszőleges elemeihez hozzáférhetünk, ezért érdemes lehet mindkét irányban elvégezni a rekurzív számítást. Az ilyen hálózatokat **kétirányú** RNN-eknek nevezzük. Kétirányú hálózat esetén két rejtett állapotvektorra van szükségünk, mindkét irányhoz egyre.

A rekurens hálózatok – akár egyirányúak, akár kétirányúak – bizonyos mintázatokat ragadnak meg egy sorozaton belül, és eltárolhatják azokat egy állapotvektorban vagy továbbíthatják a kimenetbe. A konvolúciós hálózatokhoz hasonlóan az első fölé újabb rekurens réteget építhetünk, hogy magasabb szintű mintázatokat ragadjunk meg, az első réteg által kinyert alacsony szintű mintázatokra építve. Ez vezet el minket a következő fogalomhoz: **többrétegű RNN** , amely két vagy több rekurens hálózatból áll; az előző réteg kimenete bemenetként kerül a következő réteghez.

![Többrétegű, hosszú rövid távú memóriát használó RNN ábrája](../../../../../translated_images/hu/multi-layer-lstm.dd975e29bb2a59fe.webp)

*A kép forrása: [ez a nagyszerű bejegyzés](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) Fernando Lópeztől*

## ✍️ Gyakorlatok: beágyazások

Folytasd a tanulást az alábbi jegyzetfüzetekben:

* [RNN-ek PyTorch használatával](RNNPyTorch.ipynb)
* [RNN-ek TensorFlow használatával](RNNTF.ipynb)

## Összegzés

Ebben a leckében láttuk, hogy az RNN-ek sorozatok osztályozására használhatók, de valójában számos más feladatra is alkalmasak, például szöveggenerálásra, gépi fordításra és még sok másra. Ezeket a feladatokat a következő leckében vesszük sorra.

## 🚀 Kihívás

Olvass utána az LSTM-eknek, és gondold át, milyen alkalmazási lehetőségeik vannak:

- [Rácsos hosszú rövid távú memória](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Mutasd, figyelj és mesélj: neurális képfeliratozás
generálása vizuális figyelemmel](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Áttekintés és önálló tanulás

- [Az LSTM-hálózatok működésének megértése](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) Christopher Olahtól.

## [Feladat: jegyzetfüzetek](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->