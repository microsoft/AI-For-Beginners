# Többügynökös rendszerek

Az intelligencia elérésének egyik lehetséges módja az úgynevezett **emergens** (vagy **szinergikus**) megközelítés, amely azon alapul, hogy sok viszonylag egyszerű ágens együttes viselkedése a rendszer egészének összetettebb (vagy intelligens) viselkedését eredményezheti. Elméletileg ez a [kollektív intelligencia](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentizmus](https://en.wikipedia.org/wiki/Emergentism) és az [evolúciós kibernetika](https://en.wikipedia.org/wiki/Global_brain)elvein alapul, amelyek szerint a magasabb szintű rendszerek valamiféle többletértékre tesznek szert, amikor megfelelően alacsonyabb szintű rendszerekből állnak össze (úgynevezett *metarendszer-átmenet elve*).

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/45)

A **többügynökös rendszerek** iránya az 1990-es években jelent meg a mesterséges intelligenciában, válaszul az internet és az elosztott rendszerek térnyerésére. Az egyik klasszikus mesterségesintelligencia-tankönyv, az [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach)a klasszikus mesterséges intelligenciát a többügynökös rendszerek nézőpontjából tárgyalja.

A többügynökös megközelítés központi fogalma az **ágens** – egy olyan entitás, amely valamilyen **környezetben**, létezik, észleli azt, és cselekszik benne. Ez egy nagyon tág meghatározás, az ágenseknek pedig számos különböző típusa és osztályozása lehet:

* Következtetési képességük szerint:
   - **Reaktív** ágensek, amelyek viselkedése általában egyszerű kérés-válasz típusú
   - **Megfontoló** ágensek, amelyek valamilyen logikai következtetést és/vagy tervezési képességet használnak
* Az alapján, hogy hol futtatják az ágens kódját:
   - **Statikus** ágensek, amelyek egy erre kijelölt hálózati csomóponton működnek
   - **Mobil** ágensek, amelyek képesek a kódjukat hálózati csomópontok között mozgatni
* Viselkedésük szerint:
   - **Passzív ágensek** nem rendelkeznek konkrét célokkal. Az ilyen ágensek reagálhatnak külső ingerekre, de önállóan nem kezdeményeznek semmilyen műveletet. 
   - **Aktív ágensek** rendelkeznek valamilyen céllal, amelynek elérésére törekednek
   - **Kognitív ágensek** összetett tervezést és következtetést alkalmaznak

A többügynökös rendszereket ma már számos alkalmazásban használják:

* A játékokban sok nem játékos karakter használ valamilyen mesterséges intelligenciát, ezért intelligens ágensnek tekinthető
* A videókészítésben a tömegeket ábrázoló összetett 3D-s jelenetek renderelése jellemzően többügynökös szimulációval történik
* A rendszer modellezésében a többügynökös megközelítést egy összetett modell viselkedésének szimulálására használják. Például sikeresen alkalmazták a COVID-19 világjárvány terjedésének globális előrejelzésére. Hasonló megközelítéssel modellezhető a városi forgalom, és megvizsgálható, hogyan reagál a közlekedési szabályok változásaira.
* Összetett automatizálási rendszerekben minden eszköz önálló ágensként működhet, így az egész rendszer kevésbé lesz monolitikus és ellenállóbbá válik.

Nem fogunk sok időt tölteni a többügynökös rendszerek részletes vizsgálatával, de nézzünk meg egy példát a **többügynökös modellezésre**.

## NetLogo

