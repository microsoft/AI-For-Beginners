# Modellkapcsolatok: natív telepítés vagy kapcsolat egy másik modellhez?

> **Élőben ellenőrizve egy GlobalStandard gpt-5.4-mini telepítést tartalmazó Foundry-projekten, 2026-12-11**, csak a B részhez: a listázó szkript egyszer élesben futott. **Élőben nem ellenőrizve:** A rész (az oktatói útmutató és a portállépések), valódi projektkapcsolat, valamint egyedüli szerepként a Foundry User. Lásd a [README.md](README.md) a teljes kiegészítőért, és az útmutató végén azt, hogy mi maradt ellenőrizetlen.

Üdvözöljük! Ebben a mappában minden laborfeladat szöveget küld egy **modellnek** amely a felhőben fut. A kódodban soha nem az szerepel, hogy „ezt a modellfájlt használd”. Egy olyan nevet ad meg, amely létezik a Foundry-projektedben, a projekt pedig intézi a többit. Ez az útmutató elmagyarázza a használható nevek két típusát, és segít eldönteni, melyik biztonságos egy tanórán.

Két részből áll:

* **A rész** az *oktatónak*: annak, aki előkészíti a Foundry-projektet, és eldönti, hogy az osztály mely modelleket használhatja.
* **B rész** a *tanulónak*: egy rövid, **csak olvasható** feladathoz. Felsorolja, hogy mit tartalmaz a projekted, így meg tudod különböztetni a kétféle nevet. Semmit sem módosít.

A B részt az A rész elvégzése nélkül is elolvashatod, és az oldal megértéséhez semmilyen szkriptet nem kell futtatnod.

## Hogyan jut el a modell a kódodhoz? Kétféleképpen

Néhány szó, amelyet ez az útmutató használ:

| Kifejezés | Jelentése itt |
|---|---|
| **telepítés** | a projekted Foundry-erőforrásában lévő, névvel ellátott, használatra kész modellpéldány. A kódod a telepítés *nevét*, használja, amelyet valaki kiválasztott, nem pedig a modell saját nevét |
| **kapcsolat** | a projektedben tárolt hivatkozás valamire, ami azon kívül található; például egy másik Foundry-erőforrásban, egy Azure OpenAI-erőforrásban vagy egy átjáró mögött már telepített modellre. A projekt tárolja a címet és a bejelentkezési adatokat, így a kódodnak nem kell |
| **hatókör** | hogy ki használhat egy kapcsolatot: csak egyetlen projekt (*projekt hatóköre*)vagy ugyanazon erőforrás minden projektje (*erőforrás hatóköre*) |
| **háttérrendszer** | az a szolgáltatás, amely ténylegesen futtatja a modellt egy név mögött |
| **átjáró** | egy vagy több háttérrendszer előtt működő szolgáltatás, amely egyetlen címen teszi elérhetővé őket. Ilyen például az Azure API Management |
| **alias** | az a név, amelyet az átjáró a hozzá irányított modellnek ad. Az alias mögött az átjáró dönti el, melyik háttérrendszer válaszol |
| **felügyelt identitás** | az Azure által a projektednek adott identitás, amely lehetővé teszi, hogy jelszó vagy kulcs nélkül hívjon meg más Azure-szolgáltatásokat |
| **csak olvasható** | információkat olvas be, és semmit sem módosít |

Ez a kiegészítő két útvonalat mutat be egymás mellett:

| | Natív telepítés | Projektkapcsolat |
|---|---|---|
| Mi ez? | a projekted Foundry-erőforrásában telepített modell | hivatkozás egy máshol már telepített modellre |
| Mit állítasz be itt: `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Átjáró esetén a `<model-name>` a kapcsolathoz kiválasztott alias |
| `01_first_response.py` | megkeresi a telepítést (csak olvasható), kiírja a modellt, a verziót és a telepítés típusát, majd feltesz egy kérdést | kiír egy megjegyzést, kihagyja a keresést, de a kérdést így is felteszi. Ha a szolgáltatás elutasítja a kérést, a szkript leáll, és ezt a választ adja |
| `03_prompt_agent.py` és `04_agent_framework.py` | elmenti a nevet az ügynökbe, majd visszaolvassa: „az „...” modelltelepítést használja” | elmenti a hivatkozást, majd visszaolvassa: „az „...” projektkapcsolatot használja” („...” modellt)" |
| Ki felelős a modell teljes életciklusáért? | a Foundry-erőforrásod tulajdonosa | a cél tulajdonosa, aki lehet egy másik személy vagy csapat |
| Mi változhat meg anélkül, hogy bármit is tennél? | a kvóta és a modell kivezetésének dátuma | ez a kettő, valamint egy lecserélt kulcs, visszavont engedély, törölt telepítés vagy másik modellre mutató alias |

A Learn a második útvonalat így nevezi: *kapcsolt modell* (korábban ez volt a neve: *rendszergazda által kapcsolt modell*). Más típusú kapcsolatok is léteznek, például a keresési szolgáltatáshoz tartozó kapcsolat; ezek nem tartoznak az útmutató témájához.

## A rész: Oktatói útmutató

Olvasd el ezt a részt, mielőtt arra kéred az osztályt, hogy kapcsolatot használjon. Ha csak a natív útvonal érdekel, ugorj a B részhez.

### A1. Elsőként a natív telepítést válaszd

Ha nincs rá külön okod, használj natív telepítést. A kapcsolat többletmunkája akkor éri meg, ha a szükséges modellt *már* máshol telepítették; például a szervezet által már üzemeltetett Azure OpenAI-erőforrásban, vagy a szervezet által felügyelt átjáró mögött. A natív telepítés egyszerűbb, és a teljes életciklusát te irányítod.

### A2. A kapcsolat létrehozása (Csak oktatóknak)

**A tanulói szkript soha nem hozhat létre és nem módosíthat kapcsolatot**, és egy tanórai jegyzetfüzet sem konfigurálhat megosztott infrastruktúrát. A kapcsolatokat a projektet és a célt üzemeltető személyek hozzák létre. Hozz létre egyet a Foundry-portálon (a menüpontok neve változhat, ezért ha eltérnek, kövesd a Hivatkozások között szereplő Learn-oldalt):

1. Jelentkezz be itt: <https://ai.azure.com> és ellenőrizd, hogy a **New Foundry** kapcsoló be van-e kapcsolva.
2. Nyisd meg a projektet, és válaszd a **Connections**. (**Models > Connections** jeleníti meg a modellkapcsolatokat.)
3. Válaszd a **Add connection**, majd a **Model**.
4. Válaszd ki a forrást. Tanórákhoz az útmutató ezekkel foglalkozik: **Microsoft Foundry**, **Azure OpenAI** és **AI Gateway** . Az **OpenAI** forrás (OpenAI-kompatibilis cím és kulcs) és a **Serverless Model (előzetes verziójú)** forrás itt nem alapértelmezett.
5. Válaszd a **legszűkebb hatókört**. Használj *projekthatókört*, így csak az osztály projektje használhatja a kapcsolatot. Az *erőforrás-hatókörű* kapcsolat az adott erőforrás minden projektje számára elérhető, beleértve más osztályok projektjeit is.
6. Válaszd ki **csak az osztálynak szükséges modelleket vagy aliasokat.** A Learn szerint „legalább egy, az ügynök protokollját és eszközeit támogató modellt vagy aliast” kell választani. Ennél a kiegészítőnél ez a Responses protokollt és az eszközök (függvényhívási) funkcióját jelenti.
7. Adj hozzáférést a projekted felügyelt identitásának a célhoz. Kérd meg a cél tulajdonosát, hogy adja meg a **legkisebb jogosultságú szerepkört, amely csak a modell meghívását engedélyezi**, soha ne az Owner vagy a Contributor szerepkört. A Learn-oldal nem nevez meg szerepkört ehhez a lépéshez, így ez az útmutató sem teszi.

Ha választhatsz, részesítsd előnyben a Microsoft Entra ID-t (a projekt felügyelt identitását) a kulccsal szemben. A kulcs megkerüli a szerepkör-ellenőrzéseket, és egy újabb védendő titok. Ha a kapcsolat kulcsot tárol, hagyd ott: ne másold be szkriptbe, jegyzetfüzetbe, `.env` fájlba vagy ebbe a tárolóba.

### A3. Döntsd el, hogy elfogadod-e

Ellenőrizd az egyes sorokat. Ha akár egy ellenőrzés is sikertelen, **utasítsd el a kapcsolatot**.

| Ellenőrzés | Utasítsd el, ha | Így ellenőrizheted |
|---|---|---|
| Hatókör | tágabb az osztályénál (az erőforrás-hatókörű kapcsolatot az erőforrás más projektjei is használhatják), vagy a tanulók projektjétől eltérő projektben található | a portál megjeleníti a hatókört. A kapcsolatot a tanulók projektjéből nyisd meg |
| Cél | a projekt nem tudja elérni a célt, vagy a cél tulajdonosa nem adott hozzáférést a felügyelt identitásnak | az A4-ben küldött tesztkérés bejelentkezési, engedélyezési vagy nem található választ ad. Ne próbáld egy meg nem kapott kulccsal „kijavítani” |
| Protokoll | a kiválasztott modell vagy alias nem támogatja a laborfeladatokban használt **Responses** protokollt, vagy nem támogatja az eszközhívást | A Learn saját ellenőrzése: küldj egy egyszerű kérést, majd teszteld az eszközhívást (A4). Átjáró esetén az alap URL végződése `/openai/v1`, az elérési útban nincs telepítésnév, és nincs benne `api-version` |
| Háttérrendszer | nem tudod megnevezni a mögötte álló tényleges modellt, verziót és régiót, vagy a tulajdonosa nem vállalja, hogy az osztály után legalább hat hónapig elérhető marad | kérdezd meg írásban a cél tulajdonosát. Egy alias vagy egy lecserélt kulcs megváltoztathatja, hogy mi válaszol, anélkül, hogy a projektedben bármi változna |
| Útválasztás | az átjáró választja ki helyetted a háttérrendszert (átláthatatlan útválasztás) vagy hiba esetén egy másik modellre vált át | kérd el az útválasztási szabályokat. Ha akár egy olyan háttérrendszer is szóba jöhet, amelynek használatát nem tudod kizárni, utasítsd el |
| Értékelő | egy **modellalapú értékelő** (egy modell, amely egy másik modell válaszait pontozza) amelyet az értékelési feladathoz adsz hozzá, maga is olyan kapcsolaton keresztül érhető el, amely nem felel meg ezeknek az ellenőrzéseknek | ennek a kiegészítőnek a saját pontozása egyszerű Python-kód (pontos egyezés) alapján történik, így nincs szükség értékelő modellre. Ha mégis hozzáadsz egyet, annak a pontozott modellel együtt ugyanazt a hat hónapot is ki kell bírnia |
| Funkciók | egy laborfeladat ügynökmemóriát, guardrails funkciót, Foundry IQ-t, ügynökoptimalizálást, szintetikusadat-generálást, valós idejű hangot vagy látásalapú döntési modellt igényel | A Learn szerint ezek nem támogatottak kapcsolt modellekkel. Ne használd őket az osztályban |

> **A kapcsolat sikeres létrejötte önmagában nem jelenti a modell jóváhagyását.** A kapcsolat azt mutatja, hogy a projekted elér valamit. Azt nem árulja el, melyik modell válaszol, hogy az a modell hat hónap múlva is létezni fog-e, ki fizet érte, vagy melyik kvóta vonatkozik rá. Ez az útmutató nem ellenőrizte, hogyan számlázzák a kapcsolt modelleket, ezért kérdezd meg a cél tulajdonosát.

### A4. Előbb egy kérdést, majd külön az eszközt teszteld

Állítsd be a két környezeti változót a [README.md](README.md)3. lépésében leírtak szerint, de modellként a kapcsolat hivatkozását használd:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Nézd meg a kimenetet két külön részben:

1. **Egy kérdés.** A sor `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` azt mutatja, hogy az ügynök eltárolta a hivatkozásodat, és a projekt visszaadta neki. A következő sorokban látható a címkézett kérdés, például `The agent answered 'setup', which counts as: setup`. Ez egyetlen, a kapcsolaton keresztül megválaszolt kérdés.
2. **Az eszköz működése.** A sorok `Tool call: lookup_lesson(...)` és `The answer contains the lesson path the tool returned: yes` azt mutatják, hogy a modell meghívta a függvényt, a kódod ellenőrizte az argumentumokat, majd lefuttatta, a modell pedig felhasználta az eredményt. Előfordulhat, hogy egy modell egyszerű kérdésre válaszol, az eszközhívásokkal viszont nem boldogul; ezért ez külön ellenőrzés.

Ha bármelyik rész sikertelen, a kapcsolat még nem áll készen az osztály számára. A szkript körülbelül három modellkérést küld. A Learn ugyanezen két ellenőrzéshez az Agent Playground használatát is javasolja a portálon.

### A5. Hiba esetén állj meg

A szkriptek egy rövid üzenetet írnak ki, majd leállnak. Az üzenet vége: „Más modellt, kapcsolatot vagy végpontot nem próbáltunk.” Te is így járj el: javítsd ki a kapcsolatot, vagy válassz másik jóváhagyott megoldást, és tájékoztasd a tanulókat. Soha ne:

* irányítsd a szkriptet közvetlenül a háttérrendszer saját címére, mert ezzel megkerülöd az átjárót és az általa érvényesített szabályokat;
* másolj át kulcsot a célból szkriptbe, jegyzetfüzetbe vagy környezeti változóba;
* adj tovább egy tanulói bejelentkezési tokent egy kapcsolt modellnek vagy átjárónak (A Learn erre figyelmeztet a felhasználó nevében műveleteket végző eszközök esetében; az itt szereplő szkriptek egyike sem tesz ilyet);
* hagyd, hogy a kód észrevétlenül másik modellt próbáljon ki, ha az egyik nem működik.

Nem ellenőriztük, hogy a tényleges szolgáltatás mit ad vissza törölt vagy elérhetetlen kapcsolat esetén. A szkriptek a 400, 401, 403, 404 és 429 HTTP-állapotkódokra külön útmutatást adnak, más HTTP-állapotkód esetén pedig ezt írják ki: „A szolgáltatás HTTP ... választ adott.” Az üzenet vége mindkét esetben ugyanaz.

### A6. Átjárók és saját modell használata: csak oktatói kiegészítések

Az átjáró vagy a **hozd a saját modelledet** (megoldás – vagyis valaki más által üzemeltetett modell használata –)nem része a tanulói útvonalnak. Ha ilyet adsz hozzá:

* **Bizonyítsd minden háttérrendszerről,** amelyet az átjáró használhat: ellenőrizd a modelljét, verzióját és régióját, valamint azt, hogy támogatja-e a Responses protokollt és az eszközhívást. Utasítsd el az átláthatatlan útválasztást, az automatikus tartalékra váltást, valamint minden olyan aliast, amelyet nem tudsz egy megnevezett háttérrendszerhez rendelni.
* Az átjáró teljes futásidejű címét add meg, ne a háttérrendszerét. A Responses esetében a Learn szerint olyan alap URL-t kell használni, amelynek végződése `/openai/v1`, és amelynek elérési útjában nincs telepítésnév, továbbá nem tartalmaz `api-version`.
* Hagyd ki az osztályból a **Serverless Model** kapcsolatokat, amelyek előzetes verziójúak, kivéve, ha a csapatod vállalta az ezzel járó kockázatot.
* Ne építs laborfeladatokat olyan funkcióra, amelyet a kapcsolt modellek nem támogatnak (lásd az A3 utolsó sorát).

### A7. Mit jegyezz fel

Vezess rövid nyilvántartást **a tárolón kívül**: a dátumról, a projekt nevéről (ne a végpontjáról), a kapcsolat nevéről, forrásáról és hatóköréről, a cél tulajdonosáról, a háttérrendszer modelljéről, verziójáról és régiójáról *a tulajdonos közlése szerint*, a kivezetés dátumáról, a tesztelt protokollról, a `03_prompt_agent.py`kimenetéről, valamint arról, amit nem ellenőriztél. Soha ne jegyezz fel kulcsokat, tokeneket, végpontokat, bérlő- vagy előfizetésazonosítókat, illetve a tanulók valódi üzeneteit.

## B rész: Tanulói feladat (Csak olvasható)

Ebben a feladatban felsorolod a projekted tartalmát, és megállapítod, mely modellek *natívak* és melyek érhetők el *kapcsolaton keresztül*. A beállításhoz szükséged lesz a [README.md](README.md)1–3. lépéseire (a csomagokra, a bejelentkezésre és a környezeti változókra). Ez a szkript csak olvas `FOUNDRY_PROJECT_ENDPOINT`, ezért akkor is működik, ha még nem választottál telepítést.

### B1. A szkript mentése

Mentsd ezt `list_models.py` ebbe a mappába, a ... mellé `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

