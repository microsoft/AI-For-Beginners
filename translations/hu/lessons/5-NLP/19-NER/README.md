# Entitásfelismerés

Eddig főként egy NLP-feladatra, az osztályozásra összpontosítottunk. Vannak azonban más NLP-feladatok is, amelyeket neurális hálózatokkal lehet elvégezni. Ezek egyike az **[Entitásfelismerés](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), amelynek során konkrét entitásokat ismerünk fel a szövegben, például helyeket, személyneveket, dátum- és időintervallumokat, kémiai képleteket és hasonlókat.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Példa a NER használatára

Tegyük fel, hogy az Amazon Alexához hasonló hangasszisztenshez hasonló természetes nyelvi chatbotot szeretnél fejleszteni. Az intelligens chatbotok úgy működnek, hogy *megértik* a felhasználó szándékát, a bemeneti mondat szövegosztályozásával. Az osztályozás eredménye az úgynevezett **szándék**, , amely meghatározza, hogy mit kell tennie a chatbotnak.

<img alt="Bot NER" src="../../../../../translated_images/hu/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> A kép a szerző munkája

A felhasználó azonban a kifejezés részeként néhány paramétert is megadhat. Például ha az időjárásról érdeklődik, megadhat egy helyet vagy dátumot. A botnak fel kell ismernie ezeket az entitásokat, és a művelet végrehajtása előtt ki kell töltenie a megfelelő paramétermezőket. Erre szolgál a NER.

