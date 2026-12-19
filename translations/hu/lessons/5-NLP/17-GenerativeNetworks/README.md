# Generatív hálózatok

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/33)

A visszatérő neurális hálózatok (RNN-ek) és kapuzott sejtváltozataik, például a hosszú rövid távú memória-sejtek (LSTM-ek) és a kapuzott visszatérő egységek (GRU-k) lehetőséget biztosítottak a nyelvi modellezésre, mivel képesek megtanulni a szavak sorrendjét, és előre jelezni egy sorozat következő szavát. Ez lehetővé teszi, hogy az RNN-eket **generatív feladatokra**, használjuk, például hagyományos szöveggenerálásra, gépi fordításra, sőt képaláírások készítésére is.

> ✅ Gondolj arra, hányszor segítettek már a generatív feladatok, például a gépelés közbeni szövegkiegészítés. Nézz utána, hogy kedvenc alkalmazásaid használnak-e RNN-eket.

Az előző egységben tárgyalt RNN-architektúrában minden RNN-egység a következő rejtett állapotot állította elő kimenetként. Azonban minden visszatérő egységhez hozzáadhatunk egy további kimenetet is, amellyel olyan **sorozatot** (állíthatunk elő, amely ugyanolyan hosszú, mint az eredeti sorozat). Emellett olyan RNN-egységeket is használhatunk, amelyek nem kapnak minden lépésben bemenetet, hanem csak egy kezdeti állapotvektort, majd kimenetek sorozatát állítják elő.

Ez az alábbi ábrán látható különböző neurális architektúrákat tesz lehetővé:

![A visszatérő neurális hálózatok gyakori mintáit bemutató ábra.](../../../../../translated_images/hu/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Kép a blogbejegyzésből [A visszatérő neurális hálózatok elképesztő hatékonysága](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) szerzője: [Andrej Karpaty](http://karpathy.github.io/)

* **Egy bemenet, egy kimenet** hagyományos neurális hálózat egy bemenettel és egy kimenettel
* **Egy bemenet, több kimenet** olyan generatív architektúra, amely egy bemeneti értéket fogad, és kimeneti értékek sorozatát állítja elő. Ha például egy **képaláírás-készítő** hálózatot szeretnénk betanítani, amely szöveges leírást készít egy képről, bemenetként megadhatjuk a képet, egy CNN-nel előállíthatjuk a rejtett állapotát, majd egy visszatérő lánc segítségével szavanként generálhatjuk a képaláírást
* **Több bemenet, egy kimenet** az előző egységben bemutatott RNN-architektúráknak felel meg, például a szövegosztályozásnak
* **Több bemenet, több kimenet**, vagy **szekvencia-szekvencia** olyan feladatoknak felel meg, mint a **gépi fordítás**, amelynél az első RNN összegyűjti a bemeneti sorozat összes információját a rejtett állapotban, egy másik RNN-lánc pedig kibontja ezt az állapotot a kimeneti sorozattá.

Ebben az egységben egyszerű generatív modellekre összpontosítunk, amelyek segítségével szöveget állíthatunk elő. Az egyszerűség kedvéért karakterszintű tokenizálást használunk.

Ezt az RNN-t arra tanítjuk be, hogy lépésről lépésre szöveget generáljon. Minden lépésben egy `nchars`karakter hosszúságú karaktersorozatot veszünk, és arra kérjük a hálózatot, hogy minden bemeneti karakterhez állítsa elő a következő kimeneti karaktert:

![A „HELLO” szó RNN általi generálásának példáját bemutató ábra.](../../../../../translated_images/hu/rnn-generate.56c54afb52f9781d.webp)

Szöveg generálásakor (az inferencia során), egy **prompttal**, indulunk, amely áthalad az RNN-cellákon, és létrehozza a köztes állapotot. Ezután ebből az állapotból indul a generálás. Egyszerre egy karaktert állítunk elő, majd az állapotot és a generált karaktert továbbítjuk egy másik RNN-cellának a következő karakter előállításához. Ezt addig folytatjuk, amíg elegendő karaktert nem generáltunk.

<img src="../../../../../translated_images/hu/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> A kép a szerző alkotása

## ✍️ Gyakorlatok: Generatív hálózatok

A tanulást az alábbi jegyzetfüzetekkel folytathatod:

* [Generatív hálózatok PyTorch használatával](GenerativePyTorch.ipynb)
* [Generatív hálózatok TensorFlow használatával](GenerativeTF.ipynb)

## Lágy szöveggenerálás és hőmérséklet

Az egyes RNN-cellák kimenete a karakterek valószínűségi eloszlása. Ha a generált szöveg következő karaktereként mindig a legnagyobb valószínűségű karaktert választjuk, a szöveg gyakran újra és újra ugyanazon karakterláncok között kezd „körözni”, ahogy ebben a példában is:

```
today of the second the company and a second the company ...
```

Ha azonban megnézzük a következő karakter valószínűségi eloszlását, előfordulhat, hogy néhány legnagyobb valószínűség között nincs nagy különbség: például az egyik karakter valószínűsége 0,2, egy másiké pedig 0,19 stb. Például a sorozat következő karakterét keresve: '*play*', a következő karakter egyaránt lehet szóköz vagy **e** (ahogy a *player*).

szóban. Ebből arra következtethetünk, hogy nem mindig „méltányos” a nagyobb valószínűségű karaktert választani, hiszen a második legvalószínűbb választás is értelmes szöveghez vezethet. Bölcsebb **mintavételezni** a karaktereket a hálózat kimenete által megadott valószínűségi eloszlásból. Használhatunk egy **hőmérséklet**, paramétert is, amely ellaposítja a valószínűségi eloszlást, ha több véletlenszerűséget szeretnénk, vagy meredekebbé teszi, ha inkább a legnagyobb valószínűségű karaktereket részesítenénk előnyben.

Nézd meg a fent hivatkozott jegyzetfüzetekben, hogyan valósul meg ez a lágy szöveggenerálás.

## Összefoglalás

Bár a szöveggenerálás önmagában is hasznos lehet, a fő előnye abban rejlik, hogy RNN-ek segítségével szöveget generálhatunk egy kezdeti jellemzővektorból. A szöveggenerálást például a gépi fordítás részeként is használják (szekvencia-szekvencia esetén az állapotvektor a *kódolóból* származik, és a lefordított üzenet előállítására vagy *dekódolására* használjuk), illetve képek szöveges leírásának létrehozására (amikor a jellemzővektor egy CNN-alapú jellemzőkinyerőből származik).

## 🚀 Kihívás

Végezz el néhány Microsoft Learn-tananyagot a témában

* Szöveggenerálás [PyTorch használatával](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow használatával](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Ismétlés és önálló tanulás

Az alábbi cikkekkel bővítheted az ismereteidet

* A szöveggenerálás különböző megközelítései Markov-lánccal, LSTM-mel és GPT-2-vel: [blogbejegyzés](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Szöveggenerálási példa a [Keras dokumentációjában](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Feladat](lab/README.md)

Láttuk, hogyan lehet karakterenként szöveget generálni. A laborban a szószintű szöveggenerálást fogod megvizsgálni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->