A parancsfájl működése szavakkal: bejelentkezik a `DefaultAzureCredential` (saját `az login` munkameneteddel), megnyitja a projektedet, és két **olvasási** kérést küld: egyet a telepítések, egyet pedig a kapcsolatok lekérésére. Mindkét lista a saját `try`elemében jelenik meg, így ha az egyik listához nincs jogosultságod, a másikat akkor is látod. Kiírja a kapcsolatok nevét és típusát, de *semmi más adatot róluk*: egy kapcsolat címe, hitelesítő adatai és metaadatai titkokat tartalmazhatnak, a parancsfájl pedig soha nem kér hitelesítő adatokat a szolgáltatástól.

Ezt a parancsfájlt egyszer egy valódi projekt ellen futtattuk. Két `GET` kérést küldött, és mindkét listát kiírta. Az offline tesztek egy hamis szolgáltatással is futtatják, és ellenőrzik, hogy csak `GET` kérést küld, és soha nem ír ki titkot.

### B2. Futtatás

```powershell
python list_models.py
```

Az alábbi kimenet az offline teszthez használt hamis szolgáltatásból származik itt: `tests/`. A nevek a teszthez kitalált nevek, nem egy valódi projektből valók. Az éles futtatásunkban a valódi lista ugyanilyen oszlopokat tartalmazott: egy natív telepítést a modelljével, verziójával és `GlobalStandard` típusával, valamint egy üres kapcsolatok listát.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. A kimenet értelmezése

