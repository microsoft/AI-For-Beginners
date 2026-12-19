# Természetesnyelv-feldolgozás

![Az NLP-feladatok összefoglalása egy firkán](../../../../translated_images/hu/ai-nlp.b22dcb8ca4707cea.webp)

Ebben a részben arra összpontosítunk, hogyan használhatók a neurális hálózatok a következőkkel kapcsolatos feladatok megoldására: **természetesnyelv-feldolgozás (NLP)**. Számos olyan NLP-probléma van, amelyet szeretnénk, ha a számítógépek meg tudnának oldani:

* **Szövegosztályozás** tipikus, szövegsorozatokra vonatkozó osztályozási probléma. Ilyen például az e-mail-üzenetek spam vagy nem spam kategóriába sorolása, illetve a cikkek sport, üzlet, politika stb. szerinti kategorizálása. A chatbotok fejlesztésekor gyakran azt is meg kell értenünk, mit akart mondani a felhasználó – ilyenkor **szándékosztályozással**. foglalkozunk. A szándékosztályozás során gyakran sok kategóriát kell kezelnünk.
* **Személyhangulat-elemzés** egy szöveg hangulatát azonosítja. Lehet osztályozási feladat, (például pozitív vagy negatív) vagy regressziós feladat, (amely folytonos értéket jósol meg). Az **aspektusalapú hangulatelemzés** (ABSA)során különböző aspektumokhoz rendeljük a hangulatot, például: *Ebben az étteremben ízlett a konyha, de a hangulat borzalmas volt*.
* **Névelemek felismerése** (NER) bizonyos entitások szövegből való kinyerését jelenti. Például meg kell értenünk, hogy a következő kifejezésben: *Holnap Párizsba kell repülnöm* a szó *holnap* a DÁTUM-ra utal, míg *Párizs* HELYSZÍN.  
* **Kulcsszavak kinyerése** hasonlít a NER-re, de itt automatikusan kell kinyernünk a mondat jelentése szempontjából fontos szavakat, anélkül, hogy előzetesen konkrét entitástípusokra tanítanánk be a modellt.
* **Szövegklaszterezés** akkor lehet hasznos, ha hasonló mondatokat szeretnénk csoportosítani, például a műszaki támogatási beszélgetésekben szereplő hasonló kéréseket.
* **Kérdések megválaszolása** azt jelenti, hogy a modell képes megválaszolni egy konkrét kérdést. Bemenetként egy szövegrészletet és egy kérdést kap, majd meg kell adnia a szöveg azon részét, amely tartalmazza a választ (vagy esetenként magát a választ kell megfogalmaznia).
* **Szöveggenerálás** a modell azon képessége, hogy új szöveget hozzon létre. Osztályozási feladatnak tekinthető, amely a következő betűt/vagy szót jósolja meg valamilyen *szöveges prompt*. Az összetett szöveggeneráló modellek, amelyeket nagy nyelvi modelleknek nevezünk, (ilyen például a GPT-család, lásd a [20. leckét](./20-LangModels/README.md)), más NLP-feladatok, például osztályozás megoldására is képesek egy [promptprogramozásnak](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) vagy [prompttervezésnek](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Szövegösszefoglalás** az a technika, amikor azt szeretnénk, hogy a számítógép „elolvasson” egy hosszú szöveget, majd néhány mondatban összefoglalja.
* **Gépi fordítás** tekinthető az egyik nyelven történő szövegértés és egy másik nyelven történő szöveggenerálás kombinációjának.

Kezdetben a legtöbb NLP-feladatot hagyományos módszerekkel, például nyelvtanokkal oldották meg. A gépi fordításnál például elemzőprogramok alakították át a kezdeti mondatot szintaktikai fává, majd magasabb szintű szemantikai struktúrákat vontak ki a mondat jelentésének reprezentálására. E jelentés és a célnyelv nyelvtana alapján aztán létrehozták a fordítást. Manapság számos NLP-feladat hatékonyabban oldható meg neurális hálózatokkal.

> Számos klasszikus NLP-módszer megvalósítása megtalálható a következőben: [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Python-könyvtárban. Kiváló [NLTK-könyv](https://www.nltk.org/book/) is elérhető online, amely bemutatja, hogyan lehet különböző NLP-feladatokat megoldani az NLTK segítségével.

A kurzus során főként a neurális hálózatok NLP-feladatokhoz való használatára összpontosítunk, és szükség esetén az NLTK-t is használjuk.

Már megtanultuk, hogyan használhatók a neurális hálózatok táblázatos adatok és képek feldolgozására. Az ilyen adattípusok és a szöveg közötti fő különbség az, hogy a szöveg változó hosszúságú sorozat, míg a képek bemeneti mérete előre ismert. A konvolúciós hálózatok képesek mintázatokat kinyerni a bemeneti adatokból, a szövegbeli mintázatok azonban összetettebbek. Például a tagadás tetszőleges számú szóval elválhat az alanytól, (pl. *Nem szeretem a narancsot*, szemben ezzel: *Nem szeretem azokat a nagy, színes, ízletes narancsokat*), és ezt továbbra is egyetlen mintázatként kell értelmezni. A nyelv kezeléséhez ezért új neurálishálózat-típusokat kell bevezetnünk, például *rekurrens hálózatokat* és *transzformereket*.

## Könyvtárak telepítése

A PyTorch követelményei (`requirements-pytorch.txt`) és a TensorFlow követelményei (`requirements-tf.txt`) frissültek az aktuális jegyzetfüzetekhez. Különösen a következőkre érdemes figyelni:

* A PyTorch-jegyzetfüzetek már nem használják a következőt: `torchtext`, amelynek [fejlesztése leállt](https://docs.pytorch.org/text/stable/). Az adatok betöltéséhez és a szókészletek létrehozásához az egyes leckemappákban található kis `nlpdata.py` segédprogramot használják, az embeddingeket bemutató jegyzetfüzet GloVe-vektorai pedig innen származnak: `gensim.downloader`.
* A TensorFlow-jegyzetfüzetek a Keras 3-at használják, a verziókat pedig a következő fájl rögzíti: [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). A fájlban nem szerepel a Hugging Face Transformers: [A Transformers v5 eltávolítja a TensorFlow-háttérprogramot](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), ezért a TensorFlow transzformer-jegyzetfüzete saját transzformerblokkot épít, és nem finomhangol Hugging Face BERT-modelleket; ehhez használd a PyTorch-jegyzetfüzetet.
* `tensorflow_text` nem rendelkezik Windowsra készült kerékcsomagokkal, ezért csak Linuxra és macOS-re települ. Egyik TensorFlow-jegyzetfüzetnek sincs rá szüksége.
* `tensorflow-datasets` importálja, `importlib_resources` de csak a 3.9-esnél régebbi Python-verziókhoz adja meg függőségként, ezért mind ez a fájl, mind a kurzus követelményeit felsoroló fájl tartalmazza. A PyArrow verzióját is 25.0.0-ra rögzítik, hogy megmaradjon a kompatibilitás a kurzus NumPy 1.26-os környezetével. A gyökérkönyvtár követelményfájljai most ugyanezt a TensorFlow 2.21-es verziócsaládot használják; a régebbi TensorFlow 2.17-es környezetekben protobuf-ütközés léphet fel – (lásd a [troubleshoot.md](../../troubleshoot.md)).
* A TensorFlow-alapú névelem-felismerési jegyzetfüzetnek szüksége van a következő `ner_dataset.csv` fájlra, amelyet a [Kaggle-ről](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)kell letöltened a jegyzetfüzet mappájába.

Használj elkülönített környezetet, és ellenőrizd a választott jegyzetfüzet függőségeit. A két keretrendszer követelményei különböznek.

**TELJES FUTTATÁS:** A jelenlegi TensorFlow-követelményeket a kurzus és a Binder követelményeivel együtt telepítettük Linux Docker-környezetben, Python 3.11.18 és 3.12.16, NumPy 1.26.4, valamint SciPy 1.13.1 használatával. A tároló gyökérkönyvtárából futtatva a `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` mind a nyolc offline ellenőrzés sikeresen lefutott, beleértve az adatkészletek előkészítését, a tokenizálást, a tanítást és a modell mentését.

**FÜSTTESZT-FUTTATÁS:** E követelmények korábbi verzióit Python 3.13 alatt telepítettük; ekkor a hat TensorFlow Datasets-jegyzetfüzet és a hét PyTorch-jegyzetfüzet az első hat kódcelláig futott le.

**NEM FUTTATTUK:** Az NLP-jegyzetfüzeteket nem futtattuk újra teljes egészében a frissített összeállítással. Néhány adatkészleteket vagy előtanított modelleket tölt le (az embeddingeket bemutató jegyzetfüzet például körülbelül 1,7 GB-ot tölt le), ami jelentős lemezterületet és hálózati hozzáférést igényelhet.

> A TensorFlow-val végzett NLP-ről a következő oldalon próbálhatsz tanulni: [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Megjegyzések a PyTorch segédkódjához

A PyTorch segédprogramjai a 0-s indexet kitöltéshez, az 1-es indexet pedig az ismeretlen szavakhoz tartják fenn az adatkészlet szókészletében. Ha külső szókészletet használsz, amelyből hiányzik a következő: `<unk>`, adj meg egy `unk` indexet a `encode` számára, és gondoskodj arról, hogy a modellben legyen hozzá tartozó embedding-sor. A jelentett epochveszteség a skaláris batch-veszteségek mintaszámmal súlyozott átlaga; az összegező redukciójú veszteségeket el kell osztani a példák számával.

## Figyelmeztetés a GPU-ra

Ebben a részben néhány példában meglehetősen nagy modelleket fogunk tanítani.
* **Használj GPU-val rendelkező számítógépet**: Nagy modellekkel végzett munka esetén a várakozási idő csökkentése érdekében érdemes GPU-val rendelkező számítógépen futtatni a jegyzetfüzeteket.
* **A GPU-memória korlátai**: GPU-n történő futtatáskor előfordulhat, hogy elfogy a GPU-memória, különösen nagy modellek tanítása közben.
* **GPU-memóriahasználat**: A tanítás során felhasznált GPU-memória mennyisége több tényezőtől függ, köztük a minibatch méretétől.
* **A minibatch méretének csökkentése**: Ha GPU-memóriával kapcsolatos problémába ütközöl, lehetséges megoldásként csökkentsd a kódban a minibatch méretét.
* **A TensorFlow GPU-memória-felszabadítása**: A TensorFlow régebbi verziói több modell egyetlen Python-kernelben történő tanításakor nem feltétlenül szabadítják fel megfelelően a GPU-memóriát. A GPU-memória hatékony kezeléséhez beállíthatod, hogy a TensorFlow csak szükség esetén foglaljon le GPU-memóriát.
* **Kód hozzáadása**: Ha azt szeretnéd, hogy a TensorFlow csak szükség esetén növelje a GPU-memória lefoglalását, illeszd be a következő kódot a jegyzetfüzeteidbe:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Ha az NLP klasszikus gépi tanulási megközelítéséről szeretnél tanulni, látogass el ide: [ez a leckékből álló sorozat](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Ebben a részben
Ebben a részben a következőket tanuljuk meg:

* [Szöveg tenzorokként való reprezentálása](13-TextRep/README.md)
* [Szóbeágyazások](14-Embeddings/README.md)
* [Nyelvi modellezés](15-LanguageModeling/README.md)
* [Rekurrens neurális hálózatok](16-RNN/README.md)
* [Generatív hálózatok](17-GenerativeNetworks/README.md)
* [Transzformerek](18-Transformers/README.md)
* [Névelemek felismerése](19-NER/README.md)
* [Előtanított nagy nyelvi modellek](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->