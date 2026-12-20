# Figyelemmechanizmusok és transzformerek

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Az NLP egyik legfontosabb problémája **a gépi fordítás**, egy alapvető feladat, amely olyan eszközök alapjául szolgál, mint a Google Fordító. Ebben a részben a gépi fordításra, vagy általánosabban bármely *szekvencia-szekvencia* feladat (amelyet más néven **mondattranszdukciónak**).

Az RNN-ekben a szekvencia-szekvencia feladatot két rekurrens hálózattal valósítják meg. Az egyik hálózat, a **kódoló**, a bemeneti szekvenciát egy rejtett állapotba sűríti, míg egy másik hálózat, a **dekóder**, ezt a rejtett állapotot egy lefordított eredménnyé bontja ki. Ennek a megközelítésnek néhány problémája van:

* A kódolóhálózat utolsó állapotának nehéz felidéznie a mondat elejét, ezért a modell hosszú mondatok esetén gyengén teljesít.
* A szekvencia minden szava azonos hatással van az eredményre. A valóságban azonban a bemeneti szekvencia egyes szavai gyakran nagyobb hatással vannak a szekvencia kimeneteire, mint mások.

**Figyelemmechanizmusok** lehetővé teszik, hogy az RNN minden kimeneti előrejelzésénél súlyozzuk az egyes bemeneti vektorok kontextuális hatását. Megvalósításuk során rövidítéseket hozunk létre a bemeneti RNN köztes állapotai és a kimeneti RNN között. Így a kimeneti y szimbólum előállításakor<sub>t</sub>, figyelembe vesszük az összes bemeneti rejtett állapotot, h<sub>i</sub>különböző súlyozási együtthatókkal &alpha;<sub>t,i</sub>.

![Kódolót/dekódert és additív figyelemréteget ábrázoló kép](../../../../../translated_images/hu/encoder-decoder-attention.7a726296894fb567.webp)