* **név** az, amit a kódod a `FOUNDRY_MODEL_DEPLOYMENT` mezőbe ír egy natív telepítésnél.
* **modell** és a **verzió** azt mutatja, hogy a projekted szerint mi tartozik ehhez a névhez. `not reported` azt jelenti, hogy a projekt ezt nem közölte; ez nem ugyanaz, mint a „semmi”.
* **telepítés típusa** megmutatja, hogyan üzemeltetik és számlázzák a telepítést. `Standard` és `GlobalStandard` példák.
* **kapcsolat** natív telepítés esetén `none (native)` értéke. Egy név azt jelenti, hogy a telepítés az adott kapcsolaton keresztül érhető el.
* **A kapcsolatok** listája csak egy nevet és egy típust jelenít meg. Nem mutatja meg, hogy egy kapcsolaton keresztül mely modellek érhetők el. Kérdezd meg az oktatódat, vagy nyisd meg a portálon a **Modellek > Kapcsolatok** nézetet.

Kétféle eredmény elfogadható, és nem hiba:

* `could not list: Sign-in or permission problem ...` azt jelenti, hogy a szerepköröd nem jogosult a lista olvasására. Írd be az alábbi táblázatba, hogy „nincs jogosultság”, majd folytasd. (Az éles futtatásunkban mindkét lista működött, de a fiók a Foundry User szerepkörnél szélesebb jogosultságokkal rendelkezett, ezért NEM ELLENŐRIZTÜK, hogy mely szerepkörök listázhatnak telepítéseket vagy kapcsolatokat.)
* Az üres kapcsolatok lista azt jelenti, hogy a projektednek nincsenek kapcsolatai.

