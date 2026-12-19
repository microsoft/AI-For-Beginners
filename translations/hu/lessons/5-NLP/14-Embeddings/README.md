# Beágyazások

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/27)

A BoW- vagy TF/IDF-alapú osztályozók tanításakor `vocab_size`, nagy dimenziójú, {{}} hosszúságú zsák-szó vektorokkal dolgoztunk, és kifejezetten az alacsony dimenziójú pozícióreprezentációs vektorokról ritka, egy-egy elemet jelölő reprezentációra alakítottunk át. Ez az egy-egy elemet jelölő reprezentáció azonban nem memóriahatékony. Emellett minden szót egymástól függetlenül kezelünk, vagyis az egy-egy elemet jelölő kódolt vektorok nem fejezik ki a szavak közötti szemantikai hasonlóságot.

A **beágyazás** ötlete az, hogy a szavakat alacsonyabb dimenziójú, sűrű vektorokkal ábrázoljuk, amelyek valamilyen módon tükrözik a szó szemantikai jelentését. Később megbeszéljük, hogyan hozhatunk létre jelentéssel bíró szóbeágyazásokat, most azonban tekintsünk a beágyazásokra egyszerűen úgy, mint a szóvektor dimenzióinak csökkentésére szolgáló módszerre.

A beágyazási réteg tehát bemenetként egy szót kap, és egy megadott `embedding_size`. dimenziójú kimeneti vektort állít elő. Bizonyos értelemben nagyon hasonlít egy `Linear` réteghez, de ahelyett, hogy egy egy-egy elemet jelölő kódolt vektort kapna, bemenetként egy szó számát is képes fogadni, így elkerülhetjük nagyméretű, egy-egy elemet jelölő kódolt vektorok létrehozását.

Ha az osztályozó hálózatunk első rétegeként beágyazási réteget használunk, a zsák-szó modellről áttérhetünk a **beágyazási zsák** modellre: először a szövegünk minden szavát a hozzá tartozó beágyazássá alakítjuk, majd valamilyen összesítő függvényt számítunk ki ezeken a beágyazásokon, például `sum`, `average` vagy `max`.  

![Ábra, amely egy öt szóból álló sorozat beágyazásos osztályozóját mutatja.](../../../../../translated_images/hu/embedding-classifier-example.b77f021a7ee67eee.webp)

> A kép a szerző munkája

## ✍️ Gyakorlatok: Beágyazások

A tanulást folytasd az alábbi jegyzetfüzetekkel:
* [Beágyazások PyTorch használatával](EmbeddingsPyTorch.ipynb)
* [Beágyazások TensorFlow használatával](EmbeddingsTF.ipynb)

## Szemantikai beágyazások: Word2Vec

A beágyazási réteg megtanulta ugyan a szavakat vektorreprezentációkra leképezni, ez a reprezentáció azonban nem feltétlenül hordozott jelentős szemantikai tartalmat. Jó lenne olyan vektorreprezentációt megtanulni, amelyben a hasonló szavak vagy szinonimák vektorai valamilyen vektortávolság ((például az euklideszi távolság)).

szerint közel vannak egymáshoz. Ehhez egy nagy szöveggyűjteményen, meghatározott módon kell előtanítanunk a beágyazási modellt. A szemantikai beágyazások tanításának egyik módszere a [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Ez két fő architektúrán alapul, amelyek a szavak elosztott reprezentációjának előállítására szolgálnak:

 - **Folytonos szózsák** ((CBoW)) — ennél az architektúránál arra tanítjuk a modellt, hogy a környező kontextus alapján jósoljon meg egy szót. A következő n-gram $(W_{-2},W_{-1},W_0,W_1,W_2)$esetén a modell célja a következő megjóslása: $W_0$ a $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** megfordítja a CBoW feladatát: az aktuális szó alapján jósolja meg a környező szavakat.

A CBoW gyorsabb, míg a skip-gram lassabb, de jobban reprezentálja a ritkán előforduló szavakat.

![Ábra, amely a CBoW és a Skip-Gram algoritmusokat mutatja be a szavak vektorokká alakítására.](../../../../../translated_images/hu/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> A kép innen származik: [ez a tanulmány](https://arxiv.org/pdf/1301.3781.pdf)

Az előtanított Word2Vec-beágyazások (és más hasonló modellek, például a GloVe,) a neurális hálózatok beágyazási rétege helyett is használhatók. A szókészletekkel azonban foglalkoznunk kell, mivel a Word2Vec/és a GloVe előtanításához használt szókészlet valószínűleg eltér a szövegkorpuszunk szókészletétől. A fenti jegyzetfüzetekben megnézheted, hogyan oldható meg ez a probléma.

## Kontextuális beágyazások

A hagyományos, előtanított beágyazási reprezentációk — például a Word2Vec — egyik fontos korlátja a szójelentések egyértelműsítésének problémája. Bár az előtanított beágyazások képesek megragadni a szavak kontextusfüggő jelentésének egy részét, egy szó összes lehetséges jelentése ugyanabban a beágyazásban kódolódik. Ez problémát okozhat a további modellekben, mivel sok szó — például a „play” — jelentése a használati kontextustól függően változik.

Például a „play” szó jelentése meglehetősen eltérő ebben a két mondatban:

- Elmentem egy **színdarabra** a színházba.
- John szeretne **játszani** a barátaival.

A fenti előtanított beágyazások a „play” szó mindkét jelentését ugyanabban a beágyazásban reprezentálják. Ennek a korlátnak a leküzdéséhez olyan beágyazásokat kell létrehoznunk, amelyek egy **nyelvi modell**, alapján készülnek; ezt nagy szövegkorpuszon tanítják, és *ismeri* a szavak különböző kontextusokban való összekapcsolásának módját. A kontextuális beágyazások tárgyalása kívül esik ennek az útmutatónak a keretein, de a kurzus későbbi részében, a nyelvi modellekről szólva visszatérünk rájuk.

## Összefoglalás

Ebben a leckében megtanultad, hogyan hozhatsz létre és használhatsz beágyazási rétegeket TensorFlow-ban és PyTorch-ban, hogy jobban tükrözzék a szavak szemantikai jelentését.

## 🚀 Kihívás

A Word2Vecet számos érdekes alkalmazásban használták, többek között dalszövegek és versek generálására. Nézd meg [ezt a cikket](https://www.politetype.com/blog/word2vec-color-poems) , amely bemutatja, hogyan használt a szerző Word2Vecet versgenerálásra. Nézd meg [Dan Shiffmann videóját](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) is, hogy megismerd ennek a technikának egy másik magyarázatát. Ezután próbáld ki ezeket a technikákat a saját szövegkorpuszodon, amelyet akár a Kaggle-ről is beszerezhetsz.

## Opcionális extra: Beágyazások összehasonlítása a saját számítógépeden

Ha egy modern beágyazási modellt egy egyszerű zsák-szó modellel együtt szeretnél látni, próbáld ki az opcionális [Beágyazások összehasonlítása helyi modellel](../../X-Extras/X4-Embeddings/README.md) laborfeladatot. A Foundry Local segítségével egy kis modellt futtat a saját számítógépeden; nincs szükség fiókra vagy kulcsra, és csak akkor tölt le körülbelül 495 MB-ot, ha ezt jóváhagyod. A kurzus többi része nem függ ettől.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Ismétlés és önálló tanulás

Olvasd el ezt a Word2Vecről szóló tanulmányt: [A szóreprezentációk hatékony becslése vektortérben](https://arxiv.org/pdf/1301.3781.pdf)

## [Feladat: Jegyzetfüzetek](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->