> ✅ Egy másik példa [tudományos orvosi tanulmányok elemzése](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Az egyik legfontosabb feladat a konkrét orvosi kifejezések, például betegségek és gyógyászati anyagok keresése. Néhány betegség valószínűleg kinyerhető részsztring-kereséssel, az összetettebb entitások, például a kémiai vegyületek és a gyógyszernevek azonban bonyolultabb megközelítést igényelnek.

## NER mint tokenszintű osztályozás

A NER-modellek lényegében **tokenszintű osztályozó modellek**, , mert minden bemeneti tokenről el kell döntenünk, hogy egy entitáshoz tartozik-e, és ha igen, melyik entitásosztályhoz.

Tekintsük a következő tanulmánycímet:

**A háromhegyű billentyű visszaáramlása** és **a lítium-karbonát** **toxicitása** egy újszülöttnél.

Az entitások itt a következők:

* A háromhegyű billentyű visszaáramlása egy betegség (`DIS`)
* A lítium-karbonát egy kémiai anyag (`CHEM`)
* A toxicitás szintén betegség (`DIS`)

Figyeld meg, hogy egy entitás több tokenből is állhat. Ahogy ebben a példában is, különbséget kell tennünk két egymást követő entitás között. Ezért gyakori, hogy minden entitáshoz két osztályt használunk: az egyik az entitás első tokenjét jelöli (gyakran a `B-` előtagot használjuk a **k**ezdet jelölésére), a másik pedig az entitás folytatását jelöli (`I-`, az **b**első tokeneknél). Emellett az `O` osztályt használjuk az összes **e**gyéb token jelölésére. Az ilyen tokencímkézést [BIO-címkézésnek](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (vagy IOB-címkézésnek)nevezzük. Címkézés után a címünk így néz ki:

Token | Címke
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### BIO-címkék olvasása és írása

Az `B-` előtag teszi lehetővé, hogy megkülönböztessünk két egymás mellett álló, azonos típusú entitást, mivel az új `B-` címke mindig új entitást kezd. Nézzünk egy általános példát személy- (`PER`), szervezet- (`ORG`) és hely (`LOC`) entitásokkal:

Token | Címke | Megjegyzés
------|-----|--------
Angela | B-PER | itt kezdődik egy új személyentitás
Merkel | I-PER | ...és folytatódik
visited | O | nem része egyetlen entitásnak sem
the | O |
United | B-ORG | itt kezdődik egy új szervezet
Nations | I-ORG | ...és folytatódik
in | O |
New | B-LOC | itt kezdődik egy új hely
York | I-LOC | ...és folytatódik
. | O |

A címkéktől az entitásokig egyszerű ciklussal jutunk el: minden `B-X`kezdetén új entitást indítunk, minden azonos típusú `I-X` esetén bővítjük, majd lezárjuk `O` (vagy a következő entitás kezdetén). A modell önálló `I-X`címkét is adhat: olyan belső címkét, amely előtt nem szerepel azonos típusú entitás. A `seqeval`alapértelmezett kiértékeléséhez hasonlóan ezt egy új entitás kezdeteként kezeljük, akkor is, ha megváltozik az entitás típusa:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

A fenti táblázaton való alkalmazásakor ezt adja vissza: `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

A `["met", "Angela", "Merkel", "."]` címkékkel `O I-PER I-PER O`a dekóder ezt adja vissza: `[("PER", "Angela Merkel")]`címkékhez képest `O B-PER I-PER O`, `seqeval` az F1-érték 1,0: a visszaadott entitás megegyezik az értékelt entitással. Ha a `I-ORG` következik `I-PER`, akkor a személyentitás folytatása helyett szervezetet kezd.

A fent leírt sémát néha IOB2-nek nevezik. Találkozhatsz még az *IOB1-gyel* (, amelyben a `B-` csak két szomszédos, azonos típusú entitás elválasztására szolgál) és a *BIOES-szel* (, amely hozzáadja a `E-` jelölést **a**z entitás végéhez, valamint a `S-` jelölést az **e**gyetlen tokenből álló entitásokhoz). Az alapelvek ugyanazok; csak arra ügyelj, hogy a tanítás és a kiértékelés során következetesen ugyanazt a sémát használd.

Mivel egy-egy tokenhez és osztályhoz kölcsönösen egyértelmű megfeleltetést kell létrehoznunk, betaníthatunk egy jobbról szélső **sok-a-sokhoz** neurális hálózati modellt ezen az ábrán látható módon:

![A visszatérő neurális hálózatok gyakori felépítéseit bemutató kép.](../../../../../translated_images/hu/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *A kép forrása: [ez a blogbejegyzés](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) , szerzője [Andrej Karpathy](http://karpathy.github.io/). A NER tokenszintű osztályozó modelljei ezen az ábrán a jobb szélső hálózati architektúrának felelnek meg.*

## NER-modellek tanítása

Mivel a NER-modell lényegében tokenszintű osztályozó modell, ehhez a feladathoz használhatjuk a már ismert RNN-eket. Ebben az esetben a visszatérő hálózat minden blokkja egy címkeazonosítót ad vissza. A [TensorFlow-jegyzetfüzet](NER-TF.ipynb) bemutatja, hogyan tanítható LSTM tokenszintű osztályozásra.

### Előre betanított transzformermodell finomhangolása

Az LSTM-ek jó kiindulási alapot jelentenek, de a gyakorlatban a legtöbb modern NER-rendszer egy előre betanított transzformert, például a [BERT-et](https://wikipedia.org/wiki/BERT_(language_model)) (hangolja finomra (lásd az [előző leckéket](../18-Transformers/README.md))). Az előre betanított modell már sok mindent „tud” a nyelvről, ezért viszonylag kis méretű címkézett adathalmaz és mérsékelt mennyiségű tanítás is elegendő. A lépések a következők:

1. Végy egy előre betanított modellt, és illessz fölé egy kis osztályozóréteget **minden** token kimeneti vektorához (a [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) könyvtárban ez a `AutoModelForTokenClassification`). A kimeneti osztályok száma `2 * (number of entity types) + 1`: egy `B-` és minden entitástípushoz egy `I-` osztály, továbbá `O`.
2. Alakítsd át az adathalmazt BIO-címkékkel ellátott szavakká, majd tokenizáld az előre betanított modell tokenizálójával (erről bővebben a következő szakaszban).
3. Tanítsd a modellt a szokásos, minden tokenre kiszámított keresztentrópia-veszteséggel, alacsony tanulási rátát használva (körülbelül `2e-5` értékkel `5e-5`) néhány korszakon keresztül.
4. Értékeld ki a modellt entitásszintű metrikákkal (lásd alább) egy elkülönített adathalmazon, majd futtasd a saját mondataidon.

### Aldarab-tokenek és címkeigazítás

Van egy gyakorlati nehézség. A transzformermodellek nem teljes szavakkal, hanem **aldarab-tokenekkel**: dolgoznak: egy ritka szó több részre bomlik, és olyan speciális tokenek is bekerülnek a mondatba, mint a `[CLS]` és az `[SEP]` . Emiatt a tokenek száma már nem egyezik meg a szavak szintjén megadott címkék számával! Például egy általános célú BERT-tokenizáló a következő szót `Tricuspid` a `Tri`, `##cus` és `##pid` (elemekre bontja; a `##` előtag a szó folytatását jelöli), ezért el kell döntenünk, mit kezdjünk az adott szóhoz tartozó egyetlen `B-DIS` címkével.

A tokenizáló ebben is segít: meg tudja mondani, hogy az egyes tokenek melyik eredeti szóból származnak (`word_ids()` a Hugging Face tokenizálókban). A leggyakoribb megoldás a következő:

* a szó címkéjét az **első** aldarab-token kapja;
* az összes többi token pedig a `-100` speciális értéket kapja ((speciális tokenek és folytatódarabok)). Ez az az érték, amelyet a PyTorch keresztentrópia-vesztesége alapértelmezés szerint figyelmen kívül hagy, így ezek a pozíciók nem járulnak hozzá a tanítási veszteséghez, és a kiértékelésből is kimaradnak.

Token | Szó | Tanításhoz használt címke
------|------|------------------------
[CLS] | *(speciális)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(speciális)* | -100

Másik lehetőség, hogy a szó összes darabját címkével látjuk el, és a `B-DIS` értéket `I-DIS` értékre módosítjuk a folytatódaraboknál. Bármelyik megoldást választod, előrejelzéskor az első aldarab-token címkéjét tekintsd az egész szó címkéjének. A [példajegyzetfüzet](NER-PyTorch.ipynb) bemutatja, hogyan valósítható meg ez az igazítás a gyakorlatban.

## NER-modellek kiértékelése

Honnan tudhatjuk, hogy egy NER-modell jól működik-e? Első ötletként mérhetjük a **tokenszintű pontosságot**: , vagyis a helyes címkével ellátott tokenek arányát. Ez a szám sajnos nagyon félrevezető, mert a legtöbb szövegben a tokenek túlnyomó többsége `O` (a népszerű CoNLL-2003 adathalmazban ez az arány meghaladja a 80%-ot). Egy olyan „modell”, amely mindig `O` értéket ad ki, úgy érne el magas pontosságot, hogy egyetlen entitást sem találna meg!

Valójában az érdekel minket, hogy megtaláltuk-e a teljes **entitásokat**. Az **entitásszintű** kiértékelés során egy előre jelzett entitás csak akkor számít helyesnek, ha mindkét határa *és* a típusa is pontosan megegyezik egy valódi (aranystandard szerinti) entitáséval. Ezután megszámolhatjuk a következőket:

* **Valódi pozitívak (TP)**: az előre jelzett entitások, amelyek pontosan egyeznek egy aranystandard szerinti entitással;
* **Hamis pozitívak (FP)**: az előre jelzett entitások, amelyek egyetlen aranystandard szerinti entitással sem egyeznek;
* **Hamis negatívak (FN)**: azok az aranystandard szerinti entitások, amelyeket a modell nem talált meg.

Ezekből kiszámítjuk a **precizitást** = TP / (TP + FP) (azaz a megtalált entitások közül hány helyes), **visszahívást** = TP / (TP + FN) (azaz a valódi entitások közül hányat találtunk meg)valamint az **F1-értéket**, , amely a kettő harmonikus átlaga: 2 * precizitás * visszahívás / (precizitás + visszahívás).

Nézzük meg, hogyan működik ez egy rövid mondaton:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Aranystandard | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Előrejelzés | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

A modell a 9 tokenből 7-et talál el (78%-os tokenszintű pontosság). Az aranystandard szerinti entitások: `Barack Obama` (PER), `Honolulu` (LOC) és `Hawaii` (LOC). A modell ezeket találta meg: `Obama` (PER), `Honolulu` és `Hawaii`. Csak az utolsó kettő egyezik pontosan, tehát TP = 2, FP = 1 (`Obama`, hibás határ), FN = 1 (`Barack Obama`), a precizitás = visszahívás = F1 = 2/3 ≈ 0,67. A határ csekély pontatlansága is teljes hibának számít, ezért az entitásszintű pontszámok általában alacsonyabbak a tokenszintű pontosságnál – és sokkal őszintébb képet adnak.

Ezt nem kell saját kezűleg megvalósítanod: a [`seqeval`](https://github.com/chakki-works/seqeval) könyvtár BIO-címkék listáiból számítja ki az entitásszintű precizitást, visszahívást és F1-értéket, entitástípusonként és összesítve is:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Ha több entitástípusod van, a típusonkénti pontszámokat többféleképpen átlagolhatod (*a mikroátlag* az összes entitást együtt számolja; *a makroátlag* minden típusnak azonos súlyt ad). Melyik átlagot választanád, ha egy ritka entitástípus különösen fontos az alkalmazásod számára?

## ✍️ Példajegyzetfüzetek: NER

Folytasd a tanulást az alábbi jegyzetfüzetekkel:

* [NER TensorFlow-val](NER-TF.ipynb)
* [NER PyTorchszel és Transformersszel](NER-PyTorch.ipynb) – egy kis, előre betanított transzformer finomhangolása (DistilBERT) a CoNLL-2003 egy részhalmazán

A PyTorch-jegyzetfüzethez használj Python 3.11-et vagy 3.12-t, a TensorFlow-leckéktől elkülönített környezetben. Ebből a mappából hozz létre egy környezetet a következővel `python -m venv .venv` (ellenőrizd `python --version` először). Telepítsd a lecke csomagjait az operációs rendszerednek megfelelő paranccsal:

| Operációs rendszer | Telepítési parancs |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS vagy Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Nyisd meg a jegyzetfüzetet a VS Code-ban vagy a meglévő Jupyter-telepítésedben, és válaszd ki ennek a `.venv` környezetnek a kernelét. A jegyzetfüzet munkakönyvtára maradjon ez a leckemappa. Az első jegyzetfüzetcella ezt is futtatja `%pip install -r requirements.txt`; nincsenek rejtett, verziómegkötés nélküli telepítések. A kezdeti csomag-, adathalmaz- és modellletöltésekhez internetkapcsolat szükséges. Az alapértelmezett kísérlet 2 000 tanítómondatot használ 3 korszakon át, valamint 500-500 mondatot validálásra és tesztelésre.

Ez a lecke együtt rögzíti a NumPy 2 és a PyArrow verzióját, mert a jelenlegi PyArrow-wheel-ekhez NumPy 2 szükséges. Ne telepítsd ezt a csomagkészletet a kurzus Gensim-környezetére, amelyhez NumPy 1 kell.

**EXECUTED-FULL, 2026-12-12:** mind a 17 kódcellát lefuttattuk az alapértelmezett beállításokkal, Linux Docker-környezetben, CPU-n, Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 és PyArrow 26.0.1 használatával. A jegyzetfüzet futtatása 630,29 másodpercig tartott (körülbelül 10,5 percig), két számítási szállal és egy négy CPU-s konténerkorláttal. A validációs entitáspontosság/visszahívás/F1 értéke 0,860 volt/0.868/0,864; a teszt entitás-F1 értéke 0,829 volt. A validációs tokenpontosság 97,7% volt, szemben azzal a 83,6%-kal, amikor mindig ezt jósolta: `O`. Ezek egyetlen, rögzített véletlenmaggal végzett futás eredményei, nem garantált pontszámok vagy hardverteljesítmény-mérési eredmények. Az egyéni mondatos példa továbbra is tévesen osztályozta `Eiffel Tower` szervezetként.

A dekóder regressziós tesztjeinek futtatásához a tároló gyökérkönyvtárából használd ezt: `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** mind a négy teszt sikeres volt ugyanabban a környezetben; az ellenőrzés kiterjedt a lecke kódrészletére és a jegyzetfüzetre is, a következővel szemben: `seqeval`. A jegyzetfüzet futtatásának megismétléséhez, végrehajtott másolattal és JSON-jelentéssel, használd a [jegyzetfüzet-futtatót](../../../etc/notebook-tests/README.md); a futtatásához szükséges függőségek elkülönülnek a lecke követelményeitől. A natív Windows-, macOS- és GPU-s tanítás **NEM LETT LEFUTTATVA**: ezt az ellenőrzést kizárólag Linux Docker-környezetben, CPU-n végeztük. A TensorFlow-jegyzetfüzeten és az opcionális kihívásváltozatokon nem végeztünk módosítást, és nem futtattuk le őket újra.

**Nyílt súlyú modell ellenőrzése, 2026-12-12.** A modell és a tokenizer egyaránt betöltődik `distilbert/distilbert-base-cased` a következő verziónál `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, safetensors-súlyokkal. A [kiadó rögzített modellkártyája](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) és a [Transformers aktuális dokumentációja](https://huggingface.co/docs/transformers/model_doc/distilbert) ismerteti a tokenosztályozás támogatását. A kiadó nem adott meg elavulási vagy kivezetési dátumot, ezért az életciklus dátumai és a hat hónapos elérhetőség **NINCS ELLENŐRIZVE**. Ez egy helyi gyakorlat, nem pedig a hosztolt modell életciklusára vonatkozó jóváhagyás. Az adathalmaz verziója szintén rögzített `3a0c0677d3177b6122fceed3239dda7a5de6a514`; tekintsd át az [adathalmaz kártyáját és licencét](https://huggingface.co/datasets/tomaarsen/conll2003) más célú felhasználás előtt.

> **Az adathalmaz.** `NER-TF.ipynb` a Kaggle-ről származó [megjelölt, névelem-felismeréshez készült korpuszon tanít](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). A fájl `ner_dataset.csv` nem található meg ebben a tárolóban: töltsd le a Kaggle-ről, és futtatás előtt helyezd a jegyzetfüzet mellé.

## Következtetés

A NER-modell **tokenosztályozó modell**, vagyis tokenosztályozásra használható. Ez nagyon gyakori NLP-feladat, amelynek célja, hogy a szövegben felismerje a konkrét entitásokat, például helyeket, neveket, dátumokat és más hasonlókat.

## 🚀 Kihívás

Végezd el az alábbi feladatot: taníts egy névelem-felismerő modellt orvosi kifejezések felismerésére, majd próbáld ki egy másik adathalmazon.

## [Lecke utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Ismétlés és önálló tanulás

Olvasd el a blogbejegyzést [A rekurrens neurális hálózatok meglepő hatékonysága](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) és mélyítsd el a tudásodat a cikk További olvasnivalók szakaszának feldolgozásával.

## [Feladat](lab/README.md)

A lecke feladatában egy orvosi entitásfelismerő modellt kell tanítanod. Kezdheted egy LSTM-modell tanításával, ahogyan ez a lecke bemutatja, majd folytathatod a BERT transzformermodell használatával. Olvasd el [az útmutatót](lab/README.md) a részletekért.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->