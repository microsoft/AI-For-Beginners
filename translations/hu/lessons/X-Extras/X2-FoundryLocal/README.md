# Futtass egy kis nyelvi modellt a saját számítógépeden a Foundry Local segítségével

Üdvözlünk! Ez a választható kiegészítő megmutatja, hogyan futtathatsz egy **nyelvi modellt** (egy programot, amely szöveget olvas be és szöveget ír ki) teljes egészében **a saját számítógépeden**. Az ehhez szükséges lépésekhez nem kell fiók, kulcs vagy fizetés, és a modell csak akkor töltődik le, ha jóváhagyod.

Két egyszerű feladatot adsz a modellnek. Először 20 kitalált kurzustámogatási kérdést sorol be öt címkébe, te pedig **pontozod** a válaszait egyszerű Python-szabályokkal. Másodszor egy kérdésre úgy válaszol, hogy megkérdez egy apró, csak olvasásra használható keresőfüggvényt (egy **eszközt**) amely megmondja, melyik lecke foglalkozik egy témával. Egy nagyon kicsi modell rengeteg hibát vét, és ez a lecke lényege: megméred a hibákat, néhányat kézzel is átnézel, és eldöntöd, mennyire bízhatsz a modellben.

A többi lecke egyike sem épül erre, ezért most átugorhatod, és bármikor visszatérhetsz hozzá.

## Mit fogsz megtanulni?

* Mi az a Foundry Local, és hogyan futtathatsz modellt a Python SDK-val
* Hogyan tekintheted meg egy modell adatait (méret, licenc, eszköz) *mielőtt* jóváhagyod a letöltést
* Hogyan küldhetsz egy csevegőüzenetet, és olvashatod el a választ, a tokenek számát és az időzítést
* Hogyan pontozhatsz egy modellt 20 címkézett kérdés alapján, és miért kell a pontszám mellé a *nevező* („6 a 20-ból”, nem csupán egy százalék)
* Hogyan vizsgálhatsz meg kézzel egy hibás választ, és döntheted el, hogy modellhiba, vitatható címke vagy pontozási probléma okozta-e
* Hogyan hívhat meg biztonságosan egy eszközt a modell: ellenőrizd az argumentumokat, futtass egy csak olvasásra használható függvényt, majd küldd vissza az eredményt

## Mi az a Foundry Local?

**A Foundry Local** a Microsoft futtatókörnyezete, amellyel AI-modelleket futtathatsz a saját eszközödön. Python **SDK-t** (szoftverfejlesztői készletet: olyan csomagot, amely lehetővé teszi, hogy a kódod használja)katalógust kínál hétköznapi számítógépekre előkészített modellekkel, és automatikusan kihasználja a hardveredet, szükség esetén pedig a CPU-ra támaszkodik. Minden modell többféle *változatban*. Egy változat egy modell adott hardvertípusra készült összeállítása: például a processzorra (CPU-ra)a grafikus kártyára (GPU-ra) vagy a neurális feldolgozóegységre (NPU-ra). Ez a lecke mindig a CPU-változatot kéri, hogy minden tanuló ugyanazt a futtatási módot kapja.

Az SDK-val a modell **a saját Python-programodon belül**, fut, így nem kell külön szervert indítanod. A Foundry Local parancssori eszközzel is rendelkezik (amely még előzetes verzióban van) valamint egy opcionális helyi webszerverrel. Ez a lecke egyiket sem használja.

Privát marad? A Microsoft dokumentációja szerint a rendszer az eszközön dolgozza fel a promptokat és a válaszokat, a Foundry Local azonban továbbra is használhatja a hálózatot modellek és összetevők letöltéséhez, valamint opcionális diagnosztikához. Azure-előfizetésre nincs szükség. A helyi futtatás a számítógépeden tartja a szövegedet, de ettől a modell még nem lesz helyes vagy ártalmatlan, ezért mielőtt valódi adatokon használnád, olvasd el a Felelős használat című részt.

Néhány kifejezés, amelyet ez a lecke használ:

| Kifejezés | Mit jelent itt? |
|---|---|
| modell | a nagy számfájl, amely a szövegedből választ állít elő |
| álnév | a katalógusban szereplő modell rövid neve, például `qwen2.5-0.5b` (a `0.5b` nagyjából félmilliárd módosítható számot jelent; ez eltörpül a tárhelyszolgáltatások csevegőszolgáltatásai mögött álló modellek mérete mellett) |
| token | egy kis szövegrész, nagyjából egy rövid szó vagy egy szórész |
| helyes címke | az általunk helyesnek ítélt válasz *mielőtt* bármelyik modell látta volna a kérdést |
| nevező | az az összesített szám, amelyhez képest a pontszámot megadjuk: a „6 a 20-ból” esetében a nevező 20 |
| eszköz | egy hagyományos függvény, amelynek a modell *megkérheti* a kódodat a futtatására |

## Mielőtt elkezded