[A NetLogo](https://ccl.northwestern.edu/netlogo/) a [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) programozási nyelv módosított változatán alapuló többügynökös modellezési környezet. Ezt a nyelvet a programozási alapfogalmak gyerekeknek való tanítására fejlesztették ki, és lehetővé teszi egy **teknősnek**, nevezett ágens irányítását, amely úgy tud mozogni, hogy nyomot hagy maga után. Így összetett geometriai alakzatok hozhatók létre, ami nagyon szemléletes módja az ágensek viselkedésének megértésére.

A NetLogóban sok teknőst hozhatunk létre a `create-turtles` paranccsal. Ezután utasíthatjuk az összes teknőst, hogy végezzen el valamilyen műveletet (az alábbi példában minden teknős 10 lépést halad előre):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Természetesen nem érdekes, ha az összes teknős ugyanazt csinálja, ezért létrehozhatunk `ask` teknőscsoportokat, például azokat, amelyek egy adott pont közelében vannak. Különböző *fajtájú* teknősöket is létrehozhatunk a `breed [cats cat]` paranccsal. Itt a `cat` egy fajta neve, és meg kell adnunk az egyes és többes számú alakját is, mert az egyértelműség kedvéért a különböző parancsok különböző alakokat használnak.

> ✅ Magát a NetLogo nyelvet nem fogjuk megtanulni – ha érdekel, látogasd meg a kiváló [Kezdőknek szóló interaktív NetLogo-szótár](https://ccl.northwestern.edu/netlogo/bind/) oldalt, ahol többet is megtudhatsz.

A NetLogót [letöltheted](https://ccl.northwestern.edu/netlogo/download.shtml) és telepítheted, hogy kipróbáld.

### Modellek könyvtára

A NetLogo egyik nagyszerű tulajdonsága, hogy kipróbálható, működő modellek könyvtárát tartalmazza. Lépj a **File &rightarrow; Models Library**, menüpontra, ahol számos modellkategória közül választhatsz.

<img alt="NetLogo Models Library" src="../../../../../translated_images/hu/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> A modellek könyvtáráról készült képernyőkép: Dmitry Soshnikov

Megnyithatod az egyik modellt, például a **Biology &rightarrow; Flocking**.

### Alapelvek

A modell megnyitása után a NetLogo főképernyője jelenik meg. Íme egy mintamodell, amely véges erőforrások, azaz (fű).

![A NetLogo főképernyője](../../../../../translated_images/hu/NetLogo-Main.32653711ec1a01b3.webp)

> Képernyőkép: Dmitry Soshnikov

Ezen a képernyőn a következők láthatók:

* Az **Interface** szakasz, amely a következőket tartalmazza:
  - A fő területet, ahol az összes ágens tartózkodik
  - Különféle vezérlőelemeket: gombokat, csúszkákat stb.
  - Grafikonokat, amelyekkel megjelenítheted a szimuláció paramétereit
* A **Code** lap, amelyen a NetLogo-program begépelésére szolgáló szerkesztő található

A legtöbb esetben a felületen van egy **Setup** gomb, amely inicializálja a szimuláció állapotát, valamint egy **Go** gomb, amely elindítja a végrehajtást. Ezeket a kódban a megfelelő kezelők valósítják meg, például így:

```netlogo
to go
...
end
```

A NetLogo világa a következő objektumokból áll:

* **Ágensek** (teknősök) akik a területen mozoghatnak és különféle műveleteket végezhetnek. Az ágenseket a `ask turtles [...]` szintaxissal irányítod, a zárójelek közötti kódot pedig az összes ágens végrehajtja *teknős módban*.
* **Mezők** a terület négyzet alakú részei, ahol az ágensek élnek. Hivatkozhatsz az ugyanazon a mezőn lévő összes ágensre, illetve módosíthatod a mező színét és néhány más tulajdonságát is. A `ask patches` paranccsal műveletet is végezhetsz.
* **Megfigyelő** egy egyedi ágens, amely a világot irányítja. A gombkezelők mind *megfigyelő módban*.

> **Megjegyzés::** A NetLogóban a `ask` parancs minden ágenst külön-külön utasít egy csoportban, (például az összes teknőst) egyszerre egyet, véletlenszerű sorrendben, nem pedig egyidejűleg. A sorrend befolyásolhatja az eredményeket (lásd a [NetLogo programozási útmutatóját](https://docs.netlogo.org/programming.html#ask)). Ennek ellenére már egy kevés, az egyes ágenseknek szóló kóddal is összetett viselkedést lehet létrehozni a szimuláció egészében.

### Rajba rendeződés

A többügynökös viselkedés példájaként vizsgáljuk meg a **[rajba rendeződést](https://en.wikipedia.org/wiki/Flocking_(behavior))**. A rajba rendeződés olyan összetett mintázat, amely nagyon hasonlít a madárrajok repülésére. Repülésüket figyelve azt gondolhatjuk, hogy valamilyen kollektív algoritmust követnek, vagy valamiféle *kollektív intelligenciával*. rendelkeznek. Ez az összetett viselkedés azonban akkor alakul ki, amikor minden egyes ágens (ebben az esetben egy *madár*) csak a közelében lévő néhány másik ágenst figyeli meg, és három egyszerű szabályt követ:

* **Igazodás** – a szomszédos ágensek átlagos haladási iránya felé kormányoz
* **Összetartás** – a szomszédok átlagos helyzete felé igyekszik haladni (*nagy távolságú vonzás*)
* **Szétválás** – ha túl közel kerül más madarakhoz, igyekszik eltávolodni tőlük (*kis távolságú taszítás*)

Futtathatod a rajba rendeződést bemutató példát, és megfigyelheted a viselkedést. Módosíthatod a paramétereket is, például a *szétválás mértékét*, vagy a *látótávolságot*, amely meghatározza, milyen messzire lát el az egyes madár. Ha a látótávolságot 0-ra csökkented, minden madár megvakul, és megszűnik a rajba rendeződés. Ha a szétválást 0-ra csökkented, az összes madár egyenes vonalba rendeződik.

> ✅ Válts a **Code** lapra, és nézd meg, hol valósul meg a rajba rendeződés három szabálya: (az igazodás, az összetartás és a szétválás) a kódban. Figyeld meg, hogy csak azokra az ágensekre hivatkozunk, amelyek látótávolságon belül vannak.

### További modellek

Még néhány érdekes modell van, amellyel kísérletezhetsz:

* **Art &rightarrow; Fireworks** megmutatja, hogyan tekinthető a tűzijáték az egyes tűzcsóvák kollektív viselkedésének
* **Social Science &rightarrow; Traffic Basic** és a **Social Science &rightarrow; Traffic Grid** a városi forgalom modelljét mutatják be egydimenziós és kétdimenziós rácson, jelzőlámpákkal vagy azok nélkül. A szimulációban minden autó a következő szabályokat követi:
   - Ha előtte szabad az út, gyorsít (egy bizonyos maximális sebességig)
   - Ha akadályt lát maga előtt, fékez (és beállíthatod, milyen messzire lásson a vezető)
* **Social Science &rightarrow; Party** megmutatja, hogyan csoportosulnak az emberek egy koktélpartin. Megtalálhatod azokat a paraméterkombinációkat, amelyek a csoport boldogságának leggyorsabb növekedéséhez vezetnek.

Amint ezekből a példákból látható, a többügynökös szimulációk igen hasznosak lehetnek az olyan összetett rendszerek viselkedésének megértésében, amelyek azonos vagy hasonló logikát követő egyénekből állnak. Virtuális ágensek vezérlésére is használhatók, például [NPC-k](https://en.wikipedia.org/wiki/NPC) számítógépes játékokban vagy 3D-s animált világokban szereplő ágensek esetében.

## Megfontoló ágensek

A fent ismertetett ágensek nagyon egyszerűek: valamilyen algoritmussal reagálnak a környezet változásaira. Ezért ők **reaktív ágensek**. Néha azonban az ágensek képesek következtetni és megtervezni a cselekedeteiket; ilyenkor **megfontoló ágenseknek**.

nevezzük őket. Képzeljünk el például egy személyi ágenst, amelyet egy utazás megtervezésére kérnek fel. Kapcsolatba léphet azokkal az ágensekkel, amelyeket igénybe vehet – például légitársaságok és szállodák ágenseivel –, hogy elérhető járatokat és szállodai árakat keressen, majd megpróbáljon kedvező árat kialkudni. Mielőtt bármit lefoglalna vagy kifizetne, meg kell mutatnia a tervet a tulajdonosának, és meg kell várnia a kifejezett jóváhagyását. A hozzáférését és a cselekedeteit a feladat elvégzéséhez szükséges mértékre kell korlátozni.

Ehhez az ágenseknek képesnek kell lenniük **kommunikálni**. A sikeres kommunikációhoz szükségük van a következőkre:

* Valamilyen **szabványos nyelvekre az ismeretek cseréjéhez,**, például a [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) és a [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML)nyelvekre. Ezeket a nyelveket a [beszédaktus-elmélet](https://en.wikipedia.org/wiki/Speech_act).
* alapján tervezték. A nyelveknek tartalmazniuk kell továbbá valamilyen **tárgyalási protokollokat,**, amelyek különféle **aukciótípusokon**.
* alapulnak. **Közös ontológiára** van szükségük, hogy ugyanazokra a fogalmakra hivatkozzanak, azok jelentésének ismeretében
* Módra, amellyel **felderíthető,** hogy mire képesek az egyes ágensek; ez is valamilyen ontológián alapulhat

A megfontoló ágensek sokkal összetettebbek a reaktívaknál, mert nemcsak a környezet változásaira reagálnak, hanem arra is képesnek kell lenniük, hogy *kezdeményezzenek* cselekvéseket. A megfontoló ágensek egyik javasolt architektúrája az úgynevezett hiedelem-vágy-szándék (BDI) ágens:

* **Hiedelmek** alkotják az ágens környezetéről szóló ismereteinek összességét. Ezek tudásbázisként vagy szabályok halmazaként rendszerezhetők, amelyeket az ágens a környezet egy adott helyzetére alkalmazhat.
* **Vágyak** határozzák meg, mit szeretne tenni az ágens, vagyis mik a céljai. Például a fent említett személyi asszisztens ágens célja olyan utazás megtervezése, amelyet a tulajdonosa jóváhagy, a szállodai ágensé pedig a nyereség maximalizálása.
* **Szándékok** azok a konkrét cselekvések, amelyeket az ágens a céljai elérése érdekében tervez. A cselekvések jellemzően megváltoztatják a környezetet, és kommunikációt kezdeményeznek más ágensekkel.

Többügynökös rendszerek építésére több platform is rendelkezésre áll, például a [JADE](https://jade.tilab.com/). [Ez a tanulmány](https://arxiv.org/pdf/2007.08961) áttekinti a többügynökös platformokat, röviden bemutatja a többügynökös rendszerek történetét és különböző felhasználási eseteit.

## Összefoglalás

A többügynökös rendszerek sokféle formát ölthetnek, és számos különböző alkalmazásban használhatók. 
Mindegyik az egyes ágensek egyszerűbb viselkedésére összpontosít, és az egész rendszer összetettebb viselkedését a **szinergikus hatás**.

## Kihívás

Vidd át ezt a leckét a való világba, és próbálj meg elképzelni egy problémamegoldásra képes többügynökös rendszert. Mire lenne például szükség ahhoz, hogy egy többügynökös rendszer optimalizáljon egy iskolabusz-útvonalat? Hogyan működhetne egy pékségben?

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Ismétlés és önálló tanulás

Tekintsd át, hogyan használják ezt a rendszertípust az iparban. Válassz egy területet, például a gyártást vagy a videojáték-ipart, és derítsd ki, hogyan használhatók a többügynökös rendszerek egyedi problémák megoldására.

## [NetLogo-feladat](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->