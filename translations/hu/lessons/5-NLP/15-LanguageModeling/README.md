# Nyelvi modellezés

A szemantikai beágyazások, például a Word2Vec és a GloVe, valójában az első lépést jelentik a **nyelvi modellezés** felé – olyan modellek létrehozását, amelyek valamiképpen *megértik* (vagy *reprezentálják*) a nyelv természetét.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/29)

A nyelvi modellezés fő gondolata az, hogy címkézetlen adatkészleteken, felügyelet nélküli módon tanítjuk őket. Ez azért fontos, mert hatalmas mennyiségű címkézetlen szöveg áll rendelkezésre, míg a címkézett szöveg mennyiségét mindig korlátozza a címkézésre fordítható munka. Leggyakrabban olyan nyelvi modelleket építhetünk, amelyek képesek **hiányzó szavak előrejelzésére** a szövegben, mert egyszerű véletlenszerűen elfedni egy szót a szövegben, majd tanítómintaként használni.

## Beágyazások tanítása

Korábbi példáinkban előre betanított szemantikai beágyazásokat használtunk, de érdekes megnézni, hogyan lehet ezeket betanítani. Több lehetséges ötlet is alkalmazható:

* **N-Gram** nyelvi modellezés, amikor egy tokent az előző N token alapján jósolunk meg (N-gram)
* **Folytonos szózsák (Continuous Bag-of-Words)** (CBoW), amikor a középső tokent jósoljuk meg $W_0$ a tokensorozatban $W_{-N}$, ..., $W_N$.
* **Skip-gram**, amikor szomszédos tokenek egy halmazát jósoljuk meg {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} a középső tokenből $W_0$.

![Kép a szavak vektorokká alakításáról szóló tanulmányból](../../../../../translated_images/hu/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Kép innen: [ebből a tanulmányból](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Példajegyzetfüzetek: CBoW-modell tanítása

A tanulást folytasd az alábbi jegyzetfüzetekben:

* [CBoW Word2Vec tanítása TensorFlow-val](CBoW-TF.ipynb)
* [CBoW Word2Vec tanítása PyTorch-csal](CBoW-PyTorch.ipynb)

## Word2Vec és FastText tanítása Gensim segítségével

Miután magad megírtál egy tanító ciklust, próbálj ki egy olyan könyvtárat, amely elvégzi helyetted a ciklus kezelését. [Word2Vec és FastText tanítása Gensim segítségével](Embeddings-Gensim.ipynb), eredetileg @pravin-python közreműködésével, CBoW-, skip-gram- és FastText-beágyazásokat tanít az AG News adathalmazon. Hasonló szavakat vizsgál, megjeleníti a vektorokat, elmenti és újratölti őket, valamint összehasonlítja a rögzített és finomhangolt beágyazásokat egy hírosztályozóban.

Használj Python 3.11-et vagy 3.12-t Gensim 4.4.0-val. Telepítsd ennek a jegyzetfüzetnek a [követelményeit](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) külön környezetbe; a fájl együtt rögzíti a NumPy 1.26.4-et és a SciPy 1.17.1-et. A teljes CPU-s futtatás Linux Dockerben 2026-12-12-én 143 másodpercig tartott Python 3.11.18-cal, illetve 151 másodpercig Python 3.12.16-tal, négy CPU-s korláttal és az alapértelmezett adatokkal, valamint tanítási beállításokkal. Ezek mérések, nem időkorlátok; más gépeken tovább tarthat. A jegyzetfüzet az ismert szavakat nem tartalmazó cikkek kezelését is ismerteti.

## Összegzés

Az előző leckében láttuk, hogy a szóbeágyazások varázslatosan működnek! Most már tudjuk, hogy a szóbeágyazások tanítása nem túl bonyolult feladat, és szükség esetén képesnek kell lennünk saját szóbeágyazásokat tanítani szakterület-specifikus szövegekre. 

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Ismétlés és önálló tanulás

* [Hivatalos PyTorch-oktatóanyag a nyelvi modellezésről](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Hivatalos TensorFlow-oktatóanyag Word2Vec-modell tanításáról](https://www.TensorFlow.org/tutorials/text/word2vec).
* Lásd a [Gensim Word2Vec dokumentációját](https://radimrehurek.com/gensim/models/word2vec.html) a könyvtár tanítási paramétereiről.

## 🚀 [Feladat: Skip-Gram-modell tanítása](lab/README.md)

A laborfeladatban arra kérünk, hogy módosítsd ennek a leckének a kódját, és CBoW helyett skip-gram modellt taníts. [Olvasd el a részleteket](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->