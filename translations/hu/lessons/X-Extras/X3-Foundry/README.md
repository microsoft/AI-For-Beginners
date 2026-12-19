# A Microsoft Foundry használata a felhőben (Opcionális kiegészítő)

> **Élőben ellenőrizve egy Foundry-projekten, GlobalStandard gpt-5.4-mini telepítéssel, 2026-12-11-én**, csak natív telepítéssel. **Élőben nem ellenőrizve:** a projektkapcsolatok, más modellek, a kizárólag Foundry User szerepkör, a HTTP 429-es korlátok, a hibás eszközargumentumok és a Windowstól, illetve a Python 3.13-tól eltérő rendszerek (lásd [Amit teszteltünk, és amit nem](#what-we-tested-and-what-we-did-not)).
>
> **Ehhez a kiegészítőhöz Azure-előfizetésre van szükség, és pénzbe kerülhet** (lásd [Költségek](#cost)). Ha nincs előfizetésed, kezdd a következővel: [Foundry Local](../X2-FoundryLocal/README.md), amely fiók nélkül, a saját számítógépeden futtat egy modellt.

Üdvözlünk! A kurzus nagy részében a kód a saját számítógépeden fut. Ez az opcionális kiegészítő azt mutatja be, mi változik, amikor a modell a **felhőben**, egy általad vagy az oktatód által birtokolt **Microsoft Foundry-projektben** fut. Elküldesz egy első kérést, megtanulod, hogyan jutnak el a modellek a projekthez, létrehozol és meghívsz egy kis **promptügynököt**, majd ugyanazt a 20 címkézési kérdést futtatod végig a **Microsoft Agent Framework**, két útvonalán, hogy összehasonlíthasd őket egy rögzített értékelési szempontsor alapján.

A többi leckének egyik sem épít erre, ezért most nyugodtan kihagyhatod, és később bármikor visszatérhetsz hozzá.

| Rész | Fájl | Teendő |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Nézd meg, melyik modell áll a telepítés neve mögött, majd küldj egy rövid, kitalált promptot |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Ismerd meg azt a két módot, ahogyan egy modell elérheti a projektet, és sorold fel, mivel rendelkezik a projekted (csak olvasási) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Hozz létre egy verziózott promptügynököt ideiglenes névvel, hívd meg, majd töröld |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Futtasd ugyanazokat a kérdéseket és ugyanazt az értékelési szempontsorozatot az Agent Framework két útvonalán, majd hasonlítsd össze az eredményeket |
| 5 (opcionális) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Futtasd ugyanazokat a kérdéseket egy kis, kizárólag szöveges **ügynökképességgel**, és nézd meg, mikor tölti be a modell |

## Mit fogsz megtanulni

* Mi az a Foundry-projekt, projektvégpont és modelltelepítés
* Hogyan jelentkezz be Microsoft Entra ID-val API-kulcs helyett, és milyen szerepkörre van szükséged
* Hogyan küldj kérést a Responses API-nak az Azure AI Projects SDK-val, és hogyan ellenőrizd, valójában melyik modell áll egy telepítés neve mögött
* Mi a különbség a natív telepítés és egy másik erőforrásban lévő modellhez vezető projektkapcsolat között
* Hogyan hozz létre, hívj meg és törölj egy verziózott promptügynököt
* Miben különbözik az alkalmazás tulajdonában lévő ügynök a szolgáltatás által kezelt ügynöktől, ugyanazzal a feladattal és értékelési szempontsorral
* Hogyan értékeld a válaszokat rögzített szempontsorral, hogyan add meg a nevezőt, és hogyan ellenőrizz kézzel egy hibát
* Mi az ügynökképesség, hogyan jut el lépésről lépésre a modellhez, és hogyan ellenőrizhetsz egy képességet, mielőtt megbízol benne (az 5. opcionális rész)
* Mennyibe kerülhet egy első kérés, egy ügynökfuttatás és egy teljes lecke, még mielőtt elindítanád őket

## Mi az a Microsoft Foundry?

**A Microsoft Foundry** a Microsoft felhőplatformja AI-alkalmazások és -ügynökök létrehozására. A munkádat egy **projektben**. szervezed. A projekt tárolja a **modelltelepítéseidet**, az ügynökeidet és a más erőforrásokhoz vezető kapcsolataidat, és egyetlen webcíme van: a **projektvégpont**. A kódod a **Microsoft Entra ID**, segítségével jelentkezik be. Ez a bejelentkezési szolgáltatás védi az Azure-fiókodat, a szolgáltatás pedig egy **szerepkörön**.

keresztül szabályozza, hogy mit tehet a fiókod. Néhány kifejezés, amelyet ez a kiegészítő használ:

| Kifejezés | Jelentése itt |
|---|---|
| Foundry-projekt | munkaterület az Azure-előfizetésedben, amely a telepítéseidet, ügynökeidet és kapcsolataidat tárolja |
| projektvégpont | a projekt webcíme, ilyen formában: `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Nem titkos, de ne tedd közzé nyilvánosan |
| modelltelepítés | egy modell elnevezett példánya, amelyet a projekted meghívhat. A létrehozója választja ki a nevét, ezért a telepítés neve becenév, nem bizonyíték arra, hogy melyik modellről van szó |
| Responses API | a parancsfájlok által használt kérésformátum prompt küldéséhez és válasz fogadásához. Projektvégponton kompatibilis az OpenAI Responses API-val |
| Microsoft Entra ID | a Microsoft bejelentkezési szolgáltatása. Egyszer bejelentkezel a következővel: `az login`, a parancsfájlok pedig újra felhasználják ezt a bejelentkezést. Nincs szükség API-kulcsra |
| szerepkör | engedélyek összessége az Azure-ban. Ehhez a kiegészítőhöz a legkisebb jogosultságot biztosító szerepkör a **Foundry User** (lásd [A szükséges szerepkör](#the-role-you-need-foundry-user)) |
| token | rövid szövegrész, nagyjából egy rövid szó vagy egy szó része. A modellek tokeneket olvasnak és írnak, a szolgáltatás pedig általában tokenenként számláz |
| promptügynök | modell, utasítások és opcionális eszközök, amelyeket a projektedben névvel és verziószámmal mentenek el |
| eszköz | hagyományos függvény, amelynek futtatására a modell *megkérheti* a kódodat. Itt ez egy kurzuslecke csak olvasási célú lekérdezése |
| Microsoft Agent Framework | a Microsoft nyílt forráskódú könyvtára ügynökök létrehozásához Pythonban és .NET-ben. Ez a kiegészítő a Python-csomagját használja |

A Foundry neve az idők során megváltozott. Régebbi oldalakon és képernyőképeken ez szerepelhet: *Azure AI Foundry* vagy *Azure AI Studio*, és a szerepkörök neve is megváltozott. A Foundry-portálon van egy **New Foundry** kapcsoló. Győződj meg róla, hogy be van kapcsolva, mert az alábbi lépések az új portálra vonatkoznak.

## Foundry Local vagy üzemeltetett Foundry-projekt?

Mindkét útvonalban szerepel a *Foundry*, szó, de különböző dolgokról van szó. A Foundry Local a számítógépeden futtat egy modellt. Az üzemeltetett Foundry-projekt a felhőben futtatja.

| | Foundry Local ([a másik kiegészítő](../X2-FoundryLocal/README.md)) | Üzemeltetett Foundry-projekt (ez a kiegészítő) |
|---|---|---|
| Hol fut a modell? | a saját számítógépeden | a felhőben, a telepítésed Azure-régiójában |
| Mire van szükséged? | nem kell hozzá fiók, kulcs vagy fizetés | Azure-előfizetésre, Foundry-projektre, modelltelepítésre és szerepkörre |
| Költség | a szolgáltatás használata ingyenes. A számítógéped processzorát és lemezét használja | általában tokenenként számlázzák, tehát minden futtatás valamennyibe kerül |
| Bejelentkezés | nem szükséges | Microsoft Entra ID (`az login`) |
| Melyik modell? | az, amelyiket kiválasztod és letöltöd | a telepítés neve mögötti modell. A név nem azonosítja a modellt, ezért az 01-es parancsfájl lekéri az adatot |
| Hová kerül a szöveged? | a promptok és válaszok feldolgozása a számítógépeden történik | a promptjaidat elküldjük a szolgáltatásnak. Csak kitalált vagy a felhasználó hozzájárulásával megadott adatokat használj |
| Ki gondoskodik a modell elérhetőségéről? | te, a lemezeden tárolt fájlként | a szolgáltatás és a telepítés tulajdonosa. A modelleket közzétett ütemterv szerint vonják ki a forgalomból |
| Mi romolhat el? | nagy méretű letöltés, lassú számítógép | bejelentkezési vagy szerepkörproblémák, kvótakorlátok (HTTP 429), hiányzó vagy kivezetett telepítés, váratlan számla |
| Mire jó? | fiók nélküli tanuláshoz | közös osztályprojekthez, a szolgáltatás által tárolt ügynökökhöz, valamint a valódi projektekhez szükséges szokások gyakorlásához |

Ha most ismerkedsz ezekkel, először végezd el a [Foundry Local kiegészítőt](../X2-FoundryLocal/README.md) . Ez az első lépcső: nem kell hozzá előfizetés, és megtanítja azokat az értékelési alapelveket, amelyeket ez a kiegészítő is használ.

Az üzemeltetett modellt közvetlenül is meg lehet hívni az azt tartalmazó Azure-erőforrás címén keresztül, projekt nélkül. Ezen az útvonalon nincsenek ügynökök, kiértékelések vagy Foundry-platformeszközök, ezért ez a kiegészítő nem ezt használja, és nem is teszteltük.

## Ki mit kezel?

A 01-es parancsfájl a legegyszerűbb eset: a kódod közvetlenül egy, a projektedben lévő telepítésnek küld promptot, és a válaszon kívül semmi sem kerül mentésre (lásd [Költségek](#cost)). A 03-as és 04-es parancsfájl *ügynököket*, ad hozzá, az *ügynök* szó pedig két különböző dolgot jelenthet. A 04-es parancsfájl futtatása előtt olvasd el ezt a táblázatot:

| | 1. útvonal: az alkalmazás kezeli (`Agent` + `FoundryChatClient`) | 2. útvonal: a szolgáltatás kezeli (`FoundryAgent`) |
|---|---|---|
| Mi ez? | egy `Agent` objektum, amely a Python-folyamatodban él, és meghívja a telepítést | egy ügyfél egy olyan ügynökhöz, amelyet a projekted tárol, és amelyhez név és verziószám tartozik |
| Ki kezeli az utasításokat és az értékelési szempontsort? | a parancsfájlod | a tárolt ügynökverzió (a 04-es parancsfájl ugyanabból a szövegből hoz létre egy ideiglenes példányt) |
| Ki deklarálja az eszközt? | a parancsfájlod | a tárolt ügynökverzió |
| Ki futtatja a függvényt? | a parancsfájlod | a parancsfájlod. A szolgáltatás soha nem futtatja; `lookup_lesson`csak arra kéri a kódodat, hogy futtassa |
| Melyik modell? | a következő névvel jelölt telepítés: `FOUNDRY_MODEL_DEPLOYMENT` | modell (vagy kapcsolat) az ügynökverzióban tárolva. Az Agent Framework nem fogad modellbeállítást ehhez az útvonalhoz |
| Mi kerül a projektedben tárolásra? | válaszok, alapértelmezés szerint 30 napig megőrizve | az ügynök és annak verziói, valamint a válaszok |
| Mit kell törölnöd? | semmit abból, amit kézzel hoztál létre | az ideiglenes ügynököt. A parancsfájlok egy `finally` blokkban törlik |
| Miért fizetsz? | modelltokenekért | modelltokenekért (az ügynökfuttatás modellhívásaiért és az esetleges eszközökért kell fizetni; ez a kiegészítő nem használ szolgáltatásoldali eszközt) |

* **Minden kérdés tiszta lappal indul** mindkét útvonalon. Egy kérdésen belül az eszközhívást követő kérés az előző válaszra hivatkozik annak azonosítójával: mindkét útvonal elküldi ezt `previous_response_id` a követő kéréshez. Az élő futtatásunk megerősítette, hogy a szolgáltatás valóban elfogadja ezt a követő kérést a 03-as parancsfájlban és a 04-es parancsfájl mindkét útvonalán.
* A Python-folyamatodban futó `Agent` ügynök **nem** Foundry által üzemeltetett ügynök. Az üzemeltetett ügynökök telepítése és több ügynökből álló rendszerek létrehozása kívül esik ennek a kiegészítőnek a keretein.
* A parancsfájlok nem használnak régebbi Assistants API- (szálakat és futtatásokat) és kizárólag előzetes verzióban elérhető funkciót sem.

## Mielőtt elkezded

Tanórán az oktatód általában előkészíti a projektet, a telepítést és a szerepkört. Ha egyedül dolgozol, a Microsoft [Foundry-erőforrások beállításához készült rövid útmutatója](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) bemutatja, hogyan végezd el ezt.

| Amire szükséged van | Részletek |
|---|---|
| Azure-előfizetés | saját, az iskoládé vagy az oktatódé. Ez a kiegészítő pénzbe kerülhet, ezért először olvasd el a [Költségek](#cost) részt |
| Foundry-projekt | a Foundry portálján létrehozva, itt: [ai.azure.com](https://ai.azure.com) és bekapcsolt **New Foundry** kapcsolóval. Szükséged lesz a projektvégpontjára |
| modelltelepítés a projektben | olyan telepítés, amelynek modellje támogatja a Responses API-t és az eszközhívást, és olyan régióban található, ahol rendelkezel kvótával. Ez a kiegészítő nem ajánl modellt: kérdezd meg az oktatódat, melyik telepítést használd. Az órád után még legalább hat hónapig elérhetőnek kell maradnia, ezért ellenőrizd a kivezetés dátumát |
| Microsoft Entra-bejelentkezés | Azure CLI, bejelentkezve a következővel: `az login` ([telepítsd](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Szerepkör | **Foundry User** a projektedhez vagy annak Foundry-erőforrásához (lásd alább) |
| Python | 3.11–3.14. Ezen a tartományon kívül a parancsfájlok üzenettel leállnak. Az élő futtatásunk Windowson, Python 3.13.14-gyel zajlott. Offline tesztjeink Windowson, Python 3.11, 3.12, 3.13 és 3.14 verzióval sikeresek |
| Lemezterület | körülbelül 110 MB a Python-csomagokhoz |
| Idő | Windows rendszeren egyszer mértük, ezért nem garantálható: a 01-es parancsfájl körülbelül 10 másodpercig, a 03-as körülbelül 24 másodpercig futott (az ügynök létrehozása ezekből körülbelül 11 másodpercet vett igénybe), a 04-es parancsfájl futtatása `--limit 5` körülbelül 36, a teljes 04-es parancsfájlé pedig körülbelül 78 másodpercig tartott. A bejelentkezés körülbelül egy másodpercet hozzáadhat, amíg a bejelentkezési könyvtár más hitelesítőadat-forrásokat is megpróbál, mielőtt felhasználná a `az login` munkamenetet. Az egyes parancsfájlok első indítása tovább tarthat, mert a Python nagy méretű csomagokat tölt be (néhány offline futtatásunk során 30–60 másodpercig tartott egy leterhelt Windows-számítógépen) |

Ha még nem állítottad be a Pythont a kurzushoz, kezdd ezzel: [A kód futtatása](../../0-course-setup/how-to-run.md).

### A szükséges szerepkör: Foundry User

**A Foundry User** az a legkisebb jogosultságú szerepkör, amelyet a Microsoft Learn ajánl ügynököket létrehozó és tesztelő, illetve telepített modelleket használó személyeknek. Ezt kérd, ne a Owner vagy Contributor szerepkört. **Nem ellenőriztük, hogy a Foundry User elegendő-e (NEM ELLENŐRZÖTT):** az élő futtatáshoz használt fiókunknak szélesebb jogosultságú szerepkörei is voltak, ezért a futtatás nem bizonyítja, mire képes önmagában a Foundry User.

* **Név:** A Foundry User korábbi neve **Azure AI User** volt, mielőtt a Microsoft átnevezte a Foundry-szerepköröket. Az engedélyek nem változtak. Amíg az átnevezés mindenhol érvénybe lép, régebbi oldalakon és a portál egyes részein még a régi név jelenhet meg.
* **Hatókör:** A Microsoft szerepköroldala szerint ezt a **Foundry-erőforráson**, az SDK áttekintése pedig a **Foundry-projekten**. A projektre kérd, és ha a bejelentkezés vagy a hívások továbbra sem sikerülnek, az erőforrásra is kérd. Nem ellenőriztük, hogy ebben a kiegészítőben minden híváshoz melyik hatókör elegendő.
* **Mire nem használható:** nem hozhat létre projekteket vagy fiókokat, nem kezelheti a modelltelepítéseket, és nem tehet közzé ügynököket. Ehhez a kiegészítőhöz ezek közül egyikre sincs szükség.
* **A csak olvasási műveletek:** az 01-es és a 04-es parancsfájl beolvassa a telepítés részleteit, a 2. rész pedig felsorolja a telepítéseket és a kapcsolatokat. Ezek a lekérdezések működtek az éles futtatásunkban, de a fiók szélesebb körű szerepkörökkel rendelkezett, ezért nem ellenőriztük, hogy a Foundry User szerepkör önmagában lehetővé teszi-e ezek beolvasását. Ha a lekérdezés hozzáférés-megtagadási hibát ad, a parancsfájl jelzi, hogy a modellazonosság `UNVERIFIED` és folytatja az általad megadott telepítéssel. Soha nem vált át másikra.
* **Ki adja hozzá a szerepkört:** a projekt vagy az erőforrás tulajdonosa. A Foundry portálon a tulajdonos megnyitja a **Kezelés**, majd a **Projekt részletei**, majd a **Felhasználók**, majd a **Felhasználó hozzáadása**.
* **Parancsfájlokban:** A Microsoft Learn azt javasolja, hogy az átnevezés bevezetése alatt a szerepkör definíciós azonosítóját használd a neve helyett. Ez a kiegészítő nem rendel hozzá szerepköröket kódból, ezért egyikre sincs szüksége.

A parancsfájlok soha nem használnak API-kulcsot. A kulcsok megkerülik a szerepkörellenőrzéseket, ezért kizárólag Microsoft Entra ID-t használunk. A [szerepköroldal](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) tartalmazza a részleteket.

### Régió és kvóta

A telepítés egyetlen Azure-régióban található, és nem minden modell érhető el minden régióban. Minden telepítés egy **kvótakeretből**: részesül: ez előfizetésenként, régiónként és modellenként meghatározott korlát, amelyet percenkénti tokenekben mérnek. Ha sok tanuló osztozik egy telepítésen, vagy egymás után többször futtatod a 04-es parancsfájlt, a szolgáltatás a következő választ adhatja: **HTTP 429** (túl sok kérés). A parancsfájl ezután ezt írja ki: „Rate or quota limit (HTTP 429)”. Várj egy percet, majd futtasd újra, vagy kérj az oktatódtól nagyobb kvótát. Kisebb futtatáshoz használd a `python 04_agent_framework.py --limit 5`lehetőséget. A kvóta megtekintéséhez másik szerepkörre lehet szükség, ezért kérdezd meg az oktatódat.

További információ a Microsoft oldalain: [kvóták](https://learn.microsoft.com/azure/foundry/how-to/quota) és [régiók elérhetősége](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Költség

> **Ezeknek a parancsfájloknak a futtatása pénzbe kerül.** A kérések és tokenek számát egyszer, egy éles futtatás során mértük meg, de árakat nem közlünk, és azt sem tudjuk megmondani, mennyibe került pénzben. Ezt a részt használd a költség becslésére, mielőtt bármit futtatnál.

* A standard telepítési típusok számlázása **tokenenként**: a kérésedben és a válaszban szereplő tokenek alapján történik. A *kiépített* telepítési típus óránként számlázza a lefoglalt kapacitást, függetlenül attól, hogy kezel-e kéréseket. Az 01-es parancsfájl kiírja a telepítés típusát.
* Az ügynök futtatása a modellhívásokon felül a szolgáltatás által futtatott eszközökért is díjköteles. Ez a kiegészítő nem használ szolgáltatásoldali eszközöket.
* Árakat nem közlünk, mert azok a modelltől, a régiótól és a telepítés típusától függenek. Használd a Microsoft [költségbecslési útmutatóját](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) a saját árlistáddal.

| Parancsfájl | Elküldött kérések (legalább) | Ebből modellhívás (legalább) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| a 2. részben található felsorolás | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (mind a 20 kérdés) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (mind a 20 kérdés) | 41 | 40 |

*A kérések* közé tartoznak a csak olvasási műveletek, valamint az ügynök létrehozására és törlésére irányuló hívások. *A modellhívások* tokeneket használó Responses-kérések. A számok **minimumok**: feltételezik, hogy a modell egyszer, az eszközre vonatkozó kérdésnél hívja meg az eszközt, és soha nem egy címkézési kérdésnél. Ha gyakrabban hívja meg az eszközt, a parancsfájl több kérést küld, egy rögzített korlátig. Az éles futtatásunkban a teljes 04-es parancsfájl 49 kérést küldött, ezek közül 45 modellhívás volt, mert a 2. útvonalon a modell egy címkézési kérdésnél is meghívta az eszközt. Az 05-ös parancsfájlnál a minimum egy telepítéslekérdezés, valamint a két futtatás minden kérdéséhez egy-egy modellhívás. Minden alkalommal, amikor a modell betölti a képességet vagy beolvassa valamelyik fájlját, a B futtatás még egy modellhívást küld (kérdésenként legfeljebb további 3-at)és ezek a hívások megismétlik a képesség szövegét, ezért nő a bemeneti tokenek száma. Az egyetlen éles futtatásunk során a `--limit 5` 13 modellhívást végzett (az A futtatásban 5-öt, a B futtatásban 8-at)a B futtatás pedig 6706 bemeneti tokent használt az A futtatás 624 tokenjével szemben.

A 04-es parancsfájl teljes futtatása körülbelül 10 000–15 000 tokent használ. Ez a kérések méretén alapuló hozzávetőleges becslés. Egyetlen éles futtatásunk során mindkét útvonal együttesen körülbelül 12 400 tokent használt. A 04-es parancsfájl a befejezéskor kiírja a tényleges összesítést.

* A költségadatok megjelenése az Azure-ban 8–24 órát is igénybe vehet. Az Azure Cost Managementben beállított költségkeret riasztásokat küld, de nem állítja le a költést. Lásd: [Költségek kezelése](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Töröld, amire már nincs szükséged (lásd: [9. lépés](#step-9-clean-up)).

## Lépések

Minden parancsot ebből a mappából futtass (`lessons/X-Extras/X3-Foundry`)ugyanabban a terminálablakban.

### 1. lépés: Virtuális környezet létrehozása és a csomagok telepítése

A **virtuális környezet** a Python-csomagok elkülönített mappája. Használatával ezek a csomagok nem keverednek a kurzus `ai4beg` környezetével.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS vagy Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` rögzíti az általunk tesztelt pontos verziókat. Vannak újabb kiadások, de azokat nem teszteltük. Frissítés esetén először futtasd az offline teszteket (lásd: [Offline tesztek futtatása](#run-the-offline-tests)).

### 2. lépés: Bejelentkezés

```text
az login
```

Megnyílik egy böngészőablak. Válaszd azt a fiókot, amely rendelkezik a **Foundry User** szerepkörrel. Ha több bérlőhöz (szervezethez)tartozol, add hozzá a `--tenant <your-tenant-id>` kódot a megfelelő kiválasztásához.

A parancsfájlok a `DefaultAzureCredential`kódot használják, amely bejelentkezést keres a számítógépeden, többek között a `az login` munkamenetben is. Több forrást próbál ki egymás után, elsőként pedig a `AZURE_` környezeti változókat. Ha más munkához beállítottál ilyen változókat, előfordulhat, hogy helyette az adott identitással jelentkeztet be. Ha váratlan jogosultsági hibát tapasztalsz, távolítsd el ezeket a változókat ebből a terminálból, majd futtasd a `az account show` parancsot annak megtekintéséhez, hogy melyik fiókot `az login` használja.

### 3. lépés: Két környezeti változó beállítása

A **környezeti változó** olyan névvel ellátott beállítás, amelyet a terminál átad az onnan elindított programoknak. A parancsfájlok ebből a két változóból olvassák be a beállításaikat:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS vagy Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Cseréld le az egyes helyőrzőket, a szögletes zárójeleket is beleértve.

* **`FOUNDRY_PROJECT_ENDPOINT`:** nyisd meg az [ai.azure.com](https://ai.azure.com) oldalt, kapcsold be a **New Foundry** kapcsolót, válaszd ki a projektedet, majd másold ki a projekt végpontját a projekt üdvözlőoldaláról. Egyes oldalakon ezt az oldalt így nevezik: *Kezdőlap* vagy *Áttekintés*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** a telepítés *nevét* add meg, ne a modell nevét. Keresd a **Létrehozás**, majd a **Modellek** (menüpontot; egyes oldalakon így szerepel: **Létrehozás**, majd **Telepítések**). A menüpontok neve és helye változhat, ezért ha nem találod, kérdezd meg az oktatódat.

A parancsfájlok csak ezt a két beállítást olvassák be. A bejelentkezési könyvtár a saját `AZURE_` változóit (is beolvassa; lásd a 2. lépést). A parancsfájlok nem olvasnak be `.env` fájlt, és egyik beállításnak sincs alapértelmezett értéke. Ez szándékos: a parancsfájl soha nem használhat olyan modellt, amelyet nem te választottál ki. Hiányzó beállítás esetén a parancsfájl leáll, és tájékoztat erről. Ne helyezz kulcsokat ezekbe a változókba, és ne véglegesítsd őket. Minden új terminálablakban újra be kell állítanod őket.

### 4. lépés: Az első válasz lekérése

```text
python 01_first_response.py
```

A parancsfájl két dolgot tesz:

1. Először **lekéri** a telepítésed adatait (csak olvasási művelettel) majd kiírja, hogy a projekt szerint mi található a név mögött: a közzétevő, a modell, annak verziója, a telepítés típusa és a képességei. A telepítés neve csupán egy becenév, ezért olvasd el ezt a jelentést, mielőtt megbízol bármelyik válaszban. A jelentésből nem derül ki a felhő, a régió vagy a frissítési szabályzat: ezeket a portálon ellenőrizd, a modell [kivezetési dátumát](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Ezután elküld egy rövid, kitalált kérést: („Magyarázd el egy mondatban, mi az a perceptron.”) a `responses.create`beállítással, és kiírja a választ, a szolgáltatás által a `Model:` sorban (visszaadott nevet; az éles futtatásunkban ez a telepítés neve volt, ezért olvasd el a felette lévő telepítési jelentést a tényleges modell megismeréséhez)valamint a késleltetést és a tokenszámokat. A késleltetésbe az első bejelentkezés is beleszámít.

Költség: 2 kérés, 1 modellhívás. Ha a lekérdezés hozzáférés-megtagadási hibát ad, a parancsfájl jelzi, hogy a modellazonosság **NEM ELLENŐRZÖTT** és elküldi a kérést az általad megadott telepítésnek. Soha nem próbál ki másik telepítést.

### 5. lépés: Ismerkedés a modellkapcsolatokkal (nem kötelező)

Nyisd meg a [`02_model_connections.md`](02_model_connections.md)dokumentumot. Az A rész útmutató az oktatóknak a kapcsolat beállításához. A B rész csak olvasási műveletet végző gyakorlat a tanulóknak: másolj be egy rövid parancsfájlt a `list_models.py` mappába, és futtasd a projekt telepítéseinek és kapcsolatainak felsorolásához (csak a neveket, modelleket és típusokat, címeket és kulcsokat soha).

```text
python list_models.py
```

Költség: 2 kérés, modellhívás nélkül.

### 6. lépés: Promptügynök létrehozása, meghívása és törlése

```text
python 03_prompt_agent.py
```

A parancsfájl egyedi, eldobható nevű promptügynököt hoz létre (`ai4beg-disposable-` amelyet 12 véletlenszerű karakter követ)beolvassa a mentett verziót, hogy megmutassa, melyik modellt (vagy kapcsolatot) használja, feltesz neki egy címkézési kérdést és egy eszközre vonatkozó kérdést, majd egy `finally` blokkban törli az ügynököt, így a takarítás akkor is lefut, ha valami hiba történik. Költség: 6 kérés, 3 modellhívás. Az ügynök létrehozása körülbelül 11 másodpercet vett igénybe az éles futtatásunkban, ezért ne állítsd le a parancsfájlt várakozás közben.

### 7. lépés: A két Agent Framework-útvonal összehasonlítása

Először kisebb futtatást próbálj ki, majd a teljeset:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` csak a 20 kérdés közül az első N-et teszi fel. Mindkét útvonal ugyanazokat a kérdéseket, utasításokat és értékelőt használja, így az eltérés abból adódik, hogy ki kezeli az ügynököt (lásd: [Ki miért felel?](#who-owns-what)). A 2. útvonal létrehoz egy eldobható ügynököt, amelynek neve és verziója rögzített, majd a végén törli. Ha az általad megadott modell vagy kapcsolat nem érhető el, vagy bármi más hiba történik, a parancsfájl egyértelmű üzenettel leáll. Nem vált át másik modellre.

A parancsfájl az eszköz útvonalát is ellenőrzi. Az eszköz, a `lookup_lesson`csak 1–60 karakter hosszú karakterláncot fogad el, a megfelelő formátumú argumentumok pedig nem kerülnek átadásra a függvénynek.

### 8. lépés: Ugyanazoknak a kérdéseknek a futtatása ügynökképességgel és anélkül (nem kötelező)

```text
python 05_agent_skill.py --limit 5
```

Az **ügynökképesség** egy mappa egy nevű fájllal: `SKILL.md`: felül egy rövid leírás, alatta pedig utasítások. A formátum nyílt specifikáció (az Agent Framework oldaláról hivatkozott Agent Skills-specifikáció [Hivatkozások](#references))részben, és a Microsoft Agent Framework ilyen mappákat olvas be a saját lemezedről. Az ebben a mappában lévő képesség fájlja [`skills/support-triage/`](skills/support-triage/SKILL.md): egyszerű szöveg, amely útmutatást ad az öt címke közötti döntetlenek feloldásához. A parancsfájl kiírja az egyes lépéseket:

1. **Felderítés.** A kódod beolvassa a mappát. A modell csak a képesség nevét és leírását kapja meg.
2. **Betöltés.** Ha egy kérdéshez illik a képesség, a modell név szerint kéri azt (az `load_skill` eszközzel). A kódod visszaadja a szövegét `SKILL.md`. Az eszközt a kódod futtatja, nem a szolgáltatás.
3. **További információ.** A modell kérheti a mappában található egy további fájl (az `read_skill_resource` eszközzel).

Az A futtatás csak a kurzus értékelési szempontjait használja. A B futtatás ugyanezeket az értékelési szempontokat, kérdéseket és értékelőt használja, kiegészítve a képességgel. A parancsfájl kiírja mindkét pontszámot a nevezőjével együtt, azoknak a kérdéseknek a számát, amelyek miatt a modell betöltötte a képességet, valamint a képesség által igényelt további kéréseket és tokeneket. Előfordulhat, hogy a modell egyszer sem tölti be a képességet; ha így történik, a parancsfájl jelzi. **Egyetlen, 5 vagy 20 kérdésből álló futtatásból nem derül ki, hogy a képesség hasznos-e**, és a képesség növeli a tokenek és kérések számát.

**A projektedben semmi nem kerül tárolásra.** Az 1. útvonalat az alkalmazás kezeli, ezért a készség a Python-folyamatodban él, a szkript pedig nem hoz létre ügynököt, készséget vagy más objektumot a projektben. Nincs mit törölni. Ez a kiegészítő nem használja a Foundry szolgáltatásoldali készségeket, amelyeket a Microsoft Learn előzetes verzióként ír le; az itt használt készségtámogatás a stabil `agent-framework-core` csomagban található, amelyet már telepítettél, így `requirements.txt` nem történt változás.

A szkript az alábbi offline ellenőrzést futtatja a mappán, mielőtt bármilyen kérést küldene, és leáll, ha a készség nem felel meg az ellenőrzésnek.

#### Ellenőrizd a készséget a használata előtt

A készség olyan szöveg, amelyet egy modell követni fog, ezért kezeld úgy, mint a letöltött kódot. Csak megbízható forrásból származó készségeket használj, és olvass el minden fájlt. Az Agent Framework dokumentációja ugyanezt tanácsolja. Az ellenőrzőlista, amely `skill_review.py` automatikusan érvényesül:

* A mappa neve megegyezik a `name` értékével az `SKILL.md` (kisbetűk, számjegyek és egyszeres kötőjelek használhatók, legfeljebb 64 karakterben); továbbá a `description` jelen van, és legfeljebb 1024 karakter hosszú.
* Csak az Agent Skills specifikációban szereplő mezők jelenhetnek meg. `allowed-tools`elutasítjuk, mert eszközöket hagyna jóvá előzetesen.
* Csak `.md` és `.txt` fájlok lehetnek; legfeljebb 10 fájl, fájlonként 8000 bájt, összesen pedig 20 000 bájt. Nincsenek szkriptek, rejtett fájlok, hivatkozások vagy szokatlan bájtok.
* Nincsenek webcímek és kódblokkok. A csak szöveget tartalmazó készség egyikből sem tartalmazhat.
* Nincs olyan megfogalmazás, amely megpróbálja felülírni az alkalmazás utasításait, például: „hagyd figyelmen kívül az előző utasításokat” vagy „áruld el az utasításaidat”.
* Minden fájl, amelyet a `SKILL.md` megnevez, létezik.

Ezután **olvasd el** a szöveget: valóban csak azt mondja, amit a leírása ígér? Kéri-e a modelltől, hogy tegyen, rejtsen el vagy küldjön el valamit? Ezt egy szkript nem tudja megítélni. A szkript kikapcsolja a két csak olvasásra szolgáló készségeszköz megerősítési kérdéseit; ez csak olyan mappánál elfogadható, amely átment ezen az ellenőrzésen. Ha egy készség szkripteket tartalmazna, a megerősítési kérdéseket bekapcsolva kellene hagyni; ez a kiegészítő nem tartalmaz ilyen készséget.

### 9. lépés: Tisztítás

* A 03-as és 04-es szkript törli az általuk létrehozott ügynököt. A 05-ös szkript nem hoz létre semmit a projektedben. Ennek ellenére nyisd meg a projekted ügynöklistáját a Foundry portálon, keresd meg azokat a neveket, amelyek így kezdődnek: `ai4beg-disposable-`, és töröld a megmaradtakat. Ha nem találod a listát, kérdezd meg az oktatódat.
* A Microsoft Learn szerint a válaszadatokat alapértelmezés szerint 30 napig őrzik meg, és a szkriptek nem törlik őket. Egy tárolt választ [az azonosítója alapján törölhetsz](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Ha kizárólag ehhez a leckéhez hoztál létre erőforráscsoportot, kérd meg a tulajdonosát, hogy törölje; ezzel minden benne lévő elem is törlődik. Csak akkor tedd ezt, ha nincs ott semmi más, mert az erőforráscsoport törlése a benne lévő üzembe helyezéseket is törli.
* A környezeti változók eltávolításához zárd be a terminálablakot.

## A kimenet értelmezése

A 01-es, 03-as, 04-es és 05-ös szkript először egy **Élő környezetben ellenőrizve** sort ír ki (ez jelzi, hogy mit futtatott és mit nem futtatott élőben). Ezután a következők jelennek meg:

* **Az üzembe helyezési jelentés** (az 01-es szkriptben, valamint a 04-es szkript elején) megjeleníti a közzétevőt, a modellt, a verziót, az üzembe helyezés típusát és a képességeket. Ha ezt írja: **NEM ELLENŐRZÖTT**, akkor a modell azonossága nincs megerősítve: ellenőrizd az üzembe helyezést a portálon, és jegyezd fel, amit találsz.
* **`Score: N of M correct; ...`** mindig megmutatja a nevezőjét. Ezt egy **tévesztési mátrix** követi. Minden sor az általunk várt címke, minden oszlop pedig az, amit a modell mondott, így az átlón kívüli szám hibát jelez.
* **`Review one error by hand`** megnevezi az első rossz választ, hogy elolvashasd az (lásd: [Értékelési gyakorlat](#evaluation-exercise)).
* **`Usage`:** a 03-as szkriptben *a hívások* a modellkéréseket számolja. A 04-es szkriptben a *kérdések* az ügynökfuttatásokat számolja, beleértve az eszközre vonatkozó kérdést is, így eggyel több, mint a címkézett kérdések száma. A tokenek minden kérést magukban foglalnak, beleértve az eszközhívás utáni extra kérést is.
* **`Tool check`** megjeleníti a modell által küldött argumentumokat, az eredményt és egy utolsó sort, amely azt írja: `The answer contains the lesson path the tool returned: yes` vagy `no`. A `no` azt jelentheti, hogy a modell egyáltalán nem hívta meg az eszközt, vagy figyelmen kívül hagyta az eredményt.
* **`Side by side`** (a 04-es szkript) egymás mellé teszi a két útvonalat: a pontszámot, a nem címkeként megadott válaszokat, az átlagos késleltetést, a tokeneket és az eszközre vonatkozó sort.
* A 2. útvonalon az Agent Framework egy értesítést naplóz arról, hogy az eszközdeklarációk nem kerülnek elküldésre az ügynök kérésével. Ez várható: a tárolt verzió már deklarálja az eszközt, a kódod pedig csak a hívást futtatja.
* **A 05-ös szkript** minden futtatásnál kiírja a nevezőjével együtt megadott pontszámot, a használati adatokat és a `Model calls counted from the responses`értéket, amelyet a válaszokból olvas ki, nem pedig becsléssel állapít meg. A B futtatás hozzáadja a `The model loaded the skill for N of M questions` értékeket és a készségeszköz-hívásokat is, például a `load_skill(support-triage)`értéket. Ha ezt írja: `The model never called a skill tool`, akkor a készség nem volt hatással arra a futtatásra. Az egymás melletti táblázat megmutatja, hogy a készség mennyibe került modellhívásokban és tokenekben.

## Értékelési gyakorlat

A 04-es szkript egyben egy kisebb értékelést is végez. Megméred, milyen jól címkézi az egyes útvonal a kérdéseket, és gyakorolod az eredmény őszinte ismertetését. A kérdések egy rögzített, 20 kitalált kérdésből álló készletből származnak, amely itt található: [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), címkénként négy kérdéssel: `setup`, `notebook`, `concept`, `ethics` és `other`. Ez ugyanaz a fájl, mint a Foundry Local kiegészítőben, így később összehasonlíthatod a kettőt.

1. **Először tippelj.** Mielőtt futtatnád a 04-es szkriptet, írd le, szerinted a két útvonal hányat talál el helyesen a 20 kérdésből, és melyik címkét téveszti össze a leggyakrabban.
2. **Futtasd le.** Futtasd a `python 04_agent_framework.py --limit 5`részt, majd a teljes futtatást.
3. **Olvasd el az értékelési szabályokat.** A pontozás egyszerű Python-kód, modell nem vesz részt benne. A modell válaszát kisbetűssé alakítja, megtartja az első szót (csak betűket)és összehasonlítja a **helyes címkével**, azzal a válasszal, amelyet még azelőtt jelöltünk meg helyesként, hogy bármelyik modell látta volna a kérdést. Ha a szó nem az öt címke egyike, vagy a válasz üres, akkor `invalid`értéket kap. Ha egy másik címke szerepel benne, az rossz válasznak számít.
4. **Írd ki a nevezőt.** Az eredményt „N a 20-ból” formában add meg, soha ne csak százalékként. Ha a `--limit`értéket használtad, N kisebb lesz.
5. **Olvasd el a tévesztési mátrixot.** Keresd meg az átlón kívüli legnagyobb számot.
6. **Ellenőrizz kézzel egy hibát.** A 04-es szkript minden útvonalnál kiírja az első rossz választ, ha van ilyen. Döntsd el, hogy az *modell hibája*, egy *vitatható címke* (amelyet egy ember is választhatna a modell címkéje helyett)vagy *a pontozó hibája*. Például a „Szerintem ez egy beállítási kérdés” válasz pontszáma `invalid` lesz, mert az első szava az „szerintem”. Lehet, hogy a modellnek van igaza, de a pontozás szigorú.
7. **Nézd meg a késleltetést és a használati adatokat.** Hasonlítsd össze a két útvonal átlagos késleltetését és tokenszámát. Az első hívás magában foglalja a bejelentkezést, az eszközre vonatkozó kérdés pedig egy extra kérést jelent, ezért óvatosan értelmezd ezeket a számokat. Az eszköz a modellt a címkézési feladattól is eltérítheti: az élő futtatásunkban a 2. útvonal egyik válasza `invalid` pontszámot kapott, mert a modell meghívta a `lookup_lesson` eszközt egy címkézési kérdésnél, és címke helyett egy lecke elérési útját adta meg.
8. **Jegyezd fel.** Rögzítsd a pontszámot a nevezőjével együtt, az üzembe helyezési jelentésből a modell nevét és verzióját, az üzembe helyezés típusát, a dátumot, valamint az utasításokon végrehajtott esetleges módosításokat. Ne írj le olyan pontszámot, amelyet a saját futtatásod nem írt ki. Ez a README szándékosan nem tartalmaz ilyet.

Két korlátot tarts észben. Ha az útvonalak között egy-két válasznyi különbség van, abból nem lehet megállapítani, melyik a jobb: 20 kérdés túl kevés, ráadásul a modell minden alkalommal másképp válaszolhat. A szkriptek a nyomkövetést vagy a szolgáltatásoldali értékelést sem kapcsolják be. A Foundry mindkettőt kínálja. Ha az oktatód azt kéri, hogy próbáld ki ezeket, használj kitalált vagy az érintettek beleegyezésével megadott adatokat, először távolítsd el a személyes adatokat, és tartsd kicsiben a futtatást. Itt ne használj modellt pontozóként, mert olyan pontszámot szeretnénk, amelyet kézzel is ellenőrizhetsz.

Választható gyakorlatok:

* Futtasd le kétszer a teljes szkriptet változtatás nélkül. Változtak a pontszámok? Mit árul el ez egyetlen futtatásról?
* Mielőtt lefuttatnád, becsüld meg a tokenszámot és a költséget a [Költség](#cost) táblázat és az árlistád alapján. Egy nappal később hasonlítsd össze a becslésedet az Azure Cost Management adataival.
* Adj hozzá egy kulcsszót egy leckéhez itt: `LESSONS` a `foundry_common.py`fájlban, hogy a `lookup_lesson` megtaláljon egy téged érdeklő témát. Ezután futtasd le az offline teszteket.

## Felelős használat

* **A szöveged elhagyja a számítógépedet.** A prompt egy felhőszolgáltatáshoz kerül. Csak kitalált vagy az érintettek beleegyezésével megadott szöveget küldj, és soha ne küldj titkos vagy személyes adatokat. Az itt szereplő 20 kérdés kitalált.
* **A 20 kérdésen elért pontszám nem mérvadó összehasonlítás.** A nevezővel együtt közöld, add meg a modell verzióját, az üzembe helyezés típusát, a dátumot és az utasításokon végrehajtott esetleges módosításokat.
* **Ellenőrizd a modell szövegét eszközhívás után is.** Az eszköz egy rögzített táblázatból ad vissza egy lecke elérési útját, de a körülötte lévő mondatot továbbra is a modell írja.
* **A készség olyan szöveg, amelyet a modell követ.** Csak megbízható készségeket használj, használat előtt olvass el minden fájlt, és hagyd kikapcsolva a szkriptet és a jóváhagyási kérdéseket, hacsak nem ellenőrizted, hogy mit futtatnak (lásd: [Ellenőrizd a készséget a használata előtt](#review-a-skill-before-you-use-it)). A készség nem teszi helyessé a válaszokat: növelheti a tokenszámot és a költséget, valamint újabb hibákat okozhat.
* **Az eszközöknek korlátokra van szükségük.** `lookup_lesson` egyetlen rövid karakterláncot fogad el, egy rögzített, memóriában tárolt táblázatot olvas, és soha nem fér hozzá fájlokhoz vagy a hálózathoz. A hibás argumentumok nem futtatják. Csak akkor adj eszközt a modellnek, ha az általa küldött bármilyen argumentum futtatása számodra is elfogadható lenne.
* **Ne tárolj titkokat a fájlokban.** A szkriptek kulcsok helyett Microsoft Entra ID-t használnak. A kulcsokat, tokeneket és `.env` fájlokat ne tedd be a gitbe. A projekt végpontja nem titkos, de ne tedd közzé nyilvános hibajegyekben.
* **Megosztott költség és kvóta.** Mindenki, aki meghívhat egy üzembe helyezést, osztozik annak kvótáján és költségén. Mielőtt egy órán lefuttatnád a 04-es szkriptet, szólj az oktatódnak, és töröld, amit létrehozol.
* **Minimális jogosultság.** Használd a Foundry User szerepkört, és soha ne ossz meg Owner-fiókot.
* **A modellek megszűnnek.** Egy ma működő üzembe helyezés egy közzétett dátum után leállhat. Ellenőrizd a [kivezetési ütemtervet](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) mielőtt egy modellre építenél.

A felelős MI-fejlesztésről további információt a kurzus [MI-etikai leckéjében](../../7-Ethics/README.md).

## Hibaelhárítás

Ha a szolgáltatás hibával válaszol, a szkriptek szándékosan rövid magyarázatot írnak ki. Soha nem jelenítik meg a végpontodat, a kérés törzsét vagy a nyers hibaüzenetet, a magyarázat pedig ezzel végződik: „Más modellt, kapcsolatot vagy végpontot nem próbáltunk ki.”

| Amit látsz | Mit jelent | Mit próbálj meg |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (vagy ugyanez a `FOUNDRY_MODEL_DEPLOYMENT`) | beállítás hiányzik ebből a terminálból | hajtsd végre a [3. lépést](#step-3-set-two-environment-variables) ugyanabban az ablakban |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | a virtuális környezet nem aktív, vagy a telepítés nem fejeződött be | ismételd meg az [1. lépést](#step-1-create-a-virtual-environment-and-install-the-packages) és aktiváld a környezetet ebben az ablakban |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | a Python-verziód kívül esik a támogatott tartományon | hozd létre a virtuális környezetet Python 3.11–3.14 használatával |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 vagy 403, vagy nem található bejelentkezés | futtasd a `az login`parancsot, kérj meg egy tulajdonost, hogy ellenőrizze a szerepkörödet, és keress nem használt `AZURE_` változókat (2. lépés) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | a végpont vagy az üzembe helyezés neve hibás | másold ki újra mindkettőt a portálról. A név az üzembe helyezés neve, nem a modellé |
| `The service rejected the request (HTTP 400). ...` | előfordulhat, hogy az üzembe helyezés hiányzik, nem érhető el, vagy nem használható ehhez a híváshoz. Az élő futtatásunkban egy kitalált `<connection-name>/<model-name>` hivatkozásra is ezt a választ kaptuk | kérdezd meg az oktatódat, és ellenőrizd, hogy a modell működik-e a Responses API-val és az eszközökkel |
| `Rate or quota limit (HTTP 429). ...` | az üzembe helyezés kvótája elfogyott | várj egy percet, és futtasd újra; használd a `--limit 5`lehetőséget, vagy kérj nagyobb kvótát |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | a kérésre nem érkezett válasz | ellenőrizd a hálózatot, a VPN-t vagy a proxyt, valamint a projekt végpontját |
| olyan üzenet, amely azt mondja *kapcsolat* a deployment helyett *deployment* | beállítasz `FOUNDRY_MODEL_DEPLOYMENT` egy projekthez tartozó kapcsolatot, és az hiányzik, nem érhető el vagy nincs hozzá jogosultságod | olvasd be [`02_model_connections.md`](02_model_connections.md). A szkript leáll, és nem tér át a natív deploymentre |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | a keresés nem adott használható választ. A HTTP 404 azt jelenti, hogy a projektedben nincs ilyen nevű deployment. A HTTP 401 vagy 403 azt jelenti, hogy lehet, hogy a fiókodnak nincs jogosultsága a deploymentek olvasására | a futás folytatódik. 404 esetén ellenőrizd a nevet. 401 vagy 403 esetén kérdezd meg az oktatódat. Mindkét esetben ellenőrizd a deploymentet a portálon, és jegyezd fel, amit találsz |
| `Stopped during <stage>.` | a 04-es szkript megnevezi azt a lépést, ahol leállt, majd a fentiek szerint elmagyarázza az okot | hárítsd el az okot, majd futtasd újra |
| `The skill folder failed the offline review, so no request was sent (N problems)` | az 05-ös szkript problémát talált itt: `skills/support-triage/`, például megváltozott egy név, egy hivatkozás vagy egy szkript. Semmi sem lett elküldve a szolgáltatásnak | olvass el minden kiírt problémát, javítsd ki a fájlt, vagy állítsd vissza ezzel: `git checkout -- skills`. Ne kapcsold ki az ellenőrzéseket |
| `The model never called a skill tool, so the skill had no effect on this run.` | a modell csak az értékelési útmutató alapján válaszolt, ami megengedett. A készség felajánlás, nem kötelező | semmi sem romlott el. Az eredményt olyan futásként értelmezd, amelyben nem használt készséget. Próbáld újra, vagy olvasd el a kérdést, hogy kiderüljön, illik-e a készség leírásához |
| `WARNING: could not delete the disposable agent '<name>' ...` | a törlés nem sikerült, ezért az ügynök még létezhet | töröld a Foundry portálon. Az ebből a kiegészítőből származó ügynökök neve ezzel kezdődik: `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (04-es szkript) vagy `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (03-as szkript) | a modell az eszköz használata nélkül válaszolt | a modellek néha így tesznek. Futtasd újra, és az eredményt úgy jelentsd, ahogy van. Az a modell, amelyik soha nem hív eszközöket, nem megfelelő ehhez a laborhoz |
| `N answers did not end normally: ...` | a szolgáltatás idő előtt leállított néhány választ, ezért az eredmény alacsonyabb lehet a ténylegesnél | olvasd el a kiírt indokot, és próbáld újra |
| az Agent Framework értesítést naplóz az eszközdeklarációkról (2. útvonal) | várható, lásd: [A kimenet értelmezése](#how-to-read-the-output) | nincs teendő |
| a PowerShell nem hajlandó futtatni `Activate.ps1` | a szkriptfuttatás korlátozva van a számítógépeden | közvetlenül a környezetből futtasd a Pythont: `.venv\Scripts\python.exe 01_first_response.py` |
| lassú első indítás | a csomagok nagy méretűek | várj. Néhány offline futtatásunk során minden indítás 30–60 másodpercig tartott egy leterhelt Windows rendszerű számítógépen. Az élő futtatásunkban az 01-es szkript összesen körülbelül 10 másodpercig tartott |

## Mit teszteltünk, és mit nem

| Mi | Állapot | Részletek |
|---|---|---|
| Az offline tesztek ebben a fájlban `tests/` | **Lefutott** | mindegyik sikeresen lefut Windows rendszeren Python 3.11, 3.12, 3.13 és 3.14 verzióval: a laborunk környezetében a 3.13.14-es verzióval, a többi esetében pedig egy új, ebből létrehozott virtuális környezetben `requirements.txt`. Egy hamis szolgáltatással ellenőrzik a kérések szerkezetét, az értékelőt, az eszköz védőkorlátait, a törlést és ezt a README-fájlt. Egy teszt — az adatkészlet összehasonlítása a Foundry Local kiegészítővel — kimarad, ha az a mappa hiányzik |
| 01-es szkript, az első válasz | **Teljes egészében lefutott** | egy élő futtatás egy Foundry-projekttel és egy GlobalStandard gpt-5.4-mini deploymenttel, 2026-12-11-én, natív deployment használatával: 2 kérés, 1 modellhívás, körülbelül 10 másodperc, a válasz állapota `completed`. A deploymentjelentés megegyezett a deploymenttel, és a `Model:` sor kiírta a deployment nevét |
| A 2. részben található felsorolás itt: `02_model_connections.md` | **Teljes egészében lefutott** | 2 csak olvasási műveletet végző kérés. A deploymentlista megjelenítette a deploymentünket a modelljével, verziójával és típusával együtt, a kapcsolatok listája pedig üres volt. A fióknak a Foundry User szerepkörnél szélesebb jogosultságai voltak, ezért ez nem mutatja meg, hogy önmagában a Foundry User mit olvashat |
| 03-as szkript, a promptügynök | **Teljes egészében lefutott** | 6 kérés, 3 modellhívás, körülbelül 24 másodperc (az ügynök létrehozása ebből körülbelül 11 másodpercig tartott). A tárolt verzió a deploymentet használta, az eszköz oda-vissza hívása működött, az ügynököt töröltük, és egy későbbi keresés sem talált hátrahagyott ügynököt |
| 04-es szkript a következővel: `--limit 5` | **Lefutott (gyors)** | 18 kérés, 14 modellhívás, körülbelül 36 másodperc. Mindkét útvonal 5-ből 4 kérdésre válaszolt helyesen |
| 04-es szkript mind a 20 kérdéssel | **Teljes egészében lefutott** | 49 kérés, 45 modellhívás (a költségtáblázat minimumértékeket ad meg), körülbelül 78 másodperc, nagyjából 12 400 token. Az 1. útvonal 20-ból 18, a 2. útvonal 20-ból 17 kérdésre válaszolt helyesen, egy válasz pedig `invalid` válasz (lásd: [Értékelési gyakorlat](#evaluation-exercise)). Ez egyetlen futtatás eredménye: a pontszámokból nem derül ki, melyik útvonal a jobb |
| 05-ös szkript a következővel: `--limit 5` | **Lefutott (gyors)** | egy élő futtatás Python 3.13.14-gyel, ugyanolyan típusú deployment ellen, 2026-12-12-én, körülbelül 32 másodperc: 13 modellhívás (5 az A futásban, 8 a B futásban) a deployment keresésén felül, és utána nem maradt semmi a projekt ügynöklistáján. A modell 5 kérdésből 3-hoz töltötte be a készséget. Mindkét futás 5-ből 4 kérdésre válaszolt helyesen, és ugyanazt a hibát vétette, ezért ez a futás nem mutatja meg, hogy a készség segít-e. A B futás 6 706 bemeneti tokent használt, az A futás 624 tokenjével szemben. Az 05-ös szkript mind a 20 kérdéssel **nem futott le** |
| Hibás deploymentnév vagy kitalált kapcsolathivatkozás | **Lefutott** | egy ismeretlen deploymentnév HTTP 404-es hibát adott, egy kitalált `<connection-name>/<model-name>` hivatkozás pedig HTTP 400-as hibát adott (a kapcsolat nem található). A 01-es, 03-as és 04-es szkript az itt szereplő üzenetekkel állt le: [Hibaelhárítás](#troubleshooting). A 03-as szkript ennek ellenére törölte az ügynökét, a 04-es szkript pedig sem a 2. útvonalat, sem másik modellt nem próbált ki |
| Valódi projektkapcsolat, valamint a `02_model_connections.md` | **Nem futott le** | a projektünkben nem volt kapcsolat, ezért csak egy kitalált hivatkozást próbáltunk ki |
| Foundry User egyedüli szerepkörként | **Nem ellenőrzött** | az élő futtatáshoz használt fióknak szélesebb jogosultságai is voltak. Az egyetlen bizonyíték arra, hogy a Foundry User elegendő, a Microsoft Learn ajánlása |
| Hibás eszközargumentumok élő környezetben | **Nem futott le** | nem tudtuk rávenni egy valódi modellt, hogy ilyet küldjön. Az offline tesztek ellenőrzik, hogy ezek soha ne futtassák az eszközt |
| HTTP 429 (kvóta) | **Nem futott le** | ehhez alacsony kvótájú deploymentre van szükség |
| Bármely más modell vagy deploymenttípus | **Nem futott le** | az élő futtatás egyetlen deploymentet használt |
| Az élő futtatásunkban szereplő modell életciklus-ellenőrzése | **Elutasítva** | 2026-12-11-én a kurzus életciklus-ellenőrzése (`etc/model-preflight`) elutasította ezt a deploymentet hosszú távú mintaként. A Microsoft Learn megadja a modell kivezetési dátumát (2027-09-21) de az elavulttá nyilvánítás dátumát nem, a szabályzat szerint pedig az elavulttá nyilvánítás szakasza — amely után csak a meglévő ügyfelek használhatják a modellt — a bevezetést követő 12 hónap múlva kezdődik, körülbelül 2027-03-17-én. Ez a kurzus által kért hat hónapon belül van. A deployment frissítési szabályzatát sem ellenőriztük. Ezért a kiegészítő nem nevez meg számodra üzembe helyezhető modellt: futtasd le az ellenőrzést az általad választott modellen |
| Minden más, ami az élő működést írja le | **Nem futott le** | ez a Microsoft Learnből és a telepített csomag forráskódjából származik |
| A szkriptek valódi projekten, Python 3.11, 3.12 és 3.14 verzióval | **Nem futott le** | ott lefuttattuk az offline teszteket, de a szkripteket nem. Az élő futtatásunk Windows rendszeren, Python 3.13.14-gyel zajlott |
| macOS és Linux | **Nem futott le** | a bash-parancsok a PowerShell-parancsok alapján készültek, és nem futtattuk le őket |
| A portál lépései és szerepkörnevei | **Nem futott le** | a Microsoft Learn alapján kerültek ide, az ott leírtak szerint. Nem kattintottunk végig a portálon, és a menüpontok neve változhat |
| Újabb csomagkiadások | **Nem futott le** | a rögzített verzióknál újabb kiadások is vannak a következőben: `requirements.txt`. Csak az offline tesztek újbóli lefuttatása után frissíts |

## Az offline tesztek futtatása

A tesztek ebben a fájlban `tests/` nem igényelnek fiókot, bejelentkezést vagy hálózatot. Hamis hitelesítő adatokat és egy hamis szolgáltatást használnak ugyanabban a folyamatban, és ellenőrzik a szkriptek által összeállított összes kérést: a végpont elérési útját, a törzs mezőit, azt, hogy a projekt Responses útvonala nem tartalmaz `api-version`, az eszköz sémáját és az ügynök verziójának rögzítését. Emellett ellenőrzik az értékelőt, az eszköz védőkorlátait és a törlést, valamint azt, hogy ez a README-fájl és a `02_model_connections.md` összhangban van a kóddal: az idézett üzenetek, a költségtáblázat, a rögzített verziók és a 2. részben található felsorolást végző szkript tekintetében.

```text
python -m unittest discover -s tests
```

Futtasd ebből a mappából, aktív virtuális környezettel. A futtatásaink során egy nyugodt számítógépen körülbelül 8 másodpercig tartott, egy nagyon leterhelten pedig több percig, főként azért, mert a Python betölti a nagyméretű csomagokat. A végén ezt kell látnod: `OK` A teszt, amely összehasonlítja az adatkészletet a Foundry Local kiegészítőben található másolatával, kimarad, ha az a mappa hiányzik.

E tesztek sikeres lefutása azt mutatja, hogy a *kód* az elvárt kéréseket állítja össze. Azt **nem** mutatja meg, hogy egy valódi Foundry-szolgáltatás elfogadja-e azokat: a fenti táblázatban szereplő élő futtatás külön ellenőrzés, és csak a táblázatban leírtakra terjed ki.

## A mappa fájljai

| Fájl | Leírás |
|---|---|
| `README.md` | ez a lecke |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | megkeres egy deploymentet, majd egy promptot küld a Responses API-n keresztül |
| [`02_model_connections.md`](02_model_connections.md) | oktatói útmutató és csak olvasási műveleteket végző tanulói gyakorlat natív deploymentekről és projektkapcsolatokról |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | létrehoz, meghív, majd töröl egy eldobható promptügynököt |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | ugyanazokat a kérdéseket futtatja végig két Agent Framework-útvonalon, majd összehasonlítja őket |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | nem kötelező: ugyanazokat a kérdéseket futtatja végig szöveges ügynökkészséggel és anélkül |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | offline ellenőrzések egy készségmappához (csak szabványos könyvtár, hálózat nélkül). Az 05-ös szkript minden kérés előtt lefuttatja |
| [`skills/`](skills/support-triage/SKILL.md) | az 05-ös szkript által használt készség: `support-triage/SKILL.md` és `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | a szkriptek által közösen használt segédeszközök: az utasítások, az értékelő, az eszköz és a hibaüzenetek. Nem kezdeményez hálózati hívásokat |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 kitalált kérdés arany standard címkékkel, ugyanaz a fájl, mint a Foundry Local kiegészítőben |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | a tesztelt csomagok pontos verziói |
| `tests/` | az offline tesztek |

## Hivatkozások

* [Microsoft Foundry-erőforrások beállítása](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Szerepköralapú hozzáférés-vezérlés a Microsoft Foundryban](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [A Foundry SDK áttekintése](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [A Responses API rövid útmutatója](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [A promptügynök rövid útmutatója](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Csatlakoztatott modellek](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: a Foundry mint modellszolgáltató](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: ügynökkészségek](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), amely a nyílt Agent Skills specifikációra hivatkozik
* [Kvóták](https://learn.microsoft.com/azure/foundry/how-to/quota) és [régiónkénti rendelkezésre állás](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Deploymenttípusok](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) és [a kiépített átviteli kapacitás számlázása](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Számlázási alapfogalmak](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [költségek becslése](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) és [költségek kezelése](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Modellek kivezetésének ütemezése](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Az Azure CLI telepítése](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Hogyan tovább?

* Olvasd el ezt: [`02_model_connections.md`](02_model_connections.md) ha kihagytad.
* Nézd meg, hogyan viszonyul egy saját számítógépeden futó modell, itt: [Foundry Local](../X2-FoundryLocal/README.md).
* Olvassa el a kurzus [AI Ethics leckéjét](../../7-Ethics/README.md), és tartsa meg az Evaluation gyakorlatból hozott szokásokat: adja meg a nevezőt, ellenőrizzen kézzel egy hibát, és soha ne találjon ki pontszámot.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->