A parancsfájlok által értelmezett összes szolgáltatáshiba ezzel a mondattal végződik: `No other model, connection or endpoint was tried.` Ezen üzenetek némelyike megemlíti a `FOUNDRY_MODEL_DEPLOYMENT`kifejezést, amelyet ez a parancsfájl nem használ. Ezt a részt itt hagyd figyelmen kívül.

### B4. Töltsd ki a táblázatot, és válaszolj

Másold le ezt a táblázatot, és tölts ki egy sort minden látott telepítéshez:

| Név | Natív vagy kapcsolaton keresztüli? | Mit írnék a `FOUNDRY_MODEL_DEPLOYMENT` | Ki a modell tulajdonosa? |
|---|---|---|---|
| | | | |

Ezután válaszolj a saját szavaiddal:

1. Mely telepítések natívak, és honnan tudod?
2. Megnevez valamelyik telepítés egy kapcsolatot? Mit árul el ez arról, hogy hol fut a modellje?
3. A két útvonal közül melyik pontos karakterláncot állítanád be a `FOUNDRY_MODEL_DEPLOYMENT`mezőben, és honnan szereznéd be az egyes részeket?
4. Ki a kapcsolaton keresztül elérhető modell tulajdonosa? Nevezz meg két dolgot, amit ez a tulajdonos megtehet úgy, hogy te ezt a saját oldaladon nem vennéd észre.

### B5. Jósolj, ne futtasd le

A `FOUNDRY_MODEL_DEPLOYMENT` beállítása egy kapcsolathivatkozásra történik, majd futtatod a `01_first_response.py`parancsfájlt. Mit ír ki *azelőtt* hogy elküldené a promptot? Melyik kérést **nem** küldi el? Mi történik, ha a szolgáltatás elutasítja a hivatkozást? Írd le a jóslatodat, majd ellenőrizd a megoldókulcs alapján.

