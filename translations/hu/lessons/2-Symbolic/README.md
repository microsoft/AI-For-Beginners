# Tudásreprezentáció és szakértői rendszerek

![A szimbolikus MI tartalmának összefoglalója](../../../../translated_images/hu/ai-symbolic.715a30cb610411a6.webp)

> Sketchnote készítette: [Tomomi Imura](https://twitter.com/girlie_mac)

A mesterséges intelligencia keresése a tudás felkutatásán alapul, hogy a világot az emberekhez hasonlóan értelmezhessük. De hogyan valósítható ez meg?

## [Óra előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/3)

A mesterséges intelligencia korai időszakában az intelligens rendszerek létrehozásának felülről lefelé irányuló megközelítése (az előző leckében tárgyalt) népszerű volt. Az elképzelés az volt, hogy az emberek tudását valamilyen géppel olvasható formába alakítsák, majd ezt a problémák automatikus megoldására használják. Ez a megközelítés két nagy elgondoláson alapult:

* Tudásreprezentáció
* Következtetés

## Tudásreprezentáció

A szimbolikus MI egyik fontos fogalma a **tudás**. Fontos különbséget tenni a tudás és az *információ* illetve az *adat*. között. Például azt mondhatjuk, hogy a könyvek tudást tartalmaznak, mert tanulmányozhatjuk őket, és szakértővé válhatunk. A könyvek tartalmát azonban valójában *adatnak*, nevezzük; a könyvek olvasásával és az adatok világmodellünkbe való beépítésével alakítjuk ezeket az adatokat tudássá.

> ✅ **A tudás** olyasvalami, ami a fejünkben található, és a világról alkotott értelmezésünket jelenti. Aktív **tanulási** folyamat során jön létre, amely a kapott információdarabokat beépíti a világról alkotott aktív modellünkbe.

A tudást legtöbbször nem határozzuk meg szigorúan, hanem más, kapcsolódó fogalmakkal együtt értelmezzük a [DIKW-piramis](https://en.wikipedia.org/wiki/DIKW_pyramid)segítségével. A következő fogalmakat tartalmazza:

* **Adat** az a fizikai adathordozón megjelenített tartalom, mint például az írott szöveg vagy a kimondott szó. Az adat az emberektől függetlenül létezik, és emberek között továbbítható.
* **Információ** az, ahogyan az adatot értelmezzük a fejünkben. Például amikor meghalljuk a *számítógép*, szót, valamiféle elképzelésünk alakul ki arról, hogy mi az.
* **Tudás** az a világról alkotott modellünkbe beépült információ. Például miután megtanuljuk, mi az a számítógép, elképzeléseink lesznek arról, hogyan működik, mennyibe kerül, és mire használható. Az egymással összefüggő fogalmak hálózata alkotja a tudásunkat.
* **Bölcsesség** a világról alkotott értelmezésünk egy további szintje, amely a *metatudást*, jelenti, például annak felismerését, hogyan és mikor kell használni a tudást.

<img src="../../../../translated_images/hu/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Kép [a Wikipédiából](https://commons.wikimedia.org/w/index.php?curid=37705247), Longlivetheux munkája, CC BY-SA 4.0*

A **tudásreprezentáció** feladata tehát az, hogy megtalálja a tudás számítógépen belüli, adatok formájában történő hatékony reprezentálásának módját, hogy az automatikusan felhasználható legyen. Ez egy skálaként ábrázolható:

![A tudásreprezentáció spektruma](../../../../translated_images/hu/knowledge-spectrum.b60df631852c0217.webp)

> A kép készítője: [Dmitry Soshnikov](http://soshnikov.com)

* A bal oldalon a tudásreprezentáció nagyon egyszerű típusai találhatók, amelyeket a számítógépek hatékonyan tudnak használni. A legegyszerűbb az algoritmikus reprezentáció, amikor a tudást egy számítógépes program jeleníti meg. Ez azonban nem a legjobb módja a tudás reprezentálásának, mert nem rugalmas. A fejünkben lévő tudás gyakran nem algoritmikus.
* A jobb oldalon olyan reprezentációk találhatók, mint a természetes nyelvű szöveg. Ez a leghatékonyabb, de automatikus következtetésre nem használható.

> ✅ Gondold át egy percig, hogyan jeleníted meg a fejedben lévő tudást, és hogyan alakítod jegyzetekké. Van olyan formátum, amely segít jól megőrizni az információt?

## A számítógépes tudásreprezentációk osztályozása

A számítógépes tudásreprezentáció különböző módszereit a következő kategóriákba sorolhatjuk:

* **A hálózati reprezentációk** azon a tényen alapulnak, hogy a fejünkben egymással összefüggő fogalmak hálózata található. Megpróbálhatjuk ugyanezeket a hálózatokat gráfként megjeleníteni egy számítógépben – ezt nevezzük **szemantikus hálózatnak**.

1. **Objektum–attribútum–érték hármasok** vagy **attribútum–érték párok**. Mivel egy gráf csúcsok és élek listájaként ábrázolható a számítógépben, a szemantikus hálózatot objektumokat, attribútumokat és értékeket tartalmazó hármasok listájával is megjeleníthetjük. Például a következő hármasokat állíthatjuk össze a programozási nyelvekről:

Objektum | Attribútum | Érték
-------|-----------|------
Python | típusa | Dinamikusan tipizált nyelv
Python | létrehozója | Guido van Rossum
Python | blokkszintaxisa | behúzás
Dinamikusan tipizált nyelv | társítja | a típusokat a futásidejű értékekhez

> ✅ Gondold át, hogyan lehet a hármasokat más típusú tudás reprezentálására használni.

2. **A hierarchikus reprezentációk** azt hangsúlyozzák, hogy gyakran objektumok hierarchiáját alakítjuk ki a fejünkben. Például tudjuk, hogy a kanári madár, és minden madárnak van szárnya. Arról is van némi elképzelésünk, hogy általában milyen színű a kanári, és milyen gyorsan repül.

   - **A keretreprezentáció** az egyes objektumok vagy objektumosztályok **keretként** való megjelenítésén alapul, amely **rekeszeket**. tartalmaz. A rekeszekhez tartozhatnak alapértelmezett értékek, értékkorlátozások vagy olyan tárolt eljárások, amelyek meghívásával lekérhető a rekesz értéke. Minden keret hierarchiát alkot, hasonlóan az objektumorientált programozási nyelvek objektumhierarchiájához.
   - **A forgatókönyvek** a keretek speciális típusai, amelyek időben kibontakozó összetett helyzeteket reprezentálnak.

**Python**

Rekesz | Érték | Alapértelmezett érték | Tartomány |
-----|-------|---------------|----------|
Név | Python | | |
Típusa | Dinamikusan tipizált nyelv | | |
Változók írásmódja | | CamelCase | |
Program hossza | | | 5–5000 sor |
Blokkszintaxis | Behúzás | | |

3. **Az eljárásalapú reprezentációk** a tudás olyan műveletlistaként való megjelenítésén alapulnak, amely egy adott feltétel teljesülése esetén végrehajtható.
   - A produkciós szabályok olyan ha–akkor állítások, amelyek lehetővé teszik következtetések levonását. Például egy egyszerű szabály így szólhat: **HA** egy állatnak tollai vannak, **AKKOR** sorold a madarak közé. A való élet szabályainak általában vannak kivételei, ezért a szakértőknek ellenőrizniük kell őket, mielőtt egy rendszer rájuk támaszkodna.
   - Az algoritmusok az eljárásalapú reprezentáció egy másik formájának tekinthetők, bár tudásalapú rendszerekben szinte soha nem használják őket közvetlenül.

4. **A logikát** eredetileg Arisztotelész javasolta az egyetemes emberi tudás reprezentálásának módjaként.
   - A predikátumlogika matematikai elméletként túl kifejező ahhoz, hogy kiszámítható legyen, ezért rendszerint csak egy részhalmazát használják, például a Prologban alkalmazott Horn-klózokat.
   - A leíró logika olyan logikai rendszerek családja, amelyet objektumhierarchiák és elosztott tudásreprezentációk – például a *szemantikus web –*.

## Szakértői rendszerek

A szimbolikus MI korai sikerei közé tartoztak az úgynevezett **szakértői rendszerek** – olyan számítógépes rendszerek, amelyeket arra terveztek, hogy egy korlátozott problématerületen szakértőként működjenek. Egy **tudásbázisra** épültek, amelyet egy vagy több emberi szakértőtől nyertek ki, valamint egy **következtetőgépet** tartalmaztak, amely következtetéseket vont le a tudás alapján.

![Az ember felépítése](../../../../translated_images/hu/arch-human.5d4d35f1bba3ab1c.webp) | ![Tudásalapú rendszer](../../../../translated_images/hu/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Az emberi idegrendszer egyszerűsített felépítése | Egy tudásalapú rendszer felépítése

A szakértői rendszerek az emberi következtetési rendszer mintájára épülnek, amely **rövid távú memóriát** és **hosszú távú memóriát**. tartalmaz. Hasonlóképpen, a tudásalapú rendszerekben a következő összetevőket különböztetjük meg:

* **Problémamemória**: tartalmazza az éppen megoldás alatt álló problémára vonatkozó tudást, például a beteg testhőmérsékletét vagy vérnyomását, illetve azt, hogy van-e gyulladása. Ezt a tudást **statikus tudásnak**, is nevezzük, mert pillanatfelvételt ad arról, amit jelenleg tudunk a problémáról – ezt hívjuk *problémaállapotnak*.
* **A tudásbázis**: a problématerületre vonatkozó hosszú távú tudást reprezentálja. Ezt emberi szakértőktől nyerik ki manuálisan, és az egyes konzultációk között nem változik. Mivel lehetővé teszi, hogy egyik problémaállapotból a másikba lépjünk, **dinamikus tudásnak**.
* **is nevezzük.**: A következtetőgép irányítja a problématérben zajló keresés teljes folyamatát, és szükség esetén kérdéseket tesz fel a felhasználónak. Az egyes állapotokban alkalmazandó megfelelő szabályok megtalálásáért is felel.

Példaként tekintsünk egy olyan szakértői rendszerre, amely egy állat fizikai jellemzői alapján határozza meg, hogy milyen állatról van szó:

![ÉS–VAGY-fa](../../../../translated_images/hu/AND-OR-Tree.5592d2c70187f283.webp)

> A kép készítője: [Dmitry Soshnikov](http://soshnikov.com)

Ezt az ábrát **ÉS–VAGY-fának**, nevezzük; ez produkciós szabályok halmazának grafikus ábrázolása. A fa megrajzolása hasznos a szakértőtől történő tudáskivonás kezdeti szakaszában. A számítógépen belüli tudásreprezentációhoz kényelmesebb szabályokat használni:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Megfigyelhető, hogy a szabály bal oldalán szereplő minden feltétel és a művelet lényegében objektum–attribútum–érték (OAV-) hármas. **A munkamemória** az éppen megoldás alatt álló problémához tartozó OAV-hármasok halmazát tartalmazza. Egy **szabálymotor** megkeresi azokat a szabályokat, amelyek feltétele teljesül, majd alkalmazza őket, és egy újabb hármast ad a munkamemóriához.

> ✅ Készíts saját ÉS–VAGY-fát egy általad választott témáról!!

### Előre- és visszafelé történő következtetés

A fent leírt folyamatot **előre irányuló következtetésnek**. nevezzük. A munkamemóriában a problémáról rendelkezésre álló kezdeti adatokkal indul, majd végrehajtja a következő következtetési ciklust:

1. Ha a célattribútum szerepel a munkamemóriában, állj le, és add meg az eredményt.
2. Keresd meg az összes olyan szabályt, amelynek feltétele jelenleg teljesül – ezek alkotják a **konfliktushalmazt** .
3. Végezz **konfliktusfeloldást** – válassz ki egy szabályt, amelyet ebben a lépésben végrehajtasz. Különböző konfliktusfeloldási stratégiák alkalmazhatók:
   - Válaszd ki a tudásbázis első alkalmazható szabályát.
   - Válassz ki egy véletlenszerű szabályt.
   - Válassz egy *specifikusabb* szabályt, vagyis azt, amelynek bal oldala a legtöbb feltételt tartalmazza. ((LHS))
4. Alkalmazd a kiválasztott szabályt, és illeszd be az új tudáselemet a problémaállapotba.
5. Ismételd a folyamatot az 1. lépéstől.

Néha azonban előfordulhat, hogy úgy szeretnénk nekilátni a problémának, hogy még semmilyen ismeretünk nincs róla, és olyan kérdéseket szeretnénk feltenni, amelyek elvezetnek a következtetéshez. Például orvosi diagnózis során általában nem végzünk el minden vizsgálatot előre, még a beteg állapotának felmérése előtt. Ehelyett akkor szeretnénk vizsgálatokat végezni, amikor döntést kell hozni.

Ez a folyamat **visszafelé irányuló következtetéssel**. modellezhető. Ennek kiindulópontja a **cél** – vagyis az az attribútumérték, amelyet meg szeretnénk találni:

1. Válaszd ki az összes olyan szabályt, amely megadhatja a cél értékét, (azaz amelynek jobb oldalán szerepel a cél ((„jobb oldal”))) – ezek alkotják a konfliktushalmazt.
1. Ha ehhez az attribútumhoz nincs szabály, vagy egy szabály szerint az értéket a felhasználótól kell megkérdezni, kérdezd meg; ellenkező esetben:
1. A konfliktusfeloldási stratégia segítségével válassz ki egy szabályt, amelyet *hipotézisként* használunk – megpróbáljuk bizonyítani.
1. Ismételd meg rekurzívan a folyamatot a szabály bal oldalán szereplő összes attribútumra, és próbáld meg célként bizonyítani őket.
1. Ha a folyamat bármely ponton kudarcot vall, használj egy másik szabályt a 3. lépésben.

> ✅ Milyen helyzetekben megfelelőbb az előre irányuló következtetés? És mikor a visszafelé irányuló?

### Szakértői rendszerek megvalósítása

A szakértői rendszerek különféle eszközökkel valósíthatók meg:

* Közvetlenül megírhatjuk őket valamilyen magas szintű programozási nyelven. Ez nem a legjobb ötlet, mert a tudásalapú rendszerek fő előnye, hogy a tudás elkülönül a következtetéstől; így elvileg a problématerület szakértője is írhat szabályokat anélkül, hogy értenie kellene a következtetési folyamat részleteit.
* Használhatunk **szakértői rendszerhéjat**, is, vagyis olyan rendszert, amelyet kifejezetten arra terveztek, hogy egy tudásreprezentációs nyelven megadott tudással töltsék fel.

## ✍️ Gyakorlat: következtetés állatokról

Lásd a [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) fájlt, amely példát mutat egy előre és visszafelé irányuló következtetést végző szakértői rendszer megvalósítására.

> **Megjegyzés**: Ez a példa meglehetősen egyszerű, és csak azt szemlélteti, hogyan néz ki egy szakértői rendszer. Ha ilyen rendszert kezdesz építeni, csak bizonyos számú szabály elérése után fogsz *intelligens* viselkedést tapasztalni tőle – nagyjából 200 vagy több szabály esetén. Egy idő után a szabályok túl bonyolulttá válnak ahhoz, hogy mindet észben tartsuk, és ekkor felmerülhet benned, hogy a rendszer miért hoz bizonyos döntéseket. A tudásalapú rendszerek fontos jellemzője azonban, hogy mindig *meg tudod magyarázni* pontosan, hogyan született bármelyik döntés.

## Ontológiák és a szemantikus web

A 20. század végén kezdeményezés indult arra, hogy tudásreprezentációval lássák el az internetes erőforrásokat, így meghatározott lekérdezéseknek megfelelő erőforrásokat lehessen találni. Ezt a kezdeményezést **szemantikus webnek**, nevezték, és több fogalomra támaszkodott:

- Egy speciális tudásreprezentáció, amely **[leíró logikákon](https://en.wikipedia.org/wiki/Description_logic)** ((DL))alapul. Hasonló a keretreprezentációhoz, mert tulajdonságokkal rendelkező objektumok hierarchiáját építi fel, de formális logikai szemantikával és következtetéssel rendelkezik. A leíró logikák egész családja létezik, amelyek a kifejezőerő és a következtetés algoritmikus bonyolultsága között teremtenek egyensúlyt.
- Elosztott tudásreprezentáció, amelyben minden fogalmat egy IRI-nek nevezett globális azonosító jelöl, így az internet egészére kiterjedő tudáshierarchiák hozhatók létre.
- A tudás leírására szolgáló szabványok családja: RDF (Erőforrás-leíró keretrendszer), RDFS (RDF-séma), és OWL (Webes ontológianyelv). Az RDF többféle szöveges formátumban is írható, például Turtle és RDF/XML formátumban, tehát nem korlátozódik az XML-re.

A szemantikus web egyik alapfogalma az **ontológia**. . A problémakör formális tudásreprezentációval történő explicit leírását jelenti. A legegyszerűbb ontológia csupán a problémakör objektumainak hierarchiája lehet, az összetettebb ontológiák azonban következtetésre használható szabályokat is tartalmaznak.

Az RDF minden tényt egy **hármas**: alany, állítmány, objektum formájában tárol. Az alanyokat és az állítmányokat általában IRI-k azonosítják, amelyek webcímekre hasonlítanak. Az objektum lehet IRI vagy egyszerű érték, például egy dátum. A következő szemléltető hármasok például megadják a létrehozás dátumát és a létrehozót:

<img src="../../../../translated_images/hu/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ A `example.com` létrehozási dátumot jelölő azonosító csak szemléltető jellegű, nem szabványosított kifejezés. A létrehozót jelölő azonosító a Dublin Core szókészlet egyik kifejezése.

Az RDF-hármasok az ebben a leckében korábban bemutatott objektum–attribútum–érték hármasokhoz hasonlítanak, csak más elnevezéseket használnak. Az RDF alanya a korábbi objektum szerepét tölti be, az állítmány az attribútumét, az RDF-objektum pedig az értékét.

Összetettebb esetben, ha a létrehozók listáját szeretnénk meghatározni, használhatjuk az RDF-ben definiált adatstruktúrák valamelyikét.

<img src="../../../../translated_images/hu/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> A fenti ábrák készítője: [Dmitry Soshnikov](http://soshnikov.com)

A szemantikus web fejlesztésének előrehaladását némileg lelassította a keresőmotorok és a természetesnyelv-feldolgozási technikák sikere, amelyek lehetővé teszik strukturált adatok kinyerését szövegekből. Egyes területeken azonban továbbra is jelentős erőfeszítéseket tesznek az ontológiák és tudásbázisok fenntartására. Néhány említésre méltó projekt:

* [WikiData](https://wikidata.org/) a Wikipédiához kapcsolódó, géppel olvasható tudásbázisok gyűjteménye. Az adatok nagy részét a Wikipédiából nyerik ki, többek között az *InfoBoxes*, szócikkekben található strukturált tartalmi elemekből. A [lekérdezheti](https://query.wikidata.org/) a Wikidata tartalmát SPARQL-lel, a szemantikus web speciális lekérdezőnyelvével. Íme egy példa olyan lekérdezésre, amely megjeleníti az emberek körében leggyakoribb szemszíneket:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) a WikiData-hoz hasonló másik kezdeményezés.

> ✅ Ha saját ontológiákat szeretne létrehozni vagy meglévőket megnyitni, van egy nagyszerű vizuális ontológiaszerkesztő, a [Protégé](https://protege.stanford.edu/). Töltse le, vagy használja online.

<img src="../../../../translated_images/hu/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*A Web Protégé szerkesztőben a Romanov család ontológiája látható. A képernyőképet Dmitry Soshnikov készítette*

## ✍️ Gyakorlat: családi ontológia


Nézze meg a [családi ontológiai jegyzetfüzetet](FamilyOntology.ipynb) példaként arra, hogyan használhatók a szemantikus web technikái a családi kapcsolatokra vonatkozó következtetések levonására. Egy általános GEDCOM-formátumban ábrázolt családfából és a családi kapcsolatokat leíró ontológiából gráfot készítünk, amely az adott személyek összes családi kapcsolatát megmutatja.

## Microsoft Concept Graph

Az ontológiákat a legtöbb esetben gondosan, kézzel hozzák létre. Azonban az is lehetséges, hogy **kinyerjünk** ontológiákat strukturálatlan adatokból, például természetes nyelvű szövegekből.

A Microsoft Research egy ilyen kísérlete a következő eredményre vezetett: [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (a Probase kutatási projekt).

Ez entitások nagy gyűjteménye, amelyeket a következő kapcsolat segítségével csoportosítottak: `is-a` az öröklődési kapcsolat. Segítségével olyan kérdésekre is választ kaphatunk, mint „Mi a Microsoft?” – a válasz például ez lehet: „0,87 valószínűséggel vállalat, 0,75 valószínűséggel pedig márka”.

Az eredeti projekt az entitáspárokat tartalmazó, letölthető szövegfájlt is közzétette. Az alábbi gyakorlat az eredeti Microsoft Concept Graph API helyett a ConceptNetet használja.

## ✍️ Gyakorlat: fogalmi gráf

Próbálja ki a [fogalmi gráf jegyzetfüzetet](MSConceptGraph.ipynb) annak felfedezéséhez, hogyan segíthetnek a ConceptNet-kapcsolatok a hírcikkeket néhány kategóriába sorolni.

## Összefoglalás

Napjainkban a mesterséges intelligenciát gyakran a *gépi tanulás* vagy a *neurális hálózatok*. szinonimájának tekintik. Az ember azonban explicit következtetésre is képes, amivel a neurális hálózatok jelenleg nem tudnak megbirkózni. A valós projektekben az explicit következtetést továbbra is olyan feladatok elvégzésére használják, amelyek magyarázatot igényelnek, vagy amelyeknél fontos, hogy a rendszer viselkedése szabályozott módon módosítható legyen.

## 🚀 Kihívás

A leckéhez tartozó Családi ontológia jegyzetfüzet lehetőséget ad arra, hogy más családi kapcsolatokat is kipróbáljon. Próbáljon új összefüggéseket felfedezni a családfán szereplő emberek között.

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Ismétlés és önálló tanulás

Kutasson az interneten olyan területek után, ahol az emberek megpróbálták számszerűsíteni és kódolni a tudást. Tekintse meg Bloom taxonómiáját, és tekintsen vissza a történelemben arra, hogyan próbálták az emberek megérteni a világukat. Ismerje meg Linnaeus élőlények rendszerezésére irányuló munkáját, és figyelje meg, hogyan dolgozta ki Dmitri Mendeleev a kémiai elemek leírásának és csoportosításának módszerét. Milyen más érdekes példákat talál?

**Feladat**: [Ontológia létrehozása](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->