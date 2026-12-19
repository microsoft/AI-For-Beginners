# Embeddingek összehasonlítása helyi modellel

Üdvözlünk! Ez a választható kiegészítő ehhez kapcsolódik: [14. lecke: Embeddingek](../../5-NLP/14-Embeddings/README.md). Lehetőséget ad arra, hogy kipróbálj egy **embeddingmodellt** (olyan modellt, amely egy mondatot számok listájává alakít) a saját számítógépeden, a Foundry Local használatával. A szükséges lépésekhez nem kell fiók, kulcs vagy fizetés, és modell sem töltődik le, amíg nem hagyod jóvá.

Két módszert fogsz összehasonlítani annak mérésére, hogy mennyire hasonlít egymásra két mondat. Az első egy egyszerű **szózsák** , amely csak a közös szavakat számolja. A második egy valódi embeddingmodell. Mindkettőt ugyanazon a 20 kitalált, tanfolyami támogatással kapcsolatos kérdésen értékeljük, hogy saját magad lásd, hol vall kudarcot az egyes módszerek.

A többi lecke egyike sem függ ettől, így most átugorhatod, és bármikor visszatérhetsz hozzá.

## Amit megtanulsz

* Hogyan alakíts át szöveget vektorokká egy helyi embeddingmodellel, és hogyan néz ki egy 1024 számból álló vektor
* Hogyan mérd két szöveg hasonlóságát **koszinusz-hasonlósággal**
* Hogyan készíts néhány sor Python-kóddal szózsák-alapértéket, amelyhez az embeddingmodellt hasonlíthatod
* Hogyan értékelj egy módszert a **legközelebbi szomszéd, egyet kihagyva**, módszerrel, és miért van szüksége a pontszámnak *nevezőre* („20-ból 15”, nem puszta százalék)
* Hogyan olvass el kézzel egy hibás választ, és döntsd el, ki hibázott: a módszer, a címke vagy az adat

## Néhány szó

| Szó | Mit jelent itt |
|---|---|
| embedding | egy modell által előállított számlista, amely egy szöveg jelentését képviseli |
| vektor | tetszőleges számlista; itt az embeddinghez 1024 szám, a szózsákhoz pedig 232 szó előfordulásszáma |
| koszinusz-hasonlóság | -1 és 1 közötti szám, amely azt mutatja, mennyire mutat két vektor azonos irányba; a nagyobb érték nagyobb hasonlóságot jelent |
| szózsák | annak megszámolása, hogy az egyes szavak milyen gyakran fordulnak elő, a sorrend figyelmen kívül hagyásával |
| legközelebbi szomszéd | a leginkább hasonló *másik* elem |
| egyet kihagyva | minden kérdést a másik 19-cel hasonlítunk össze, önmagával soha |
| arany címke | az a válasz, amelyet helyesnek ítéltünk, mielőtt bármelyik módszer látta volna a kérdést |
| nevező | az az összesített érték, amelyből egy pontszámot számítunk: a „20-ból 15” esetében a nevező 20 |
| alias | egy modell rövid neve a Foundry Local katalógusában |

## Mielőtt elkezded

| Amire szükséged lesz | Részletek |
|---|---|
| Python | 3.11–3.14; ezt a tartományt adja meg a rögzített SDK |
| Lemezterület | körülbelül 300 MB a Python-csomagoknak, plusz 495 MB a modell letöltéséhez (a mi futtatásunk során 511 MB lemezterületet használt) |
| Memória | a szkript a futtatásunk során a csúcsponton körülbelül 1,6 GB-ot használt (1556 MB) |
| Idő | szánj rá néhány percet. A futtatásaink során a 36 mondat CPU-n történő embeddingelése 32–53 másodpercig tartott, a teljes szkript pedig 37–58 másodpercig, ha a modell már le volt töltve |
| Fiók, kulcs vagy fizetés | egyik sem |
| Tesztelve ezen: | Windows 11 x64-es laptop, a modell CPU-n futott (lásd: Platformkülönbségek) |

Ha még nem állítottad be a Pythont a tanfolyamhoz, kezdd ezzel: [A kód futtatása](../../0-course-setup/how-to-run.md).

## Telepítés

