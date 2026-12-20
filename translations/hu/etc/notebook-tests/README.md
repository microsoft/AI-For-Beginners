# Reprodukálható notebook-végrehajtás

Ez a futtató segít a közreműködőknek megmutatni, hogy mely notebookcellák futottak le, megadva
a használt forrásrevíziót és Python-környezetet. A végrehajtott notebookok másolatait
és egy JSON-jelentést ment a forrásnotebookok felülírása nélkül.

A sikeres végrehajtás nem bizonyítja a modell minőségét. Tekintse át a tanulási
célokat, az értékelési módszert és a mért eredményeket, valamint a végrehajtási
jelentést is. A fordítási mappák mindig ki vannak zárva.

## Elkülönített környezet előkészítése

Használja az éppen áttekintett lecke által támogatott Python-verziót. A virtuális
környezet a csomagjait elkülöníti más leckéktől és a rendszer
Pythonjától. Először telepítse a lecke kompatibilis függőségeit, majd a futtató
eszközeit ebből a mappából.

Például PowerShellben, a tároló gyökeréből:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Telepítéshez használja a szervezete által jóváhagyott csomagforrást vagy útválasztó burkolóprogramot.
Ne tegyen belső csomagforrás-URL-eket vagy hitelesítő adatokat a requirements-fájlokba.
A futtató nem telepít csomagokat, és nem tölti le Önnek a PR kódját.

A futtató eszközei nem tartalmazzák a PyTorchot, a TensorFlow-t, az adatkészleteket vagy a modell súlyait.
Minden inkompatibilis függőségi halmazhoz használjon külön környezetet. Ne keverje
össze a TensorFlow- és PyTorch-leckék környezetét csak azért, hogy az összes tesztkészletet
egyetlen paranccsal futtassa.

## Teljes notebook futtatása

Először tekintse át a notebook kódját: a végrehajtás adatokat tölthet le, fájlokat hozhat létre
a lecke könyvtárában, és hozzáférhet a környezetéhez. A futtató nem homokozó.
Minden notebook új kernelt kap, amely ugyanazt a Python-futtatható fájlt használja, mint amely elindítja
a futtatót, függetlenül a notebook mentett kernelnevétől.

A forrásgyökér lehet ez a munkapéldány vagy az adott PR
pontos revíziójának külön munkapéldánya. Válasszon egy új, bizonyítékokat tároló könyvtárat **azon kívül** a munkapéldányon:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Használja `--notebook` többször több notebook futtatásához. Másik lehetőségként válasszon
egy előre meghatározott tesztkészletet:

| Tesztkészlet | Forráslefedettség | Kapcsolódó PR |
|---|---|---|
| `nlp` | Hét NLP PyTorch-notebook, köztük a GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning-bemutató | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim-beágyazások | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Ezek a tesztkészletek útvonalakat határoznak meg, nem jóváhagyott vagy egyesített implementációkat. Egy
kiválasztott munkapéldányból hiányzó notebook kifejezett hibát okoz, nem marad ki csendben.
Irányítsa `--root` a futtatót a megfelelő, áttekintett PR-munkapéldányra egy bővítés tesztelésekor.
Tartsa a futtató szkriptet ezen az ágon, és futtassa a különálló forráson:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` másodpercben megadott korlát **cellánként**, beleértve a tanítást/letöltési
cellákat. Hiba vagy időtúllépés esetén a parancs nem nulla kilépési kóddal áll le, és megőrzi a
részben végrehajtott notebookot. A meglévő bizonyítékkönyvtárakat soha nem írja felül.
Az olyan notebookcímkék, mint a `skip-execution` vagy a `raises-exception` nem rejtik el a hibákat.

## A próbaeredményeket őszintén kezelje

A próba-futtatás csak az első néhány nem üres kódcellát hajtja végre. Gyorsan feltárhat egy
importálási vagy beállítási hibát, de nem bizonyítja, hogy a tanítás,
az értékelés vagy a későbbi feladatok működnek.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

A jelentés szerint `smoke_passed`, nem pedig `passed`, még akkor sem, ha a notebook rövidebb
a próba korlátjánál. A teljes futtatás soha nem fogadja el a `--max-cells`értéket. Egyik mód sem
írja át észrevétlenül a modelleket, csökkenti az epochok számát vagy helyettesíti az elérhetetlen eszközöket.

## A bizonyítékok értelmezése

Olvassa el a `report.json` végrehajtott notebookokkal együtt itt: `notebooks/`.
A jelentések tartalmazzák a Git-revíziót és a módosított állapot jelzőjét, a forrás SHA-256 hash-eit, a Python
futtatható fájl/verzióját, a telepített csomagverziókat, a kért véletlenmag/eszköz, cella-
darabszámokat, eltelt időt, függőségek konzisztenciáját és végrehajtási hibákat.

A futtató végrehajtás előtt törli a mentett kimeneteket, megköveteli, hogy a `pip check` sikeres legyen,
alapértelmezés szerint CPU számára látható CUDA-beállításokat használ, és minden notebook előtt beállítja a Python, valamint a telepített
NumPy-/és PyTorch-csomagok véletlenmagját. A `--device auto` használatával megőrizheti a
környezet GPU-láthatóságát, a `--seed` használatával pedig módosíthatja a kezdeti véletlenmagot. A notebook
kódja felülírhatja ezeket a beállításokat; dokumentálja a viselkedését. Önmagukban a véletlenmagok nem
garantálják az azonos eredményeket különböző hardvereken, csomagverziókkal vagy adatkészletekkel.

A reprodukálhatóság érdekében használjon tiszta munkapéldányt, és őrizze meg a kompatibilis környezet
specifikációját a verzióleltár mellett. A módosított állapot jelzője figyelmeztetés arra, hogy
önmagában a commit nem teszi reprodukálhatóvá a forrást: őrizze meg az áttekintett javítást is.
A csomagleltárak a neveket/és verziókat tartalmazzák, nem privát regiszter-URL-eket.
A végrehajtott kimenetek és hibaüzenetek továbbra is tartalmazhatnak bizalmas információkat;
megosztás előtt ellenőrizze a műtermékeket.

Az áttekintett hozzájárulásokhoz végezze el az alábbi további ellenőrzéseket:

| Terület | A sikeres végrehajtáson túl ellenőrizendő bizonyítékok |
|---|---|
| NLP-függőségek | Támogatott Python-verzió, tiszta függőségfeloldás, ténylegesen használt modellek és az esetleg kihagyott előre betanított vektorok letöltése. A módosított vagy részleges futtatás nem változatlan, teljes futtatás. |
| DQN | Tanítási/és értékelési jutalmak, epizódok száma, véletlenmag és mért CPU-futásidő. A kivételek hiányából ne következtessen konvergenciára. |
| NER | Az érvénytelen/vagy árva BIO-címkék következetes kezelése az entitásdekóderben és az értékelésben; egy kis, konkrét példa, valamint visszatartott entitásszintű pontszámok. |
| Lightning | A tényleges tanítási, validációs és tesztciklus-hívások; a naplózó/ábrázolási kimenete. `trainer.fit(...)` nem hajtja végre a tesztciklust. |
| Gensim | Csak ismeretlen szavakat tartalmazó cikkek, üres kötegelés és minden összehasonlításhoz külön inicializált beágyazások. |

A futtató rögzíti, mi történt; nem hitelesíti automatikusan ezeket a
tudományos ellenőrzéseket, és nem nyilvánítja biztonságosnak a nem támogatott csomagkombinációkat.

## A futtató tesztelése

A futtató tesztjei ideiglenes Git-tárolókban generált apró notebookokat hajtanak végre.
További lecke-logikai tesztek a PyTorch
bemutató és a genetikus algoritmusokról szóló notebookok tényleges definícióit töltik be, szükség esetén könnyűsúlyú tenzorhelyettesítéseket használva.
Ezekhez a futtató függőségei szükségesek, de ML-csomagok, adatkészletek
vagy modellletöltések nem.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

A tesztek lefedik a forrás megőrzését, az értelmező/munkakönyvtárának kiválasztását,
az új kerneleket, a látható cellahibákat és időtúllépéseket, a hiányzó notebookokat, a kifejezett
próba-jelentést, a függőségi ütközéseket és a kizárt útvonalakat.
A leckeszintű ellenőrzések lefedik a paraméterek/gradiensfrissítéseit, az N-királynő-visszalépéses keresést és
a PyTorch szegmentáló modelljeinek kimenetét. Az utóbbi esetében beolvassák a
notebook forrását, és ellenőrzik, hogy a modellek nyers pontszámokat adnak vissza, ahogy azt a veszteségfüggvény és
a maszk küszöbértéke elvárja. Nem bizonyítják a tényleges PyTorch-végrehajtást vagy
a tanítás konvergenciáját.

Az NLP-segéd és az NER-regressziós tesztekhez ezenfelül szükséges a lecke
függőségeiből származó NumPy, de nem szükséges a PyTorch, a TensorFlow, az adatkészletek vagy a modellletöltések:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Ezek betöltik a tényleges segédfüggvényeket és a notebook előkészítő/értékelő
celláit. Könnyűsúlyú keretrendszer-helyettesítések ellenőrzik a mintasúllyal számított veszteségeket, az ismeretlen
tokeneket, a visszatartott mondatok felosztását és a kitöltési maszkokat; a teljes keretrendszer-végrehajtás
továbbra is külön validálási lépés marad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->