### Megoldókulcs oktatóknak

| Kérdés | Válasz |
|---|---|
| B4.1 | Azok a sorok, amelyekben a kapcsolat oszlop értéke `none (native)` |
| B4.2 | A megnevezett kapcsolat azt jelenti, hogy a telepítés azon a kapcsolaton keresztül érhető el, tehát a modell a célhelyen fut, nem a te erőforrásodban. Az üres eredmény nem bizonyít semmit: nem ellenőriztük, hogy a szolgáltatás ilyen módon listázza-e a kapcsolaton keresztül elérhető modelleket. |
| B4.3 | Natív: `<your-deployment-name>`. Kapcsolat: `<connection-name>/<model-name>`. A modell nevét vagy az átjáró álnevét az oktatótól vagy a portálon található **Modellek > Kapcsolatok** nézetből tudhatod meg, mert a lista nem jeleníti meg. |
| B4.4 | A célhely tulajdonosa. Törölheti a telepítést, lecserélheti a kulcsot, visszavonhatja a projekt hozzáférését, másik modellre irányíthat egy álnevet, vagy kivezetheti a modellt. Az elutasított kérések hibaként jelennek meg, az viszont nem, ha egy álnév észrevétlenül egy másik modellre mutat. Ezért kéri az A3, hogy írásban kérdezd meg, mi van a háttérben. |
| B5 | Kiírja a következő megjegyzést: „`FOUNDRY_MODEL_DEPLOYMENT` projektkapcsolatnak tűnik ('<connection-name>/<model-name>'), nem telepítésnév, ezért a parancsfájl nem keresi ki ...”. Ezután elküldi a **nincs** telepítéslekérdezést. Majd a hivatkozással együtt elküldi a promptot modellként. Ha a szolgáltatás elutasítja, a parancsfájl kiírja az értelmezett hibát, leáll, és közli, hogy nem próbált ki másik modellt, kapcsolatot vagy végpontot. Az éles futtatásunkban egy kitalált hivatkozást HTTP 400-as hibával utasítottak el: (a kapcsolat nem található), ami azt mutatja, hogy a szolgáltatás a perjel előtti részt kapcsolatnévként olvassa. Valódi kapcsolatot nem teszteltünk. |

## Amit ez az útmutató nem ellenőrzött

| Nem ellenőrzött | Miért fontos |
|---|---|
| Azt, hogy a projektvégponton lévő Responses útvonal elfogad-e valódi `<connection-name>/<model-name>` értéket, ha közvetlenül hívod meg (`01_first_response.py`) | a projektünknek nem volt kapcsolata. Egy kitalált hivatkozást kapcsol névként értelmezett, majd elutasított (HTTP 400-as hibával), mind ezen a közvetlen útvonalon, mind egy ügynök meghívásakor (`03_prompt_agent.py`). `03_prompt_agent.py` és `04_agent_framework.py` az ügynökben tárolja a hivatkozást, ami a dokumentált használati mód |
| Azt, hogy a kapcsolaton keresztül elérhető telepítés feltünteti-e a kapcsolat nevét a listában | az SDK-ban van egy `connection_name` mező, de a valódi listában, amelyet láttunk, nem volt kapcsolaton keresztüli telepítés |
| A törölt vagy elérhetetlen kapcsolat valódi HTTP-állapotkódját | egy kitalált kapcsolat HTTP 400-as hibát eredményezett. Ha egy valódi kapcsolatot töröltek vagy nem érhető el, a parancsfájlok biztonságosan kezelik, de a pontos hibaüzenet eltérhet |
| Azt, hogy mely szerepkörök listázhatnak telepítéseket és kapcsolatokat | A B részben megjelenhet `could not list` |
| Hogyan számlázzák a kapcsolaton keresztül elérhető modellen történő használatot, és melyik kvóta vonatkozik rá | kérdezd meg a célhely tulajdonosát |
| Azt, hogy a célhelynek melyik szerepkört kell megadnia a projekt felügyelt identitásának | a Learn oldal nem nevez meg ilyet |

## Hivatkozások

* [Kapcsolaton keresztül elérhető modellek ügynökökhöz (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Szerepköralapú hozzáférés-vezérlés a Microsoft Foundryhoz (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Modellek kivezetésének ütemezése (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Melyik SDK-t és végpontot használd (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Vissza a kiegészítő README-fájljához](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->