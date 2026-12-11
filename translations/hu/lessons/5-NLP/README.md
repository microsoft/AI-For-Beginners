# Természetes nyelvfeldolgozás

![Az NLP-feladatok összefoglalása egy firkán](../../../../translated_images/hu/ai-nlp.b22dcb8ca4707cea.webp)

Ebben a szakaszban arra összpontosítunk, hogyan használhatók a neurális hálózatok a következőkkel kapcsolatos feladatok megoldására: **Természetes nyelvfeldolgozás (NLP)**. Számos olyan NLP-feladat van, amelyet szeretnénk, ha a számítógépek meg tudnának oldani:

* **Szövegosztályozás** tipikus osztályozási feladat szövegsorozatok esetében. Ilyen például az e-mail-üzenetek spamként vagy nem spamként való besorolása, illetve a cikkek sport, üzlet, politika stb. kategóriákba sorolása. Chatbotok fejlesztésekor gyakran azt is meg kell értenünk, mit akart mondani a felhasználó – ilyenkor a **szándékfelismeréssel**. foglalkozunk. A szándékfelismerés során gyakran sok kategóriát kell kezelnünk.
* **Érzelemelemzés** tipikus regressziós feladat, amelyben egy számot kell hozzárendelnünk: (egy érzelmi értéket) aszerint, mennyire pozitív/vagy negatív egy mondat jelentése. Az érzelemelemzés fejlettebb változata az **aspektusalapú érzelemelemzés** (ABSA), amelyben nem az egész mondathoz, hanem annak különböző részeihez rendelünk érzelmi értéket (az aspektusokhoz), például: *Ebben az étteremben ízlett az étel, de a hangulat borzalmas volt*.
* **Névelem-felismerés** (NER) arra a feladatra utal, hogy bizonyos entitásokat nyerjünk ki a szövegből. Például meg kell értenünk, hogy a következő kifejezésben: *Holnap Párizsba kell repülnöm* a szó *holnap* a DÁTUM kategóriába tartozik, míg *Párizs* HELYSZÍN.  
* **Kulcsszókinyerés** hasonló a névelem-felismeréshez, de ilyenkor automatikusan, bizonyos entitástípusokra való előzetes betanítás nélkül kell kinyernünk a mondat jelentése szempontjából fontos szavakat.
* **Szövegklaszterezés** akkor lehet hasznos, ha hasonló mondatokat szeretnénk csoportokba rendezni, például a műszaki támogatással folytatott beszélgetésekben elhangzó hasonló kéréseket.
* **Kérdésmegválaszolás** az a képesség, hogy a modell választ adjon egy konkrét kérdésre. A modell bemenetként kap egy szövegrészletet és egy kérdést, majd meg kell jelölnie a szövegben azt a helyet, ahol a kérdésre adott válasz megtalálható (vagy esetenként létre kell hoznia a válasz szövegét).
* **Szöveggenerálás** az a képesség, amellyel egy modell új szöveget hozhat létre. Felfogható olyan osztályozási feladatként, amely megjósolja a következő betűt/vagy szót valamilyen *szöveges prompt alapján*. A fejlett szöveggeneráló modellek, például a GPT-3, más NLP-feladatokat, például osztályozást is képesek megoldani az úgynevezett [promptprogramozással](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) vagy [prompttervezéssel](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Szövegösszefoglalás** olyan technika, amellyel a számítógép „elolvassa” a hosszú szöveget, majd néhány mondatban összefoglalja.
* **Gépi fordítás** az egyik nyelvű szöveg megértése és egy másik nyelven történő szöveggenerálás kombinációjaként fogható fel.

Kezdetben az NLP-feladatok többségét hagyományos módszerekkel, például nyelvtanokkal oldották meg. Gépi fordításkor például elemzőket használtak a kiinduló mondat szintaktikai fára alakítására, majd magasabb szintű szemantikai struktúrákat nyertek ki a mondat jelentésének reprezentálására. Végül a jelentés és a célnyelv nyelvtana alapján állították elő a fordítást. Napjainkban számos NLP-feladat hatékonyabban oldható meg neurális hálózatokkal.

> Számos klasszikus NLP-módszert a(z) [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Python-könyvtár valósít meg. Elérhető egy kiváló [NLTK Book](https://www.nltk.org/book/) is, amely bemutatja, hogyan oldhatók meg különböző NLP-feladatok az NLTK segítségével.

A kurzus során főként a neurális hálózatok NLP-feladatokhoz való használatára összpontosítunk, és szükség esetén az NLTK-t is használjuk.

Már tanultunk a neurális hálózatok táblázatos adatok és képek feldolgozására való használatáról. A fő különbség e két adattípus és a szöveg között az, hogy a szöveg változó hosszúságú sorozat, míg képek esetén a bemenet mérete előre ismert. A konvolúciós hálózatok képesek mintázatokat kinyerni a bemeneti adatokból, a szövegbeli mintázatok azonban összetettebbek. Például a tagadás tetszőleges számú szóval elválhat az alanytól (például: *Nem szeretem a narancsot*, szemben ezzel: *Nem szeretem azokat a nagy, színes, ízletes narancsokat*), és ezt akkor is egyetlen mintaként kell értelmezni. Ezért a nyelv kezeléséhez új neurálishálózat-típusokat kell bevezetnünk, például *rekurrens hálózatokat* és *transzformereket*.

## Könyvtárak telepítése

Ha helyi Python-telepítést használsz a kurzus futtatásához, előfordulhat, hogy az NLP-hez szükséges összes könyvtárat telepítened kell az alábbi parancsokkal:

**PyTorch esetén**
```bash
pip install -r requirements-pytorch.txt
```
**TensorFlow esetén**
```bash
pip install -r requirements-tf.txt
```

> A TensorFlow-val is kipróbálhatod az NLP-t a következő oldalon: [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Figyelmeztetés a GPU-ról

Ebben a szakaszban néhány példában meglehetősen nagy modelleket fogunk betanítani.
* **Használj GPU-val rendelkező számítógépet**: Nagy modellekkel végzett munka során érdemes GPU-val rendelkező számítógépen futtatnod a notebookokat, hogy csökkentsd a várakozási időt.
* **GPU-memóriakorlátok**: A GPU használata memóriakimerüléshez vezethet, különösen nagy modellek betanításakor.
* **GPU-memóriahasználat**: A betanítás során felhasznált GPU-memória mennyisége számos tényezőtől függ, többek között a minibatch méretétől.
* **A minibatch méretének minimalizálása**: Ha GPU-memóriával kapcsolatos problémába ütközöl, lehetséges megoldásként próbáld csökkenteni a kódban a minibatch méretét.
* **A TensorFlow GPU-memóriájának felszabadítása**: A TensorFlow régebbi verziói előfordulhat, hogy nem szabadítják fel megfelelően a GPU-memóriát, ha egyetlen Python-kernelben több modellt tanítunk be. A GPU-memória használatának hatékony kezelése érdekében beállíthatod a TensorFlow-t úgy, hogy csak szükség esetén foglaljon GPU-memóriát.
* **Kód beillesztése**: Ha azt szeretnéd, hogy a TensorFlow csak szükség esetén növelje a GPU-memória lefoglalását, illeszd be az alábbi kódot a notebookjaidba:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Ha klasszikus ML-szemléletből szeretnél tanulni az NLP-ről, látogass el [erre a tananyagsorozatra](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Ebben a szakaszban
Ebben a szakaszban a következőkről tanulunk:

* [A szöveg tenzorként való reprezentálása](13-TextRep/README.md)
* [Szóbeágyazások](14-Embeddings/README.md)
* [Nyelvi modellezés](15-LanguageModeling/README.md)
* [Rekurrens neurális hálózatok](16-RNN/README.md)
* [Generatív hálózatok](17-GenerativeNetworks/README.md)
* [Transzformerek](18-Transformers/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->