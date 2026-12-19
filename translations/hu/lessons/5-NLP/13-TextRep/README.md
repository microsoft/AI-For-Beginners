# Szöveg tenzorokként való reprezentálása

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Szövegosztályozás

A fejezet első részében végig a következőre összpontosítunk: **szövegosztályozási** feladat. Az [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) adathalmazt használjuk, amely olyan hírcikkeket tartalmaz, mint az alábbi:

* Kategória: Tudomány/Technológia
* Cím: Kentucky-i vállalat támogatást nyer peptidek kutatására (AP)
* Törzs: AP – A Louisville-i Egyetem egyik kémikusa által alapított vállalat támogatást nyert egy fejlesztéshez...

Célunk, hogy a szöveg alapján a hírt a kategóriák egyikébe soroljuk.

## A szöveg reprezentálása

Ha neurális hálózatokkal természetesnyelv-feldolgozási (NLP) feladatokat szeretnénk megoldani, szükségünk van valamilyen módszerre, amellyel a szöveget tenzorokként reprezentálhatjuk. A számítógépek már eleve számokként reprezentálják a szöveges karaktereket, amelyek kódolások — például az ASCII vagy az UTF-8 — segítségével a képernyőn megjelenő betűtípusokhoz rendelhetők.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/hu/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [A kép forrása](https://www.seobility.net/en/wiki/ASCII)

Mi, emberek, értjük, hogy az egyes betűk mit **jelentenek**, és hogyan állnak össze a karakterek egy mondat szavaivá. A számítógépek azonban önmagukban nem rendelkeznek ilyen tudással, ezért a neurális hálózatnak a tanítás során kell megtanulnia a jelentést.

A szöveg reprezentálására ezért különböző módszereket használhatunk:

* **Karakteralapú reprezentáció**, amelyben a szöveget úgy reprezentáljuk, hogy minden karaktert egy számként kezelünk. Ha a szövegkorpuszunkban *C* különböző karakter van, akkor a *Hello* szó egy 5×*C* dimenziós tenzorként lenne reprezentálva. Minden betű egy tenzoroszlopnak felelne meg, one-hot kódolással.
* **Szóalapú reprezentáció**, amelyben létrehozunk egy **szókincset** a szövegünkben előforduló összes szóból, majd a szavakat one-hot kódolással reprezentáljuk. Ez a módszer valamivel jobb, mivel az egyes betűk önmagukban nem sokat jelentenek, így magasabb szintű szemantikai fogalmak — a szavak — használatával leegyszerűsítjük a neurális hálózat feladatát. A szótár nagy mérete miatt azonban nagy dimenziójú, ritka tenzorokkal kell dolgoznunk.

A reprezentációtól függetlenül először a szöveget **tokenek**, sorozatává kell alakítanunk; egy token lehet karakter, szó, sőt néha akár egy szó része is. Ezután a tokent számmá alakítjuk, jellemzően egy **szókincs**, segítségével, és ezt a számot one-hot kódolással adhatjuk a neurális hálózat bemenetére.

## N-gramok

A természetes nyelvben a szavak pontos jelentése csak a szövegkörnyezetben határozható meg. Például a *neurális hálózat* és a *halászháló* jelentése teljesen eltérő. Ennek figyelembevételére az egyik módszer, ha a modellünket szópárokra építjük, és a szópárokat külön szókincsbeli tokenként kezeljük. Így a következő mondat: *Szeretek horgászni menni* a következő tokensorozatként lenne reprezentálva: *Szeretek horgászni*, *horgászni menni*, *menni horgászni*, *horgászni menni*. Ennek a megközelítésnek az a problémája, hogy a szótár mérete jelentősen megnő, és az olyan kombinációkat, mint a *horgászni menni* és a *vásárolni menni* külön tokenek reprezentálják, amelyek szemantikailag nem hasonlítanak egymásra, noha ugyanazt az igét tartalmazzák.  

Bizonyos esetekben három szóból álló kombinációkat, vagyis trigramokat is használhatunk. Ezért ezt a megközelítést gyakran **n-gramoknak**. nevezik. Emellett érdemes n-gramokat használni karakteralapú reprezentációval is; ebben az esetben az n-gramok nagyjából a különböző szótagoknak felelnek meg.

## Szózsák és TF/IDF

Az olyan feladatok megoldásakor, mint a szövegosztályozás, a szöveget egy rögzített méretű vektorral kell reprezentálnunk, amelyet a végső, teljesen összekapcsolt osztályozó bemeneteként használunk. Ennek egyik legegyszerűbb módja az egyes szavak reprezentációinak összevonása, például összeadásuk. Ha összeadjuk az egyes szavak one-hot kódolását, akkor a szövegben előforduló szavak gyakoriságát mutató vektort kapunk. A szöveg ilyen reprezentációját **szózsáknak** (BoW).

<img src="../../../../../translated_images/hu/bow.3811869cff59368d.webp" width="90%"/>

> A kép szerzője

A BoW lényegében azt reprezentálja, hogy mely szavak és milyen mennyiségben fordulnak elő a szövegben, ami valóban jól jelezheti, miről szól a szöveg. Például egy politikai témájú hírcikkben valószínűleg olyan szavak szerepelnek, mint a *elnök* és az *ország*, míg egy tudományos publikációban például ilyen szavak fordulhatnak elő: *ütköztető*, *felfedezett*, stb. A szógyakoriságok tehát sok esetben jól jelzik a szöveg tartalmát.

A BoW problémája, hogy bizonyos gyakori szavak, például az *és*, *van*, stb., a legtöbb szövegben előfordulnak, és ezeknek a legmagasabb a gyakoriságuk, így elfedik az igazán fontos szavakat. Csökkenthetjük ezeknek a szavaknak a jelentőségét, ha figyelembe vesszük, milyen gyakran fordulnak elő a teljes dokumentumgyűjteményben. Ez a fő gondolata a TF/IDF-módszernek, amelyről részletesebben is szó esik az ehhez a leckéhez mellékelt jegyzetfüzetekben.

Ezek a módszerek azonban nem képesek teljes mértékben figyelembe venni a szöveg **szemantikáját** . Ehhez nagyobb teljesítményű neurálishálózat-modellekre van szükség, amelyekről a fejezet későbbi részében lesz szó.

## ✍️ Gyakorlatok: Szövegreprezentáció

Folytasd a tanulást az alábbi jegyzetfüzetekkel:

* [Szövegreprezentáció PyTorch használatával](TextRepresentationPyTorch.ipynb)
* [Szövegreprezentáció TensorFlow használatával](TextRepresentationTF.ipynb)

## Összefoglalás

Eddig olyan technikákat tanultunk, amelyek gyakorisági súlyokat rendelhetnek a különböző szavakhoz. A jelentést és a szórendet azonban nem képesek reprezentálni. Ahogy a híres nyelvész, J. R. Firth 1935-ben mondta: „Egy szó teljes jelentése mindig a szövegkörnyezettől függ, és a jelentésnek a szövegkörnyezettől független vizsgálata nem vehető komolyan.” A kurzus későbbi részében megtanuljuk, hogyan ragadhatjuk meg a szövegkörnyezeti információkat nyelvimodellezéssel.

## 🚀 Kihívás

Próbálj ki további gyakorlatokat szózsákkal és különböző adatmodellekkel. Ihletet meríthetsz ebből a [Kaggle-versenyből](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Áttekintés és önálló tanulás

Gyakorold a szövegbeágyazásokkal és a szózsákos módszerekkel kapcsolatos készségeidet a [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Feladat: Jegyzetfüzetek](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->