Nyiss terminált ebben a mappában (`lessons/X-Extras/X4-Embeddings`) és hozz létre egy **virtuális környezetet**, egy privát csomagmappát.

Windows rendszeren (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

macOS vagy Linux rendszeren (csak a Windows-parancsokat teszteltük):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` egy sort tartalmaz: `foundry-local-sdk==2.4.1; python_version < "3.15"`. A `==` szándékosan egyetlen verziót rögzít: ezt a verziót teszteltük, és a [X2. lecke](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) elmagyarázza, miért nem feltétlenül jobb automatikusan egy újabb verzió. Ezt a labort nem próbáltuk ki az SDK 2.5.0-s verziójával. A jelölő `python_version < "3.15"` megakadályozza, hogy a pip olyan Python-verzióra telepítsen, amelyet az SDK nem támogat, a szkript pedig ezután egyértelmű üzenettel leáll. A csomag neve `foundry-local-sdk`; egy `foundry-local` nevű csomag más dolog.

## Nézd meg, mielőtt letöltesz

A modellek nagy fájlok, ezért ez a labor soha nem tölti le őket a tudtod nélkül. Először nézd meg, mit kínál a katalógusod (ez semmit sem tölt le):

```powershell
python 01_compare_embeddings.py --list
```

*Példafuttatás: 2026-12-12, Windows 11 x64-es laptop, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

A kisebbet használd. A 8b modell több mint tízszer nagyobb, és nem futtattuk. Szándékosan nincs alapértelmezett alias: te választod ki a modellt.

Ezután futtasd a szkriptet az aliasszal. Ha a modell hiányzik, és nem hagytad jóvá a letöltést, kiírja a tudnivalókat, jelzi, hogy semmi sem töltődött le, majd 2-es kilépési kóddal leáll:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

A jóváhagyáshoz add meg a jelzőt. A letöltés egyszer történik meg:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Megjegyzés a tanfolyam modell-ellenőrzéséről

A tanfolyam rendelkezik egy [modell-előzetes ellenőrzéssel](../../../etc/model-preflight/README.md) amely még azelőtt ellenőrzi a modellt, hogy egy lecke használná. A `qwen3-embedding-0.6b` esetében elfogadta a katalógus adatait (CPU-változat, 495 MB, `apache-2.0`, nyilvános forrás)esetén, de az élő tesztjei csak csevegőmodellt vagy eszközhasználatra képes modellt tudnak tesztelni. Egy embeddingmodellt nem tudott tesztelni, és soha nem tölt le semmit. Ezért ennél a labornál maga a labor végzi az élő ellenőrzést: a szkript visszautasítja azokat a modelleket, amelyek feladata nem `embeddings` vagy amelyek licence nem `apache-2.0` vagy `mit`, és egyszer lefuttattuk a valódi modellel (lásd: Amit teszteltünk).

## 1. lépés: Először tippelj

Nyisd meg a `support_questions.json`fájlt. 20 kitalált kérdést tartalmaz, mindegyikhez egy arany címkével: `setup`, `notebook`, `concept`, `ethics` vagy `other`. Például a „Mi a különbség a túlillesztés és az alulillesztés között?” címkéje `concept`.

Mielőtt bármit futtatnál, írd le a tippedet: a 20 kérdésből hány esetben lesz az arany címkével *azonos* címkéjű legközelebbi szomszédja a szózsáknak, illetve az embeddingmodellnek? Ezután futtasd a labort, és hasonlítsd össze.

## 2. lépés: Futtasd le

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

A szkript öt dolgot végez el, ebben a sorrendben:

1. kiírja a modell adatait, és ellenőrzi azokat;
2. egyetlen kérésben embeddingeli a 20 kérdést és a 16 mondatot a `pairs.json` fájlból, majd kiírja az alakot és a futásidőt;
3. szózsákvektort készít ugyanazokhoz a szövegekhez (232 szavas szókészlettel);
4. minden kérdéshez megkeresi a leginkább hasonló *másik* kérdést mindkét módszerrel, és ellenőrzi az arany címkéket;
5. kiírja mindkét módszer pontszámát, a párok táblázatát és az átnézendő kérdéseket.

Hasznos beállítások: `--limit 10` csak az első 10 kérdést használja (a pontszám így 10-ből értendő), a `--results-json out.json` pedig elmenti a pontszámokat és az időadatokat, a vektorok nélkül.

*Példafuttatás (részlet), Windows 11 x64-es laptop, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Ugyanazon a számítógépen végzett négy futtatásban mindkét pontszám azonos volt (20-ból 7, illetve 20-ból 15); csak az idők változtak. Ez **egy** kis kísérlet: lásd a Korlátok őszintén című részt.

## 3. lépés: Azonos jelentés vagy azonos szavak?

`pairs.json` 8 kitalált mondatpárt tartalmaz. Négy pár jelentése azonos, de kevés közös szót tartalmaz (`same_meaning`), négy párban pedig vannak közös szavak, de a jelentésük eltér (`shared_words`). A szkript kiírja mindkét módszerrel az egyes párok koszinusz-hasonlóságát:

| Pár | Típus | Szózsák | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

A négy `same_meaning` pár esetében az embedding minden alkalommal magasabb értéket adott, mint a szózsák. A p05 és p06 esetében a szózsák adott magasabb értéket, pedig a jelentésük eltér. Nézd meg alaposan a p07 és p08 értékeit: az embedding 0,964-es értéket adott a p07-re, ami magas egy olyan párnál, amelyet úgy címkéztünk, hogy *nem* azonos jelentésű. Ezt az eredményt érdemes megvizsgálni, nem pedig elrejteni: nyisd meg a `pairs.json` fájlt, és döntsd el, hogy a pár, a címkénk vagy a modell hibázott-e. Azt is vedd figyelembe, hogy a különböző modellek koszinuszértékei eltérő skálán mozognak, ezért az egyik modell 0,6-os értéke nem ugyanazt jelenti, mint egy másik modell 0,6-os értéke.

## 4. lépés: Vizsgálj meg kézzel egy hibát

A futtatásunkban az embeddingmódszernek 5 hibája volt: q03↔q04, q06, q08 és q10. Például a q03 kérdésnek („Mi a különbség a túlillesztés és az alulillesztés között?”, arany címkéje `concept`) a q04 lett („Hogyan vezethet tisztességtelen eredményekhez, ha egy tanítóhalmazban egyes csoportok alulreprezentáltak?”, arany címkéje `ethics`) a legközelebbi szomszédja, 0,581-es koszinusszal, a q04 pedig visszafelé a q03-ra mutatott. Mindkét kérdés arról szól, hogyan tanul egy modell az adatokból, ezért az olvasó vitathatja a címkéket.

Válassz ki egy saját hibát, és tegyél fel három kérdést: vajon a *modell* tévedett, a *címke* vitatható, vagy az *adat* túl kevés ahhoz, hogy a módszer jobb szomszédot találjon? Mindegyikre írj egy mondatot. Ezek közül csak az első jelent modellhibát.

## A kimenet értelmezése

* **A pontszám egy nevezőhöz viszonyított darabszám.** A „20-ból 15” azt jelenti, hogy a 20 kérdés közül 15-nek volt azonos címkéjű legközelebbi szomszédja.
* **Minden `ERR` sor** a kérdést, annak legközelebbi szomszédját és a koszinuszértéket mutatja. Ellenőrizd a szomszéd arany címkéjét.
* **A szkript szándékosan figyelmeztetéssel zárul:** ez egy apró adathalmazon végzett egyetlen futtatás, és nem mutatja meg, melyik módszer jobb.

## Gyakorlatok

1. **Módosítsd a szókészletet.** A `embedding_tools.py`fájlban keresd meg a `tokenize` részt, és módosítsd úgy a kódot, hogy elhagyja a szavakat `the`, `a`, `is`, `how` és `i`. Futtasd le az offline teszteket, majd a labort. Változott a szózsák pontszáma? Add meg a nevezővel együtt.
2. **Írj egy új párt.** Adj hozzá egy kilencedik párt a `pairs.json` fájlhoz, amelyről azt várod, hogy a szózsák rosszul ítéli meg, az embedding viszont helyesen. Futtasd le a labort. Helyes volt a tipped?
3. **Rontsd el a címkét.** Másold át a `support_questions.json` fájlt egy új fájlba, módosíts egy szerinted vitatható arany címkét, majd futtasd a `--questions your-file.json`beállítással. Hogyan változott a pontszám, és mit árul ez el egy 20 tételes pontszámról?
4. **Használd a `--limit`.** Futtasd a `--limit 10`beállítással. Miért nem hasonlítható össze egy 10-ből számolt pontszám egy 20-ból számolt pontszámmal?
5. **Próbáld ki a másik modellt.** Ha van 5773 MB szabad lemezterületed, futtasd a `--list` modellt, majd a 8b aliast a `--consent-download`beállítással. Hasonlítsd össze a hibák *típusait* . Soha ne hasonlítsd össze az egyik modell vektorát egy másik modell vektorával.

## Korlátok őszintén

* **20 kérdés messze nem elegendő egy méréshez.** Egyetlen további helyes válasz, vagy annak hiánya, 5 százalékponttal módosítja a pontszámot. A kérdéseket és a címkéket ugyanazok a szerzők készítették.
* **Egy futtatásból nem derül ki, melyik módszer jobb.** Az eredmény erre a modellre, ezekre az adatokra és erre a számítógépre érvényes.
* **Az itt használt szózsák a lehető legegyszerűbb alapérték.** Egy jobb alapérték (például olyan, amely nagyobb súlyt ad a ritka szavaknak) jobb eredményt érhetne el, de ilyet nem teszteltünk.
* **A különböző modellek vektorai nem hasonlíthatók össze** egymással, mert a számok mást jelentenek.
* **Csak kitalált adatok.** Ne illessz be valódi tanulói üzeneteket vagy bizalmas információkat egy modellbe, hacsak nincs erre engedélyed. A promptok a számítógépeden maradnak, mert a szkript nem használ hálózati hívást a szöveg beágyazásához. A modell letöltéséhez hálózati kapcsolat szükséges, és az SDK a saját összetevői miatt továbbra is kapcsolatba léphet a hálózattal. Nem vizsgáltuk meg a hálózati forgalmat.
* **Ellenőrizd a licencet.** A labor csak olyan modelleket fogad el, amelyek metaadatai szerint a licenc `apache-2.0` vagy `mit`. A metaadat a kiadó állítása.

## Költségek és biztonság

| Tétel | Mire számíthatsz |
|---|---|
| Költség | nincs. Nincs fiók, kulcs vagy hosztolt szolgáltatás |
| Letöltés | egyszer, körülbelül 495 MB a `qwen3-embedding-0.6b` (a mi futtatásunkban körülbelül 511 MB a lemezen) |
| Memória | a mi futtatásunkban a csúcson körülbelül 1,6 GB |
| CPU-idő | 32–53 másodperc 36 mondat beágyazásához a négy futtatásunkban |
| A modell tárolási helye | a labor nevét viselő gyorsítótár-mappában: `.ai-for-beginners-x4` a felhasználói mappádban, ha nem adod meg a `--cache-dir` |
| Törlés | zárj be minden programot, amely használja, majd töröld a mappát. Windows rendszeren (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. macOS vagy Linux rendszeren: `rm -rf ~/.ai-for-beginners-x4`. Először ellenőrizd az elérési utat, mert a törlés nem vonható vissza |

## Hibaelhárítás

| Amit látsz | Miért történik | Teendő |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Vagy a pip ezt írja ki: `Ignoring foundry-local-sdk: markers ...` | A Python-verziód újabb, mint amit az SDK támogat | Hozz létre egy virtuális környezetet Python 3.11-gyel–3.14-gyel, majd telepítsd újra |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Hiányzik az SDK abból a környezetből, amelyben a szkript fut | Telepítsd a követelményeket abba a környezetbe |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | El van írva az alias, vagy nem szerepel a katalógusodban | Futtasd a `--list` parancsot, és másolj ki belőle egy aliast. Semmi sem töltődött le |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Ez a beleegyezési lépés, nem hiba | Fogadd el a `--consent-download` |
| `cached: False` annak ellenére, hogy már letöltötted a modellt | Az SDK egy másik mappában kereste | Add hozzá a `--cache-dir <folder with your downloaded models>` |
| A futtatás egy percig vagy tovább tart | A CPU-n történő beágyazás lassú, és egy leterhelt számítógép még lassabb | Várj, és zárd be azokat a programokat, amelyekre nincs szükséged |
| Az eredményeid eltérnek a példáktól | Más SDK-verzió, modellfájlok vagy hardver | Hasonlítsd össze a számokat *a nevezőikkel* és a hibák típusaival |

## Platformok közötti különbségek

A Foundry Local a Microsoft dokumentációja szerint támogatja a Windowst, a macOS-t (és az Apple chipeket) valamint a Linuxot. **Ezt a labort Windows 11 x64-es laptopon futtattuk, CPU-n lévő modellel.** macOS-en vagy Linuxon nem futtattuk, és GPU-s vagy NPU-s változatokat sem használtunk. A labor szándékosan a CPU-változatot kéri, hogy minden tanuló ugyanolyan típusú futtatást kapjon.

A Microsoft Learn „Szövegbeágyazások létrehozása a Foundry Local segítségével” című oldala egy újabbnak tűnő módszert mutat be egy beágyazás kiolvasására (egy `embedding.dimensions` tulajdonság). Ez a tulajdonság nem létezik a rögzített 2.4.1-es SDK-ban, ezért ez a labor maga dekódolja a nyers számokat itt: `01_compare_embeddings.py`. Ha újabb SDK-ra váltasz, futtasd újra az offline teszteket és a labort.

## Amit teszteltünk, és amit nem

| Mi | Hogyan | Állapot |
|---|---|---|
| Matematika, zsákmodell, legközelebbi szomszéd, pontozás, formázás, az SDK-adapter egy hamis SDK-val, a beleegyezési folyamat, a dokumentumok | Az offline tesztek, SDK és modell nélkül: `python -W error -m unittest discover -s tests`, Windows 11 x64-en | Lefuttatva: 70 teszt sikeres Python 3.11.18, 3.12.16, 3.13.14 és 3.14.10 verziókon |
| A valódi modell | A szkript, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: négy futtatás, az első a letöltéssel | Lefuttatva |
| `--list`, az ismeretlen alias és a beleegyezési ág (üres gyorsítótár-mappa, semmi sem töltődött le) | Python 3.13.14 | Lefuttatva |
| A 8b modell | | **Nem futtattuk** |
| macOS, Linux, GPU és NPU | | **Nem futtattuk** |
| SDK 2.5.0 | | **Nem futtattuk** |
| A README bash-parancsai | | **Nem futtattuk** |
| A kurzus előzetes ellenőrző próbái ezen a modellen | A katalógus ellenőrzései sikeresek voltak; az élő próbák nem alkalmazhatók egy beágyazási modellre (lásd a fenti megjegyzést) | Részben lefuttatva |

## Az offline tesztek futtatása

```powershell
python -W error -m unittest discover -s tests
```

Nincs szükségük SDK-ra vagy modellre, és egy másodpercnél rövidebb ideig tartanak.

## Hogyan tovább

Ha inkább egy hosztolt modellt szeretnél kipróbálni, nézd meg a [Microsoft Foundry kiegészítőt](../X3-Foundry/README.md). Ehhez az eljáráshoz Azure-előfizetés szükséges, és pénzbe kerülhet; ez a labor nem függ tőle. Ha egy kisebb csevegőmodellt szeretnél helyben futtatni, nézd meg a [Foundry Local kiegészítőt](../X2-FoundryLocal/README.md).

## A mappa fájljai

| Fájl | Mi ez |
|---|---|
| `README.md` | Ez a labor |
| `01_compare_embeddings.py` | A parancssori szkript és a Foundry Local-adapter |
| `embedding_tools.py` | A segédkód: koszinusz, zsákmodell, legközelebbi szomszéd, pontozás, formázás |
| `support_questions.json` | A 20 kitalált kérdés az elvárt címkéikkel (ugyanaz a fájl, mint az X2-ben) |
| `pairs.json` | A 8 kitalált mondatpár |
| `requirements.txt` | A rögzített SDK |
| `tests/test_tools.py` | A segédkód és az adatok offline tesztjei |
| `tests/test_lab.py` | A szkript offline tesztjei hamis SDK-val |
| `tests/test_docs.py` | Offline tesztek, amelyek gondoskodnak róla, hogy ez a README és a kód összhangban maradjon |

## Hivatkozások

* [Szövegbeágyazások létrehozása a Foundry Local segítségével](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Mi az a Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [A Foundry Local SDK referenciája](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [14. lecke: Beágyazások](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->