> Az additív figyelemmechanizmust alkalmazó kódoló-dekóder modell, amelyet a [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf)idézve innen: [ez a blogbejegyzés](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

A figyelemmátrix {&alpha;<sub>i,j</sub>} azt mutatja meg, hogy bizonyos bemeneti szavak milyen mértékben vesznek részt a kimeneti szekvencia egy adott szavának létrehozásában. Az alábbi ábra egy ilyen mátrixra mutat példát:

![Az RNNsearch-50 által talált példaigazítás képe, forrás: Bahdanau – arviz.org](../../../../../translated_images/hu/bahdanau-fig3.09ba2d37f202a6af.webp)

> Ábra innen: [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (3. ábra)

A figyelemmechanizmusok jelentős szerepet játszanak abban, hogy az NLP jelenlegi vagy közelmúltbeli legkorszerűbb eredményeit elérjük. A figyelem alkalmazása azonban nagymértékben növeli a modellparaméterek számát, ami az RNN-ek skálázásával kapcsolatos problémákhoz vezetett. Az RNN-ek skálázásának egyik fő korlátja, hogy a modellek rekurrens jellege megnehezíti a tanítás kötegelését és párhuzamosítását. Egy RNN-ben a szekvencia minden elemét sorrendben kell feldolgozni, ezért a feldolgozás nem párhuzamosítható könnyen.

![Egy kódoló kínai karaktereket olvas, miközben egy dekóder az „A tudás hatalom” angol kifejezést állítja elő.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Ábra innen: [a Google blogja](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

A figyelemmechanizmusok bevezetése és ez a korlátozás vezettek a ma ismert és használt transzformermodellek létrehozásához, a BERT-től (2018) a GPT nagy nyelvi modellek családjáig.

## Transzformermodellek

A transzformerek egyik fő gondolata az RNN-ek szekvenciális jellegének elkerülése, és olyan modell létrehozása, amely a tanítás során párhuzamosítható. Ezt két ötlet megvalósításával érjük el:

* pozicionális kódolás
* önfigyelmi mechanizmus használata a mintázatok rögzítésére RNN-ek helyett (vagy CNN-ek) (ezért a transzformereket bemutató tanulmány címe *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Pozicionális kódolás/Beágyazás

A pozicionális kódolás ötlete a következő. 
1. RNN-ek használatakor a tokenek relatív pozícióját a lépések száma jelöli, ezért azt nem kell külön megadni. 
2. Amikor azonban áttérünk a figyelem használatára, ismernünk kell a tokenek egymáshoz viszonyított helyét a szekvencián belül. 
3. A pozicionális kódoláshoz a tokenek szekvenciáját a szekvencián belüli tokenpozíciók sorozatával egészítjük ki (vagyis egy számsorozattal: 0, 1, 2, ...; az alábbi ábra 1-től kezdi a számlálást, ami ugyanúgy működik).
4. Ezután a token pozícióját összekapcsoljuk egy tokenbeágyazási vektorral. A pozíciót jelölő (egész számot) vektorrá alakíthatjuk különböző módszerekkel:

* Tanítható beágyazás, a tokenbeágyazáshoz hasonlóan. Ezt a megközelítést vizsgáljuk itt. Beágyazási rétegeket alkalmazunk mind a tokenekre, mind a pozícióikra; így azonos dimenziójú beágyazási vektorokat kapunk, amelyeket ezután összeadunk.
* Rögzített pozíciókódoló függvény, ahogyan azt az eredeti tanulmány javasolja.

<img src="../../../../../translated_images/hu/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> A szerző képe

A pozicionális beágyazással kapott eredmény egyaránt beágyazza az eredeti tokent és annak szekvencián belüli pozícióját.

### Többfejes önfigyelem

Ezután rögzítenünk kell bizonyos mintázatokat a szekvencián belül. Ehhez a transzformerek egy **önfigyelmi** mechanizmust használnak, amely lényegében azonos a bemeneti és kimeneti szekvenciára alkalmazott figyelemmel. Az önfigyelem alkalmazásával figyelembe vehetjük a mondatbeli **kontextust** és megvizsgálhatjuk, mely szavak állnak kapcsolatban egymással. Például megállapíthatjuk, hogy mely szavakra utalnak vissza névmások, például az „ *it*, ”, és a kontextust is figyelembe vehetjük:

![„Az állat nem kelt át az utcán, mert túl fáradt volt”: az „it” szóból kiinduló figyelem legerősebben az „animal” szóra irányul. Ha a „tired” szót „wide”-ra változtatjuk, a figyelem legerősebben a „street” szóra irányul.](../../../../../translated_images/hu/CoreferenceResolution.861924d6d384a7d6.webp)

> Kép a [Google Blogból](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

A transzformerekben **többfejes figyelmet** használunk, hogy a hálózat többféle függőséget is rögzíthessen, például hosszú és rövid távú szókapcsolatokat, koreferenciát és egyéb kapcsolatokat.

[TensorFlow Notebook](TransformersTF.ipynb) további részleteket tartalmaz a transzformer-rétegek megvalósításáról.

### Kódoló-dekóder figyelem

A transzformerek két helyen használnak figyelmet:

* A bemeneti szöveg mintázatainak rögzítésére, önfigyelem használatával
* Szekvenciafordításra – ez a kódoló és a dekóder közötti figyelmi réteg.

A kódoló-dekóder figyelem nagyon hasonlít az RNN-ekben használt figyelemmechanizmushoz, amelyet a rész elején ismertettünk. Ez az animált ábra szemlélteti a kódoló-dekóder figyelem szerepét.

![Animált GIF, amely bemutatja, hogyan történnek az értékelések a transzformermodellekben.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Mivel minden bemeneti pozíció egymástól függetlenül van hozzárendelve minden kimeneti pozícióhoz, a transzformerek jobban párhuzamosíthatók, mint az RNN-ek, így sokkal nagyobb és kifejezőbb nyelvi modellek hozhatók létre. Minden figyelmi fej megtanulhat különböző szókapcsolatokat, ami javítja a későbbi természetesnyelv-feldolgozási feladatok teljesítményét.

## BERT

**A BERT** (a transzformerekből származó kétirányú kódolóreprezentációk) egy nagyon nagy, többrétegű transzformerhálózat: a *BERT-base*, esetében 12, míg a *BERT-large*. A modellt először egy nagy szövegkorpuszon tanítják elő (Wikipédia + könyvek) felügyelet nélküli tanítással, (egy mondat kitakart szavainak előrejelzésével). Az előtanítás során a modell jelentős nyelvi ismereteket sajátít el, amelyek finomhangolással más adathalmazokon is hasznosíthatók. Ezt a folyamatot **transzfertanulásnak**.

![A BERT egy kitakart szót tartalmazó mondatot kap, és a kitakart pozíció kimenete alapján előrejelzi a szót.](../../../../../translated_images/hu/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Kép [forrása](http://jalammar.github.io/illustrated-bert/)

## ✍️ Gyakorlatok: transzformerek

A tanulást az alábbi jegyzetfüzetekkel folytathatod:

* [Transzformerek PyTorch-ban](TransformersPyTorch.ipynb)
* [Transzformerek TensorFlow-ban](TransformersTF.ipynb)

## Összegzés

Ebben a leckében megismerkedtél a transzformerekkel és a figyelemmechanizmusokkal, amelyek az NLP eszköztárának alapvető elemei. A transzformer-architektúráknak számos változata létezik, köztük a BERT, a DistilBERT, a BigBird és a GPT, amelyek finomhangolhatók. A [HuggingFace-csomag](https://github.com/huggingface/) tárhelyet biztosít számos ilyen architektúra PyTorch segítségével történő tanításához. A Transformers v5 már nem támogatja a TensorFlow-t, ezért a [TensorFlow-jegyzetfüzet](TransformersTF.ipynb) Keras segítségével valósít meg egy transzformerblokkot, és nem használ Hugging Face modelleket.

## 🚀 Kihívás

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Ismétlés és önálló tanulás

* [Blogbejegyzés](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), amely elmagyarázza a klasszikus [Attention is all you need](https://arxiv.org/abs/1706.03762) transzformerekről szóló tanulmányt.
* [Blogbejegyzés-sorozat](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) a transzformerekről, amely részletesen ismerteti az architektúrát.

## [Feladat](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->