| Amire szükséged lesz | Részletek |
|---|---|
| Python | 3.11–3.14, ezt a tartományt adja meg a rögzített SDK-verzió. A leckét valódi modellel Python 3.13.14 alatt futtattuk, az egységteszteket pedig a tartomány minden verzióján lefuttattuk (lásd: [Mit teszteltünk, és mit nem](#what-we-tested-and-what-we-did-not)) |
| Lemezterület | körülbelül 300 MB a Python-csomagokhoz, plusz 822 MB a tesztelt modellhez, ha jóváhagyod a letöltését |
| Memória | a szkript futásaink során csúcsterhelésnél körülbelül 1,6 GB memóriát használt |
| Idő | szánj rá néhány percet. Futtatásaink során az SDK indulása 20–36 másodpercet vett igénybe, a teljes lecke pedig 97 másodpercig tartott (a leggyorsabb szkriptfuttatásunk) és 213 másodpercig (a notebook futtatása) egy leterhelt számítógépen |
| Fiók, kulcs vagy fizetés | egyik sem |
| Tesztelés helye | Windows 11-es, x64-es laptop, a modell CPU-n futott (lásd: Platformok közötti különbségek) |

Ha még nem állítottad be a Pythont a kurzushoz, kezdd ezzel: [A kód futtatása](../../0-course-setup/how-to-run.md).

## Telepítés

Nyiss egy terminált ebben a mappában (`lessons/X-Extras/X2-FoundryLocal`) és hozz létre egy **virtuális környezetet**. Ez egy külön csomagmappa, így ez a lecke nem módosítja a többi Python-környezetedet.

Windows rendszeren (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

macOS vagy Linux rendszeren (csak a Windows-parancsokat teszteltük):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` 3.11 és 3.14 közötti verziót kell kiírnia. Ha inkább a kurzus conda-környezetét használod, ott futtasd `python --version` mert ez az SDK régebbi vagy újabb verziókra nem települ. `pip install -r requirements.txt` ezután telepíti az SDK-t és a szükséges függőségeket; ez az egyetlen telepítési lépés. A Foundry Local parancssori eszközét nem kell telepítened.

A szkript futtatásához másra nincs szükség. A **notebook** új virtuális környezetből való futtatásához annak a környezetnek egy notebookkernelt is tartalmaznia kell: futtasd `pip install ipykernel` ott (mi a notebookot ezzel futtattuk: `ipykernel` 7.4.0), vagy használd a kurzus conda-környezetét, amelyben ez már benne van.

### Miért éppen az SDK-nak ezt a verzióját használjuk?

`requirements.txt` egyetlen sort tartalmaz: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** szándékosan egyetlen verziót rögzít. Az ellenőrzéseinken átment legújabb verziót választottuk, nem pedig a legújabb elérhetőt: 2026-12-11-én az általunk használt csomagindexen a 2.5.0 volt a legújabb. Egy apró, nem ehhez a mappához tartozó eszköztesztben (egy időjárási eszköz, majd egy második kérés, amely visszaküldi az eszköz eredményét)esetében a 2.4.1 felhasználta az eredményt a válaszában, a 2.5.0 viszont ugyanazt az eszközhívást hajtotta végre, majd így válaszolt: „Sajnálom, de ebben a kérésben nem tudok segíteni.” Ezt a tesztet 2026-12-11-én futtattuk le a 2.4.1-es és a 2.5.0-s verzión is. A 2.2.1-es, 2.3.0-s, 2.3.1-es és 2.4.0-s verzió korábbi tesztjei szintén helyes választ adtak, ezeket azonban nem ismételtük meg. A hagyományos csevegés a 2.5.0-s verzión működött. A tesztben egy nagyon kicsi modellt használtunk, ezért nem tudjuk megmondani, hogy ez érinti-e a nagyobb modelleket is, és ennek a leckének a saját szkriptjét sem futtattuk le a 2.5.0-s verzión. A 2.4.1-es verziót rögzítjük. Ha később újabb SDK-verziót szeretnél használni, futtasd le újra az egységteszteket és az eszköztesztet, mielőtt megbíznál benne.
* **`; python_version < "3.15"`** egy *jelölő*. Ez arra utasítja a pipet, hogy ezt a sort csak 3.15-nél régebbi Python-verziókon használja, mivel az SDK saját metaadatai szerint a Python 3.11–3.14-es verzióit támogatja. Python 3.15 alatt a pip ezt írja ki: `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` és nem telepít semmit, a szkript pedig egyértelmű üzenettel leáll (lásd: Hibaelhárítás).
* A csomag neve **`foundry-local-sdk`**. Az ilyen nevű csomag `foundry-local` (nélkül `-sdk`) nem ez az SDK, ezért ne telepítsd.

### Telepítés ellenőrzése (A rendszer nem tölt le modellt)

```powershell
python foundry_local_labeller.py --list
```

Ez elindítja a Foundry Localt, kiírja azokat a modelleket, amelyeket ez a lecke használhat, és nem tölt le egyet sem. Futtatásaink során az első indítás 20–36 másodpercig tartott. A lista szándékosan korlátozott: a modell licencének `apache-2.0` vagy `mit`értéket kell jeleznie, CPU-változattal kell rendelkeznie, és csevegésre vagy kódolásra alkalmas szöveges modellnek kell lennie.

*Példafuttatás: 2026-12-11, Windows 11-es x64-es laptop, Python 3.13.14, SDK 2.4.1 (részlet: a `--list` parancs valódi kimenetének három sora, a többi sor kihagyásával):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Minden sor az álnevet és a letöltési méretet mutatja, továbbá azt, hogy az SDK megtalálta-e a modellt abban a mappában, ahol kereste (`downloaded`)és hogy a katalógus szerint a modell támogatja-e az eszközhívásokat. Ez utóbbi a kiadó állítása, nem bizonyíték; ezért a lecke egy valódi oda-vissza menettel ellenőrzi ezt „A modell eszközt hív” című részben. Csak a `qwen2.5-0.5b`modellt teszteltük. A többi sor azért szerepel, hogy lásd, mit kínál a saját katalógusod.

Itt `downloaded=no` akkor is megjelent, amikor a modell már rajta volt a számítógépen, mert nem adtuk meg a szkriptnek, hogy hol vannak a modellek. A „Letöltés előtt nézd meg” és a Hibaelhárítás című rész elmagyarázza, miért.

## Letöltés előtt nézd meg

Egy modell nagy méretű fájl, ezért egy lecke soha nem töltheti le a tudtod nélkül. Ez a lecke soha nem is teszi. Ha hiányzik a modell, a szkript először kiírja az adatokat, majd leáll; csak akkor tölti le, ha hozzáadod `--consent-download` (a notebookban, ha módosítod a `I_CONSENT_TO_DOWNLOAD` értékre `True`).

| Helyzet | Mi történik? |
|---|---|
| A modell már a számítógépeden van | Nincs mit letölteni, a lecke pedig folytatódik |
| A modell hiányzik, és nem hagytad jóvá a letöltést | A szkript kiírja az adatokat, jelzi, hogy nem töltött le semmit, majd 2-es kilépési kóddal leáll |
| A modell hiányzik, és hozzáadtad `--consent-download` | A szkript letölti a modellt, minden 10 százaléknál kiír egy sort, majd folytatódik |

Az adatok között szerepel az álnév, a pontos változat, az eszköz, a letöltési méret, a licenc és a mappa, ahová a fájlok kerülnek. Íme, amit egy olyan számítógépen láttunk, ahol az SDK alapértelmezett modellmappája üres volt:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Példafuttatás: 2026-12-11, Windows 11-es x64-es laptop, Python 3.13.14, SDK 2.4.1, qwen2.5-0.5b álnév (valódi kimenet, 2-es kilépési kód, nem történt letöltés):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Jóváhagyás előtt olvasd el ezeket az adatokat. Ellenőrizd, hogy van-e elég lemezterületed, és megfelel-e neked a használt internetkapcsolat; olvasd el a modell licencét is. A feltüntetett licenc a kiadó állítása, ezért mielőtt bármit a modellre építenél, olvasd el a tényleges licencet. A jóváhagyáshoz:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Magát a letöltést nem futtattuk le, mert a modell már rajta volt a használt számítógépen, ezért nincs valódi letöltési kimenet, amit bemutathatnánk. A döntési logikát az egységtesztek fedik le, amelyek egy álmodellt használnak.

Ha korábban a Foundry Local parancssori eszközével töltöttél le modelleket, előfordulhat, hogy az SDK másik mappában keresi őket, mint amelyet az eszköz használt. A mi számítógépünkön valóban ez történt: az SDK ezt jelezte: `cached: False` amíg hozzá nem adtuk `--cache-dir <folder with your downloaded models>`. A parancssori eszköz `foundry cache location` megjeleníti a mappáját.

## ✍️ Példa: [Kérdések címkézése és eszközhívás a Foundry Local segítségével](X2-FoundryLocal.ipynb)

Nyisd meg a [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) jegyzetfüzetet, és futtasd celláról cellára. Válaszd ki a (Python-környezetet) amelyben futtattad a `pip install -r requirements.txt`fájlt. A jegyzetfüzet menet közben ismerteti az egyes lépéseket, és egy valódi futtatás kimenetét is elmentettük benne, így összehasonlíthatod az eredményeiddel. A rendszer csak akkor tölt le modellt, ha módosítod `I_CONSENT_TO_DOWNLOAD`.

Inkább terminált használnál? Futtasd ugyanazt a leckét szkriptként ebből a mappából:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Beállítás | Mire szolgál? |
|---|---|
| `--alias` | A használandó modell álneve. Kötelező megadni, és nincs alapértelmezett értéke. `qwen2.5-0.5b` az az álnév, amelyet *teszteltünk*, nem ajánlás |
| `--list` | Felsorolja a lecke által használható modelleket, majd leáll |
| `--cache-dir` | A letöltött modelleket tartalmazó mappa. Hagyd ki, ha az SDK alapértelmezett mappáját szeretnéd használni |
| `--consent-download` | Jóváhagyja a modell letöltését, ha az hiányzik |
| `--system-prompt-file` | A beépített helyett egy szövegfájlból származó saját rendszerszintű promptot használ |
| `--limit N` | Csak az első N kérdést használja. A pontszám nevezője ekkor N |
| `--skip-tool` | Kihagyja az eszközzel végzett oda-vissza menetet |
| `--results-json` | A nyers válaszokat, az időket és a pontszámot JSON-fájlba írja |
| `--questions` | Másik, címkékkel ellátott kérdésfájlt használ |

A szkript 0-val lép ki, ha végzett, 1-gyel, ha valami nem sikerült, és 2-vel, ha kihagyta (például egy olyan aliast, amely nincs a katalógusban, vagy egy le nem töltött modellt, amelyhez nem adtak engedélyt).

`qwen2.5-0.5b` egy régebbi modellcsalád nagyon kicsi modellje. Egy újabb kis modell talán jobban teljesítene, de más modellt nem teszteltünk, és minden új modellhez külön letöltési döntésre és ellenőrzésekre lenne szükség.

Az alábbi kimenetek a szkript és a jegyzetfüzet futtatásából származnak. Mindegyik valódi, és egyiket sem szerkesztettük, kivéve, ahol a blokk azt írja, hogy „részlet”.

> **Példafuttatás 2026-12-11-én, Windows 11 x64-es laptopon (Intel Core Ultra 9 285H, 63 GB memória; a modell a CPU-n futott; más programokkal megosztott és akkor éppen leterhelt gépen), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** A modell már rajta volt ezen a számítógépen, és mi rámutattunk `--cache-dir` A te időeredményeid eltérnek majd.

## Egyetlen chatbefejezés

Egy **chatbefejezés** egyetlen kérdésből és egyetlen válaszból áll. A szkript betölti a modellt a memóriába (9,2 másodperc a jegyzetfüzet futtatásakor) és arra kéri, hogy egy mondatban magyarázza el a perceptront; a válasz legfeljebb 80 token lehet, hogy egy lassú számítógépnek ne kelljen hosszú esszére várnia.

*Példafuttatás 2026-12-11-én, SDK 2.4.1, alias `qwen2.5-0.5b` (a szkript futtatása, részlet):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Amit érdemes megfigyelni:

* A válasz egy mondat közepén ér véget. `finish: length` arra utal, hogy a 80 tokenes korlát szakította félbe, nem pedig a modell. `finish: stop` azt jelentené, hogy a modell magától fejezte be.
* Azt kértük, hogy *egy* mondatot írjon, de többet kaptunk. A kis modellek gyakran figyelmen kívül hagyják a hosszra vonatkozó utasításokat.
* A gördülékeny szöveg nem feltétlenül helyes. A „bináris osztályozás” két osztályt jelent, a válasz mégis „két vagy több csoportról” beszél. A sima szöveg elrejthet egy hibát, ezért az óra további részében pontozzuk a válaszokat, ahelyett, hogy elhinnénk, amit olvasunk.
* A hőmérséklet 0, vagyis a modell mindig a következő token legvalószínűbb lehetőségét választja, ezért ugyanarra a kérdésre ugyanazt a választ kell adnia. Ez megismételhetővé teszi az eredményeket *megismételhetővé*. De ettől még nem lesznek helyesek.

## A kérdések címkézése és a válaszok pontozása

`support_questions.json` 20 darabot tartalmaz **kitalált** kérdést, amelyet egy tanuló feltehetne ezen a kurzuson; valódi tanulói adatot nem használtunk. Mindegyikhez tartozik egy helyes címke. Öt címke van (`setup`, `notebook`, `concept`, `ethics` és `other`) és címkénként négy kérdés. Az a program, amely mindig ugyanazt a *azonos* címkét tippelné meg, 20-ból 4 kérdésre adna helyes választ; átlagosan a véletlenszerű tippelés is ugyanezt érné el (minden ötödik). Ezt az eredményt kell felülmúlnia a modellnek ahhoz, hogy lássuk, csinál-e bármi hasznosat.

A **rendszerprompt** az az utasítás, amelyet a modell minden kérdés előtt elolvas. Ez az alapértelmezett prompt:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Minden kérdés úgy kerül a modellhez, hogy `Question: <the question>` utána ez következik `Label:`, egy új chatbeszélgetésben, így az egyik kérdés soha nem látja a másikat. Minden válasz legfeljebb 16 token lehet.

A modellek nem mindig egyetlen tiszta szóval válaszolnak, ezért az értékelő szigorú és egyszerű. `normalise_answer` eltávolítja a szóközöket a két végéről, kisbetűssé alakítja a választ, és megtartja annak **első betűsorozatát**. Így a `Setup.` és a `**Setup**` eredménye `setup`, a `I think this is about ethics` eredménye pedig `i`, ami nem címke. Az üres vagy az öt címke egyikének sem megfelelő válasz **érvénytelen**. Helytelen, de a 20 válasz összesítésében így is szerepel. Nem muszáj egyetértened ezzel a szabállyal. Ez egy olyan szabály, *amelyet* mi írtunk, és egy másik szabály más pontszámot adna.

`score_labels` összehasonlítja a normalizált válaszokat a helyes címkékkel. Visszaadja a helyes válaszok számát, az összes választ (a nevezőt), az érvénytelen válaszok számát és egy **zavartáblázatot**: soronként egyet minden helyes címkéhez, oszloponként egyet minden válaszhoz, így a helyes válaszok az átlóra kerülnek. Nem ír ki százalékot, mert 20 kérdés esetében a százalék pontosabbnak tűnik, mint amilyen valójában.

*Példafuttatás 2026-12-11-én, SDK 2.4.1, alias `qwen2.5-0.5b` (a szkript futtatása az alapértelmezett prompttal, részlet):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Így olvassuk az eredményt:

* A modell **20-ból 6** kérdésre válaszolt helyesen, szemben azzal, hogy egyetlen címke állandó tippelése 20-ból 4 helyes választ ad. Két kérdéssel jobb eredmény **nem** bizonyíték arra, hogy jó osztályozóról van szó, és mindössze 20 kérdés esetén egy-két válasz is megváltoztathatja az eredményt.
* A modell **soha nem** válaszolt `concept` vagy `other`szavakkal. Ehelyett `notebook` 8-szor, illetve `ethics` 7-szer válaszolt, vagyis a 20 válaszból 15-ben csak ezt a két szót használta.
* A 20 válaszból 3 **érvénytelen**: `activation`, `convolutions` volt, a `language` pedig a kérdésből átvett szavak, nem címkék.
* A válaszok rövidek (mind a 20 válasz összesen 37 generált tokenből állt), de az utasításokat és a kérdést minden hívásnál újra elküldi a rendszer. Ez adja a 2636 prompttokent.
* Az idők egy leterhelt, megosztott számítógépen születtek. Ugyanez a 20 kérdés 70,21 másodpercig tartott a szkript futtatásakor, a jegyzetfüzet futtatásakor pedig 84,74 másodpercig; utóbbi ugyanazt a 20 nyers választ adta.

### Egy promptmódosítás őszinte értékelése

Az első futtatás után kipróbáltunk **egyetlen** promptmódosítást: az utolsó sor `Reply with the label only: one lowercase word and nothing else.`helyére ez került `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Íme az összes futtatás, amelyet elvégeztünk:

| Futtatás (szkript vagy jegyzetfüzet) | Prompt | Helyes | Érvénytelen | 20 hívás ideje |
|---|---|---|---|---|
| Szkript | Alapértelmezett | 20-ból 6 | 20-ból 3 | 70,21 s |
| Jegyzetfüzet | Alapértelmezett | 20-ból 6 | 20-ból 3 | 84,74 s |
| Szkript | Módosított utolsó sor | 20-ból 7 | 20-ból 4 | 47,83 s |

* A módosított sor megváltoztatta **a 20 válaszból 15-öt** (normalizálás után csak 5 maradt ugyanaz), az eredmény mégis egy kérdéssel javult (20-ból 6-ról 7-re) és az érvénytelen válaszok száma 3-ról 4-re nőtt. Ha egy módosítás 20-ból egy kérdésnyit változtat a pontszámon, az nem előrelépés, hanem zaj.
* A modell vakfoltja eltolódott. Az alapértelmezett prompttal soha nem válaszolt `concept` vagy `other`szavakkal. A módosított sorral pedig soha nem válaszolt `setup` vagy `notebook`.
* A promptot *azután* módosítottuk, hogy elolvastuk a modell hibáit ugyanezen a 20 kérdésen, ezért a 20-ból 7-es eredmény **nem tisztességes becslés** arra nézve, hogyan teljesítene a módosított prompt új kérdéseken. A kérdéseknek és a promptnak ráadásul ugyanazok a szerzői. Mindezeket a számokat tantermi gyakorlatként, ne pedig összehasonlító tesztként kezeld.

## Egy hiba kézi áttekintése

Egy pontszám nem árulja el, *miért* volt hibás egy válasz, ezért a szkript a címkézés végén felsorolja az összes kérdést, amelyre a válasz nem volt helyes (a fenti futtatásban 20-ból 14-et), a nyers válasszal együtt. A te feladatod, hogy néhányat magad is elolvass. Íme egy lépésről lépésre áttekintett példa.

*Példafuttatás 2026-12-11-én, SDK 2.4.1, alias `qwen2.5-0.5b` (a szkript futtatása, részlet: a 14 bejegyzésből 2):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**A q17 részletes áttekintése**

1. **Olvasd el a kérdést.** Egy konkrét tananyaghoz tartozó jegyzetfüzetet és azon belül egy cellát nevez meg. A prompt szerint a `notebook` jelentése „egy konkrét tananyag-jegyzetfüzet futtatásával kapcsolatos probléma vagy kérdés”, ezért a helyes címke a prompt alapján adódik.
2. **Olvasd el a prompt többi meghatározását.** `setup` jelentése „szoftverek, környezetek, kernelek, hardverek vagy felhő-munkaterületek telepítése vagy konfigurálása”. A felsorolásban szerepelnek a *kernelek*, is, és az a kernel, amely képek betöltése közben újra és újra újraindul, memóriaproblémára utalhat, ami hardveres ügy. A prompt tehát mindkét irányba mutat.
3. **Mondd ki az ítéletet.** Ez **vitatható helyes címke** az egymással átfedő címkedefiníciók mellett. Nem egyértelmű modellhiba: egy másik olvasó észszerűen választhatná a `setup`.
4. **Döntsd el, mit tegyél.** Tartsd meg a helyes címkét a jelenlegi formájában. Ha a modell válaszának megismerése után módosítanánk egy címkét, az helytelen okból növelné a pontszámot. Ha módosítani szeretnél egy címkén vagy egy definíción, tedd meg *a futtatás* előtt, majd pontozd újra mind a 20 kérdést.

**Nem minden hiba ilyen.** Olvasd el a q03 kérdést: „Mi a különbség a túlillesztés és az alulillesztés között?”, amelyre a modell `ethics`választ adott. A kérdés semmilyen értelmezése nem teszi a `ethics` választ helyessé, így ez egyértelmű modellhiba. A hibák típus szerinti csoportosítása többet elárul, mint önmagában a pontszám. Ha pedig a q17 helyes címkéje `setup`lenne, az első futtatás eredménye 20-ból 7 lenne 6 helyett: egy vitatható címke egy teljes kérdésnyivel módosíthatja a pontszámot, ami jól mutatja, milyen keveset árulhat el 20 kérdés.

## Engedd, hogy a modell eszközt hívjon

Az **eszköz** (más néven *függvényhívás*) egy hagyományos Python-függvény, amelynek futtatását a modell kérheti a kódodtól. A modell maga soha nem futtat semmit: megadja az eszköz nevét és néhány argumentumot, **a kódod pedig eldönti,** hogy lefuttatja-e. Ebben a leckében az eszköz a `lookup_lesson(topic)`. Szándékosan kicsi és biztonságos: csak a `foundry_local_labeller.py`fájlba írt táblázatot olvassa, nem nyit meg fájlokat, nem használ hálózatot, és egy lecke címét és elérési útját adja vissza, vagy egy `error`.

A folyamat négy lépésből áll:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Soha ne bízz meg a modelltől érkező argumentumokban.** Szövegként érkeznek, a szöveg pedig lehet üres, túl hosszú, nem megfelelő típusú vagy akár nem is JSON. `run_tool_call` ellenőrzi az eszköz nevét és az argumentumokat *mielőtt* a keresés elindul: pontosan egy kulcs lehet, `topic`, amely 1–60 karakter hosszúságú karakterlánc. Ezeket a hívásokat mi találtuk ki; (nem a modell kimenetei):

*Példafuttatás 2026-12-11-én, SDK 2.4.1 (jegyzetfüzet-futtatás; ebben a blokkban nincs modell):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Most következik a valódi, modelllel végzett folyamat. Mi *kikényszerítjük* az első lépést a `ToolChoice.REQUIRED`segítségével, így a bemutató mindig eszközhívást jelenít meg.

*Példafuttatás 2026-12-11-én, SDK 2.4.1, alias `qwen2.5-0.5b` (szkriptfuttatás):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Amit érdemes megfigyelni:

* **A folyamat működött.** A modell ezt írta: `{"topic":"perceptron"}`, a kódunk ellenőrizte, lefuttatta a keresést, és visszaküldte az eredményt. Mivel kikényszerítettük az első lépést, ebből a futtatásból nem derül ki, hogy a modell magától is az eszköz használatát választotta volna. Ezt nem teszteltük.
* **Vesd össze a végső szöveget az eszköz eredményével.** Az első mondat megfelel a címnek `Perceptron` és a mappának `lessons/3-NeuralNetworks/03-Perceptron/` (a modell kihagyta a fájlnevet `README.md`). A második mondat **nem** az eszközből származott, amely csak egy címet és egy elérési utat adott vissza. A modell tette hozzá, és nem sokat mond. Egy eszköz eredménye alátámaszthatja a válasz egy részét anélkül, hogy az egészet alátámasztaná.
* **`True` az utolsó sorban gyenge ellenőrzést jelent.** Csak azt jelzi, hogy a válasz megemlíti a lecke mappáját vagy elérési útját. Azt nem jelzi, hogy a válasz minden állítását alátámasztja.

## Gyakorlatok

Minden gyakorlathoz csak a jegyzetfüzetre, a szkriptre és erre a mappára van szükség; további letöltés nem kell.

1. **Tekints át kézzel egy hibát.** Válassz ki egy kérdést a hibáid listájáról, amely *nem* a q17. Írd le a kérdést, a helyes címkét, a nyers választ és az ítéletedet: *modellhiba*, *vitatható helyes címke*, *túl szigorú értékelő* vagy *nem egyértelmű prompt*. Ha a „vitatható helyes címke” lehetőséget választod, írd le, melyik címkét adnád, és miért. Egy sablon:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Szárnyald túl az alaperedményt?** Hasonlítsd össze a modell pontszámát az „mindig ugyanazt az egy címkét tippeld” módszer 20-ból 4-es eredményével. Mindössze 20 kérdés esetén elég nagy a különbség ahhoz, hogy jelentsen valamit? Mit kellene még megtudnod?
3. **Módosítsd a promptot, majd ellenőrizd tisztességesen.** Másold a rendszerpromptot a saját szövegfájlodba, módosítsd a megfogalmazást, majd futtasd a szkriptet a következővel: `--system-prompt-file`. Jegyezd fel minden kipróbált megfogalmazást. Ha a 20 kérdés megtekintése közben finomhangolod a megfogalmazást, az új pontszám már nem lesz tisztességes becslés. Írj 5–10 **új** helyes címkével ellátott kérdést *mielőtt* lefuttatod őket, és mindkét pontszámot add meg a nevezőjükkel együtt.
4. **Taníts meg az eszköznek egy új szót.** Az eszköz még nem ismeri a „neuron” szót, ezért `lookup_lesson("neuron")` hibaüzenetet ad. A `foundry_local_labeller.py`fájlban add hozzá `"neuron"` a Perceptron bejegyzés kulcsszavaihoz a `LESSONS` táblázatban, hívd meg a `lookup_lesson("neuron")` függvényt, és ellenőrizd, hogy most már a Perceptron leckét adja-e vissza. Ezután futtasd az egységteszteket ebből a mappából: `python -m unittest discover -s tests`. Nincs szükségük SDK-ra vagy modellre. Végül írd át a kulcsszót `"Neuron"` nagy kezdőbetűsre, és futtasd újra a teszteket. Melyik teszt bukik el, és miért nem működik a keresés sem? (Tipp: a keresés kisbetűssé alakítja a témát az összehasonlítás előtt.)

## Felelős használat

* **Egy félmilliárd paraméteres modell nem jó osztályozó.** A fenti pontszám ezt támasztja alá. Ráadásul mindössze 20, a prompt szerzői által írt, kitalált kérdésen elért eredményről van szó, ezért kezeld tantermi gyakorlatként, ne viszonyítási alapként. Ne használj ilyen modellt valódi emberekkel kapcsolatos döntések meghozatalára, ideértve a valódi tanulók üzeneteit is.
* **Ellenőrizd, mit mond a modell, még az eszközhívás után is.** Az „Eszközhívás a modellel” című rész végső szövege olyan állítást tartalmaz, amelyet az eszköz soha nem adott vissza. Mielőtt megismételnéd, vesd össze a választ az eszköz eredményével.
* **Használj kitalált vagy az érintettek hozzájárulásával megadott adatokat.** Ne másold valódi tanulók üzeneteit, személyes adatait vagy bizalmas információt egy modellbe, hacsak nincs rá jogosultságod, és nem tudod, hová kerül a szöveg. A helyi futtatással a *modell* a számítógépeden marad. A lecke arra utasítja az SDK-t, hogy ne küldjön nem létfontosságú telemetriai adatokat, de nem vizsgáltuk a hálózati forgalmat, ezért nem ígérhetjük, hogy semmi nem hagyja el a számítógépedet. A modell letöltéséhez viszont szükség van hálózatra.
* **Állíts korlátokat az eszközöknek.** Ellenőrizd, mit küld a modell, csak a szükséges funkciókat tedd elérhetővé, hagyd az eszközöket csak olvasható módban, hacsak valaki nem hagyja jóvá a módosítást, és naplózd a végrehajtott műveleteket. `lookup_lesson` egy rögzített táblázatot olvas be, és semmi mást nem tesz.
* **Ellenőrizd a licencet.** A lecke csak olyan modelleket fogad el, amelyek metaadatai szerint a licencük `apache-2.0` vagy `mit`. A metaadat a kiadó állítása, ezért mielőtt bármire építenél egy modellre, olvasd el a licencét.
* **Mondd el, mit mértél.** Mindig add meg a pontszám nevezőjét, a modellt, az SDK verzióját és a promptot, továbbá jelezd, hogy módosítottad-e a promptot a hibák megtekintése után.

## Hibaelhárítás

Az alábbiak mind normálisak, amikor valami újat próbálsz ki, és egyik sem a te hibád.

| Amit látsz | Miért történik | Teendő |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Vagy a pip ezt írja ki: `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | A Python-verziód újabb az SDK által támogatott tartománynál | Hozz létre egy új virtuális környezetet Python 3.11–3.14-gyel, és telepítsd újra |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Az SDK hiányzik abból a környezetből, amelyben a kód fut. Jegyzetfüzet esetén ez a kernel környezete, nem a terminálé | Telepítsd a követelményeket abba a környezetbe, majd indítsd újra a kernelt |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Az alias el van írva, vagy a katalógusod nem tartalmazza | Futtasd a következőt: `--list` és másolj ki belőle egy aliast. Modell nem töltődött le |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Ez a hozzájárulás kérése, nem hiba | Fogadd el a következővel: `--consent-download`, vagy olvasd el a következő sort |
| `cached: False` vagy `downloaded=no`, de a modellt már letöltötted | Az SDK másik mappában kereste a modellt, mint amelyikben az található | Add hozzá a következőt: `--cache-dir <folder with your downloaded models>` (a jegyzetfüzetben, állítsd be a következőt: `CACHE_DIR`) |
| Megváltoztattad a `CACHE_DIR` beállítást a jegyzetfüzetben, de semmi sem változott | Az SDK már fut ebben a kernelben, és megtartja az első beállítását | Indítsd újra a kernelt, majd futtasd újra a cellákat az elejétől |
| Az első indítás lassú, vagy a teljes futtatás percekig tart | A futtatásaink során az SDK indulása 20–36 másodpercet vett igénybe, a leterhelt számítógép pedig lassabban működik | Várj, és zárd be a szükségtelen programokat. Futtatásaink során a szkript csúcspontján körülbelül 1,6 GB memóriát használt |
| A válasz félbeszakad a mondat közepén, és ezt jeleníti meg: `finish: length` | Elfogyott a tokenkeret | Növeld a `max_output_tokens`értékét, vagy fogadd el így, ahogy a címkézési lépés szándékosan teszi |
| A pontszámaid eltérnek az itt szereplő példáktól | Más SDK-verzió, modellfájlok, hardver vagy prompt eltérő válaszokat eredményez | Hasonlítsd össze a számokat *a nevezőikkel együtt*, és a hibák típusait vesd össze, ne a pontos pontszámot |
| Miután saját magad frissíted az SDK-t, az eszközlépés ezt válaszolja: „I'm sorry, but I can't assist with that request.” | Ezt tapasztaltuk az SDK 2.5.0-s verziójával egy kis eszközteszt során (lásd: „Miért pont az SDK ezen verziója?”) | Térj vissza a rögzített verzióhoz, vagy futtasd újra az eszközlépést és az egységteszteket, mielőtt megbízol az új verzióban |
| Az eszközlépés leáll, és a hibaüzenetben ez szerepel: `multi-call assistant turn` (a szkript ezt írja ki: `FAILED: FoundryLocalException: ...`) | A modell egyetlen válaszban két eszközhívást kért, de a `ask_with_tool` csak az első hívás eredményét küldi vissza, az SDK pedig minden híváshoz eredményt vár. A lecke három futtatása során ezt nem tapasztaltuk (két szkriptfuttatás és egy jegyzetfüzet-futtatás) | Hagyd ki a lépést a következővel: `--skip-tool`, vagy módosítsd a `ask_with_tool` beállítást úgy, hogy minden hívásra válaszoljon: egy `ToolResultItem` minden hívásazonosítóhoz, ugyanabban az utánkövető kérésben |

## Platformkülönbségek

A Microsoft dokumentációja szerint a Foundry Local Windows, macOS (Apple silicon) és Linux rendszeren támogatott. **Ezt a leckét Windows 11 x64-et futtató laptopon próbáltuk ki, CPU-n futó modellel.** A laptopban grafikus processzorok is vannak (GPU-k) és egy neurális feldolgozóegység (NPU), de ezeket nem használtuk. macOS-en vagy Linuxon nem próbáltuk ki, ezért nem tudjuk megmondani, hogy a rögzített SDK telepíthető-e ezeken a rendszereken, illetve szerepel-e a katalógusodban ugyanaz az alias és CPU-változat. Futtasd a következőt: `--list` hogy lásd, milyen lehetőségeket kínál a számítógéped. Ha egy alias hiányzik, a szkript egyértelmű üzenettel leáll, és semmit sem tölt le.

A lecke szándékosan a modell egy **CPU-változatát** kéri, hogy minden tanuló ugyanolyan típusú futtatást végezzen. A katalógus GPU- és NPU-változatokat is kínálhat. Ezeket nem teszteltük, és lehet, hogy gyorsabbak, vagy másképp viselkednek. A virtuális környezet létrehozására és aktiválására szolgáló parancsok eltérnek Windows, illetve macOS vagy Linux alatt (lásd: Telepítés), a letöltött modellek alapértelmezett mappája pedig a rendszertől függ, ezért add hozzá a következőt: `--cache-dir` ha a szkript nem találja a már letöltött modellt.

## Mit teszteltünk, és mit nem

| Mi | Hogyan | Állapot |
|---|---|---|
| Pontszámító, keresőeszköz, argumentumellenőrzések, válaszok normalizálása, hozzájárulási döntések | 62 egységteszt álmodellel, SDK és modell nélkül: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Lefuttatva |
| Ugyanaz a 62 egységteszt a tartomány többi verzióján | Ugyanaz a parancs Windows 11 x64-en, Python 3.11.18, 3.12.16, 3.14.10 és 3.15.2 verzióval, SDK nélküli környezetekben (a teszteknek nincs rá szükségük) | Lefuttatva |
| Az SDK telepítése Python 3.14-en | Új virtuális környezetben, Python 3.14.10-zel, a `pip install -r requirements.txt` telepítette a `foundry-local-sdk` 2.4.1-es verzióját és a `onnxruntime` 1.31.0-s verzióját, és mindkettő importálható volt. A 62 teszt ott is sikeres lett. Modell nem töltődött be | Lefuttatva (gyors) |
| Csevegésbefejezés, 20 kérdés címkézése és eszközök közötti oda-vissza kommunikáció valódi modellel | A szkript, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (két futtatás, az egyik módosított prompttal) | Lefuttatva |
| A jegyzetfüzet | Egyszer végrehajtva az elejétől a végéig, új kernelben, már a számítógépen lévő modellel | Lefuttatva |
| A hozzájárulási ág | A szkript olyan számítógépen, amelyen az SDK alapértelmezett mappájában nem volt modell | Lefuttatva |
| Kihagyott üzenetek | Nem létező alias (Python 3.13.14-gyel) és Python 3.15.2-vel (a pip próbaüzemével és a szkripttel, SDK nélkül) | Lefuttatva |
| Maga a letöltés | | **Nem futtattuk le** (a modell már a számítógépen volt) |
| A szkript valódi modellel Python 3.11-en, 3.12-n és 3.14-en, valamint az SDK telepítése 3.11-en és 3.12-n | | **Nem futtattuk le** |
| macOS-, Linux-, GPU- és NPU-változatok | | **Nem futtattuk le** |
| A következőtől eltérő bármely modell: `qwen2.5-0.5b`; amikor hagyjuk, hogy a modell maga válassza ki az eszközt | | **Nem futtattuk le** |
| Kis eszközteszt SDK 2.4.1-gyel és 2.5.0-val, nem része ennek a mappának | Egy időjárás-eszköz, majd egy második kérés, amely visszaküldi az eredményt: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Lefuttatva |
| SDK 2.5.0 a lecke saját szkriptjével | | **Nem futtattuk le** (lásd: „Miért pont az SDK ezen verziója?”) |

## Merre tovább?

Ha inkább egy hosztolt modellt próbálnál ki, nézd meg a [Microsoft Foundry kiegészítőt](../X3-Foundry/README.md). Ehhez az útvonalhoz Azure-előfizetés szükséges, és pénzbe kerülhet; ez a lecke nem függ tőle. Ha látni szeretnéd, hogyan alakítja a helyi modell a mondatokat vektorokká, próbáld ki a [beágyazásokkal foglalkozó kiegészítőt](../X4-Embeddings/README.md).

## A mappa fájljai

| Fájl | Mi ez? |
|---|---|
| `README.md` | Ez a lecke |
| `X2-FoundryLocal.ipynb` | A jegyzetfüzet, amelyben egy valódi futtatás eredménye is el van mentve |
| `foundry_local_labeller.py` | A segédkód és a parancssori szkript: a pontszámító, a keresőeszköz és a Foundry Local adapter |
| `support_questions.json` | A 20 kitalált kérdés a helyes címkéikkel |
| `requirements.txt` | A rögzített SDK |
| `tests/test_scorer.py` | Az offline egységtesztek |

## Hivatkozások

* [Mi az a Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Ismerkedés a Foundry Locallal](https://learn.microsoft.com/azure/foundry-local/get-started)
* [A Foundry Local SDK referenciája](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [A Foundry Local CLI referenciája](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (a parancssori eszköz előzetes verzióban van)
* [A Foundry Local a GitHubon](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->