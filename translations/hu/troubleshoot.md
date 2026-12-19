# AI-For-Beginners hibaelhárítási útmutató

Ez az útmutató segít megoldani az [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) repository használata vagy az ahhoz való hozzájárulás során felmerülő gyakori problémákat. Minden probléma hátteret, tüneteket, magyarázatokat és lépésenkénti megoldásokat tartalmaz.

---

## Tartalomjegyzék

- [Általános problémák](#general-issues)
- [Telepítési problémák](#installation-issues)
- [Konfigurációs problémák](#configuration-issues)
- [Jegyzetfüzetek futtatása](#running-notebooks)
- [Teljesítményproblémák](#performance-problems)
- [A tankönyv webhelyével kapcsolatos problémák](#textbook-website-problems)
- [Közreműködéssel kapcsolatos problémák](#contributing-issues)
- [GYIK](#faq)
- [Segítségkérés](#getting-help)

---

## Általános problémák

### 1. A repository nem klónozható megfelelően

**Háttér:** A klónozással átmásolhatod a repository-t a gépedre.

**Tünetek:**
- Hiba: `fatal: repository not found`
- Hiba: `Permission denied (publickey)`

**Lehetséges okok:**
- Helytelen repository-URL
- Nincs megfelelő jogosultság
- Az SSH-kulcsok nincsenek konfigurálva

**Megoldások:**
1. **Ellenőrizd a repository URL-jét.**  
   Használd a HTTPS-URL-t:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Ha az SSH nem működik, válts HTTPS-re.**  
   Ha ezt látod: `Permission denied (publickey)`, akkor az SSH helyett használd a fenti HTTPS-hivatkozást.
3. **SSH-kulcsok konfigurálása (nem kötelező).**  
   Ha SSH-t szeretnél használni, kövesd [a GitHub SSH-útmutatóját](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Telepítési problémák

### 2. Problémák a Python-környezettel

**Háttér:** A repository Pythonra és különféle könyvtárakra támaszkodik.

**Tünetek:**
- Hiba: `ModuleNotFoundError: No module named '<package>'`
- Importálási hibák szkriptek vagy jegyzetfüzetek futtatásakor

**Lehetséges okok:**
- A függőségek nincsenek telepítve
- Nem megfelelő Python-verzió

**Megoldások:**
1. **Virtuális környezet létrehozása.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Függőségek telepítése.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Python-verzió ellenőrzése.**  
   Használj Python 3.11-et vagy 3.12-t. A Keras 3.15 és a Transformers 5.27 használatához Python 3.11 vagy újabb verzió szükséges. A kurzus NumPy 1.26, SciPy 1.13 és pandas 2.2.2 verzióra rögzített függőségeihez nem érhetők el előre elkészített csomagok Python 3.13 vagy újabb verzióhoz, annak ellenére, hogy az újabb TensorFlow-kiadások támogatják ezeket.
   ```bash
   python --version
   ```

### 3. A Jupyter nincs telepítve

**Háttér:** A jegyzetfüzetek a tananyag központi részét képezik.

**Tünetek:**
- Hiba: `jupyter: command not found`
- A jegyzetfüzetek nem indulnak el

**Lehetséges okok:**
- A Jupyter nincs telepítve

**Megoldások:**
1. **A Jupyter Notebook telepítése.**  
   ```bash
   pip install notebook
   ```
   vagy Anaconda használata esetén:
   ```bash
   conda install notebook
   ```
2. **A Jupyter Notebook indítása.**  
   ```bash
   jupyter notebook
   ```

### 4. Függőségek verzióütközései

**Háttér:** A projektek működése meghiúsulhat, ha a csomagverziók nem kompatibilisek.

**Tünetek:**
- Nem kompatibilis verziókra vonatkozó hibák vagy figyelmeztetések

**Lehetséges okok:**
- Elavult vagy ütköző Python-csomagok

**Megoldások:**
1. **Telepítés tiszta környezetbe.**  
   Töröld a régi venv/conda-környezetet, majd hozz létre egy újat.
2. **Pontos verziók használata.**  
   Mindig futtasd ezt:
   ```bash
   pip install -r requirements.txt
   ```
   Ha ez nem sikerül, telepítsd kézzel a hiányzó csomagokat a README-ben leírtak szerint.
3. **`No module named 'importlib_resources'` amikor egy jegyzetfüzet meghívja `tfds.load`.**
   `tensorflow-datasets` ezt a csomagot importálja, de csak Python 3.9 alatti verziókhoz adja meg. A frissített kurzus és az NLP TensorFlow-követelményei egyaránt felsorolják. Telepítsd újra ezeket a követelményeket, vagy futtasd ezt:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` amikor importálod `tensorflow_datasets`.**
   A régebbi kurzuskörnyezetek TensorFlow 2.17-et használtak, amely a protobuf verzióját 5 alatt tartotta, és ütközött az újabb TensorFlow Datasets metaadataival. Hozz létre egy új környezetet a frissített `requirements.txt`használatával, ahelyett, hogy csak a protobufot frissítenéd. A TensorFlow most 2.21-es verzión marad, hogy megfeleljen a Binder `tensorflow-text==2.21.1`elvárásainak; a különálló NLP-követelmények is `tf-keras` verzión tartják. Ezek egyikét se frissítsd önállóan 2.22-re.
5. **`ValueError: NoneType copy mode not allowed` Keras-modell mentésekor.**
   A Keras 3.16 átadja a `copy=None` NumPy-nak a súlyok mentésekor, a kurzus NumPy 1.26 verziója azonban nem támogatja ezt az argumentumértéket. A követelmények a Keras 3.15-öt rögzítik, amely NumPy 1.26-tal is menti és visszatölti a modelleket. Telepítsd újra a frissített követelményeket ahelyett, hogy egy meglévő kurzuskörnyezetben módosítanád a NumPy verzióját.

---

## Konfigurációs problémák

### 5. A környezeti változók nincsenek beállítva

**Háttér:** Egyes modulok kulcsokat, tokeneket vagy konfigurációs beállításokat igényelhetnek.

**Tünetek:**
- Hiba: `KeyError` vagy figyelmeztetés hiányzó konfiguráció miatt

**Lehetséges okok:**
- A szükséges környezeti változók nincsenek beállítva

**Megoldások:**
1. **Ellenőrizd, hogy vannak-e `.env.example` vagy hasonló fájlok.**
2. **Hozz létre egy `.env` fájlt, és add meg benne a szükséges értékeket.**
3. **A környezeti változók beállítása után indítsd újra a terminált vagy az IDE-t.**

---

## Jegyzetfüzetek futtatása

### 6. A jegyzetfüzet nem nyílik meg vagy nem fut

**Háttér:** A Jupyter-jegyzetfüzetek megfelelő beállítást igényelnek.

**Tünetek:**
- A jegyzetfüzet nem indul el
- A böngésző nem nyílik meg automatikusan

**Lehetséges okok:**
- A Jupyter nincs telepítve
- Böngésző-konfigurációs problémák

**Megoldások:**
1. **Telepítsd a Jupytert (lásd fent a Telepítési problémák részt).**
2. **Nyisd meg kézzel a jegyzetfüzeteket.**
   - Másold ki az URL-t a terminálból (például: `http://localhost:8888/?token=...`) majd illeszd be a böngészőbe.

### 7. A kernel összeomlik vagy lefagy

**Háttér:** A jegyzetfüzetek kerneljei erőforráskorlátok vagy kódhibák miatt összeomolhatnak.

**Tünetek:**
- A kernel leáll vagy ismételten újraindul
- Memóriahiányra utaló hibák

**Lehetséges okok:**
- Nagy adathalmazok
- Nem kompatibilis kód vagy csomagok

**Megoldások:**
1. **Indítsd újra a kernelt.**  
   Használd a Jupyter „Kernel újraindítása” gombját.
2. **Ellenőrizd a memóriahasználatot.**  
   Zárd be a nem használt alkalmazásokat.
3. **Futtasd a jegyzetfüzeteket felhőplatformokon.**  
   Használd a [Google Colab](https://colab.research.google.com/) vagy az [Azure Machine Learning-jegyzetfüzeteket](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Teljesítményproblémák

### 8. A jegyzetfüzetek lassan futnak

**Háttér:** Egyes AI-feladatok jelentős memóriát és CPU-kapacitást igényelnek.

**Tünetek:**
- Lassú végrehajtás
- Hangosan működő laptopventilátor

**Lehetséges okok:**
- Nagy adathalmazok vagy modellek
- Korlátozott rendszererőforrások

**Megoldások:**
1. **Használj felhőplatformot.**
   - Töltsd fel a jegyzetfüzetet a Colabba, vagy futtasd az Azure Machine Learning-jegyzetfüzetekben.
2. **Csökkentsd az adathalmaz méretét.**
   - Gyakorláshoz használj mintaadatokat.
3. **Zárd be a szükségtelen programokat.**
   - Szabadíts fel rendszermemóriát.

### 9. Úgy tűnik, hogy egy TensorFlow-jegyzetfüzet elakadt egy konvolúciónál

**Háttér:** A TensorFlow az Intel oneDNN könyvtárát is használhatja bizonyos CPU-műveletek felgyorsítására. Ez alapértelmezés szerint be van kapcsolva, és a TensorFlow indításkor kiír egy sort, amely ezzel kezdődik: `oneDNN custom operations are on` induláskor.

**Tünetek:**
- Egy konvolúciós hálózatot CPU-n futtató cella – például a transzferes tanulás leckéjében szereplő `AdversarialCat_TF` jegyzetfüzet VGG16-modelljének első előrejelzése – hosszú percekig fut, miközben egy vagy két CPU-mag leterhelt
- Ugyanez a cella egy másik számítógépen másodpercek alatt lefut

**Lehetséges okok:**
- Azon az egy Windows rendszerű számítógépen, ahol ezt megmértük, a TensorFlow 2.22.0 alapértelmezett beállítással 281 másodperc alatt végezte el a VGG16 első előrejelzését, kikapcsolt oneDNN-nel pedig 0,5 másodperc alatt. Nem tudjuk, mely processzorokat és TensorFlow-verziókat érint a probléma, ezért ezt érdemes kipróbálni, de ne tekintsd általános szabálynak.
- Lassú első importálás vagy még letöltés alatt álló modell. Ez más probléma: először várd meg a letöltés befejezését.

**Megoldások:**
1. **Állítsd le a jegyzetfüzetet, és indítsd újra a kernelt.**
2. **Kapcsold ki a oneDNN-t a TensorFlow importálása előtt.** Helyezd ezeket a sorokat az első cellába, az első `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   elé. Ha ebben a kernelben már importáltad a TensorFlow-t, először indítsd újra a kernelt, mert a beállítás csak egyszer olvasódik be.
3. **Ne változtass rajta, ha a jegyzetfüzeteid normál sebességgel futnak.** A két beállítás eltérő sorrendben hajtja végre a számításokat, ezért a megjelenő értékek kissé különbözhetnek.

---

## A tankönyv webhelyével kapcsolatos problémák

### 10. Egy fejezet nem töltődik be

**Háttér:** Az online tankönyv leckéket és fejezeteket jelenít meg.

**Tünetek:**
- Egy fejezet (például: Transformers/BERT) hiányzik vagy nem nyílik meg

**Ismert probléma:**  
- [Probléma #303](https://github.com/microsoft/AI-For-Beginners/issues/303): „A tankönyv webhelyén nem nyitható meg a 18. Transformers. BERT.” Fájlnévhiba okozza: (`READMEtransformers.md` helyett `README.md`).

**Megoldások:**
1. **Ellenőrizd, nem történt-e fájlátnevezési hiba.**  
   Ha közreműködő vagy, ügyelj rá, hogy a fejezetfájlok neve `README.md`.
2. **Jelentsd a hiányzó fájlokat.**  
   Nyiss GitHub-issue-t a fejezet nevével és a hiba részleteivel.

---

## Közreműködéssel kapcsolatos problémák

### 11. A PR-t nem fogadták el, vagy a buildelés hibát jelez

**Háttér:** A közreműködéseknek át kell menniük a teszteken, és követniük kell az irányelveket.

**Tünetek:**
- Elutasított pull request
- CI/CD-folyamathibák

**Lehetséges okok:**
- Sikertelen tesztek
- A kódolási szabályok figyelmen kívül hagyása

**Megoldások:**
1. **Olvasd el a közreműködési irányelveket.**
   - Kövesd a repository [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Futtasd helyben a teszteket, mielőtt feltöltöd a módosításokat.**
3. **Ellenőrizd a lintelési szabályokat és a formázási követelményeket.**

---

## GYIK

### Hol találok segítséget az egyes modulokhoz?
- Minden modulnak általában saját README-je van. A beállítással és használattal kapcsolatos tippekért kezdd ott.

### Hogyan jelenthetek hibát vagy kérhetek új funkciót?
- [Nyiss GitHub-issue-t](https://github.com/microsoft/AI-For-Beginners/issues/new) egyértelmű leírással és a reprodukálás lépéseivel.

### Kérhetek segítséget, ha a problémám nem szerepel a listán?
- Igen! Először keress rá a meglévő issue-k között, és ha nem találod a problémádat, hozz létre egy újat.

---

## Segítségkérés

- **Ellenőrizd az issue-kat:** [GitHub-issue-k](https://github.com/microsoft/AI-For-Beginners/issues)
- **Tegyél fel kérdéseket:** Használd a GitHub Discussions felületét, vagy nyiss egy issue-t.
- **Közösség:** A csevegési lehetőségekért nézd meg a repository hivatkozásait/és a fórumlehetőségeket.

---

_Utoljára frissítve: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->