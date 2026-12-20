# Mudeliühendused: omapärane juurutus või ühendus teise mudeliga?

> **Kontrollitud reaalajas Foundry projektis, kus oli GlobalStandard gpt-5.4-mini juurutus, 2026-12-11**, ainult B osa jaoks: loendusskript käivitati päriselt ühe korra. **Reaalajas kontrollimata:** A osa (juhendaja juhend ja portaali juhised), tegelik projektiühendus ja ainus roll Foundry User. Vt [README.md](README.md) kogu lisamaterjali ja juhendi lõppu, et näha, mis jäi kontrollimata.

Tere tulemast! Iga selle kausta labor saadab teksti **mudelile** , mis töötab pilves. Sinu kood ei ütle kunagi „kasuta seda mudelifaili“. See nimetab midagi, mis on sinu Foundry projektis olemas, ning projekt lahendab ülejäänu. Selles juhendis selgitatakse kaht tüüpi nimesid, mida saad kasutada, ja aidatakse otsustada, milline neist on tunnis ohutu.

Juhend koosneb kahest osast:

* **A osa** on mõeldud *juhendajale*: inimesele, kes valmistab ette Foundry projekti ja otsustab, milliseid mudeleid klass kasutada võib.
* **B osa** on mõeldud *õppijale*: lühikeseks **kirjutuskaitstud** harjutuseks. Selles loetletakse, mida sinu projekt sisaldab, et saaksid kaht tüüpi nimedel vahet teha. See ei muuda midagi.

Saad lugeda B osa ka A osa tegemata ning sellelt lehelt õppimiseks ei pea sa ühtegi skripti käivitama.

## Kaks võimalust, kuidas mudel sinu koodini jõuab

Mõned sõnad, mida selles juhendis kasutatakse:

| Sõna | Tähendus siin |
|---|---|
| **juurutus** | sinu projekti Foundry ressursis olev mudeli nimega, kasutusvalmis koopia. Sinu kood kasutab juurutuse *nime*, , mille keegi valis, mitte mudeli enda nime |
| **ühendus** | projekti salvestatud link millelegi välisele, näiteks mudelile, mis on juba juurutatud mõnes teises Foundry ressursis, Azure OpenAI ressursis või lüüsi taga. Projekt talletab aadressi ja sisselogimisandmed, nii et sinu kood ei pea |
| **ulatus** | kes saab ühendust kasutada: ainult üks projekt (*projekti ulatus*)või kõik sama ressursi projektid (*ressursi ulatus*) |
| **taustateenus** | teenus, mis tegelikult käitab nime taga olevat mudelit |
| **lüüs** | teenus, mis asub ühe või mitme taustateenuse ees ja annab neile ühise aadressi. Üks näide on Azure API Management |
| **alias** | nimi, mille lüüs annab mudelile, mille juurde ta suunab. Aliase taga otsustab lüüs, milline taustateenus vastab |
| **hallatav identiteet** | identiteet, mille Azure annab sinu projektile, et see saaks kutsuda teisi Azure'i teenuseid ilma parooli või võtmeta |
| **kirjutuskaitstud** | loeb teavet ega muuda midagi |

See lisamaterjal tutvustab kõrvuti kaht teed:

| | Omapärane juurutus | Projektiühendus |
|---|---|---|
| Mis see on | sinu projekti Foundry ressursis juurutatud mudel | link mujal juba juurutatud mudelile |
| Mida määrad `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Lüüsiga ühenduse korral `<model-name>` on ühenduse jaoks valitud alias |
| `01_first_response.py` | otsib juurutuse üles (kirjutuskaitstud), väljastab selle mudeli, versiooni ja juurutustüübi ning esitab seejärel ühe küsimuse | väljastab märkuse, jätab otsingu vahele ja esitab siiski küsimuse. Kui teenus keeldub, peatub skript selle vastusega |
| `03_prompt_agent.py` ja `04_agent_framework.py` | salvestab agendis nime ja loeb selle tagasi: „kasutab mudelijuurutust '...'“ | salvestab viite ja loeb selle tagasi: „kasutab projektiühendust '...'“ (mudel '...')" |
| Kellele kuulub mudeli kogu elutsükkel | sinu Foundry ressursi omanik | sihtkoha omanik, kes võib olla teine inimene või meeskond |
| Mis võib muutuda ilma sinu sekkumiseta | kvoot ja mudeli kasutuselt kõrvaldamise kuupäev | need kaks, lisaks vahetatud võti, tühistatud luba, kustutatud juurutus või alias, mis osutab nüüd teisele mudelile |

Learn nimetab teist teed *ühendatud mudeliks* (varem öeldi *administraatoriga ühendatud mudel*). On olemas ka muud tüüpi ühendusi, näiteks ühendus otsinguteenusega, kuid neil pole selle juhendiga mingit pistmist.

## A osa: juhendaja juhend

Loe see osa läbi enne, kui ütled klassile, et nad kasutaksid ühendust. Kui soovid kasutada ainult omapärast teed, liigu edasi B osa juurde.

### A1. Alusta omapärase juurutusega

Kasuta omapärast juurutust, kui sul pole põhjust teisiti teha. Ühendus on lisatööd väärt, kui vajalik mudel on *juba* mujal juurutatud, näiteks Azure OpenAI ressursis, mida sinu organisatsioon juba käitab, või lüüsi taga, mida sinu organisatsioon haldab. Omapärane juurutus on lihtsam ja sa juhid selle kogu elutsüklit.

### A2. Loo ühendus (Ainult juhendajatele)

**Õppija skript ei tohi kunagi ühendust luua ega muuta**, ja klassi märkmik ei tohi kunagi jagatud taristut seadistada. Ühendused kuuluvad projekti ja sihtkohta haldavatele inimestele. Loo ühendus Foundry portaalis (menüüde nimed muutuvad, seega järgi jaotises Viited olevat Learn'i lehte, kui sinu menüü erineb):

1. Logi sisse aadressil <https://ai.azure.com> ja veendu, et **New Foundry** lüliti oleks sisse lülitatud.
2. Ava oma projekt ja vali **Connections**. (**Models > Connections** kuvab mudeliühendused.)
3. Vali **Add connection**, seejärel **Model**.
4. Vali allikas. Klassi jaoks hõlmab see juhend järgmisi allikaid: **Microsoft Foundry**, **Azure OpenAI** ja **AI Gateway** . Allikas **OpenAI** (OpenAI) (ühilduv aadress ja võti) ning **Serverless Model (eelversiooni)** allikas pole siin vaikimisi valik.
5. Vali **vähim vajalik ulatus**. Kasuta *projekti ulatust*, , et ühendust saaks kasutada ainult klassi projekt. Ressursi *ulatusega* ühendus on saadaval selle ressursi kõigile projektidele, sealhulgas teistele klassidele.
6. Vali **ainult mudelid või aliased, mida klass vajab.** Learn nõuab „vähemalt üht mudelit või aliast, mis toetab sinu agendi protokolli ja tööriistu“. Selle lisamaterjali puhul tähendab see Responses-protokolli ja tööriista (funktsiooni) väljakutsumist.
7. Anna oma projekti hallatavale identiteedile sihtkohale juurdepääsu õigus. Küsi sihtkoha omanikult **vähimate õigustega rolli, mis lubab ainult mudelit kutsuda**, mitte kunagi Owneri ega Contributorit. Learn'i leht ei nimeta selle sammu jaoks rolli, seega ei tee seda ka see juhend.

Kui saad valida, eelista Microsoft Entra ID-d (projekti hallatavat identiteeti) võtmele. Võti eirab rollikontrolle ja on veel üks saladus, mida tuleb kaitsta. Kui ühendus sisaldab võtit, jäta see sinna: ära kopeeri seda skripti, märkmikku, `.env` faili ega sellesse hoidlasse.

### A3. Otsusta, kas ühendus heaks kiita

Kontrolli iga rida. Kui mõni kontroll ebaõnnestub, **lükka ühendus tagasi**.

| Kontroll | Lükka tagasi, kui | Kuidas teada saada |
|---|---|---|
| Ulatus | see on klassist laiem (ressursi ulatusega ühendus, mida saavad kasutada ka ressursi teised projektid)või see asub õppijate projektist erinevas projektis | portaal kuvab ulatuse. Ava ühendus õppijate projektist |
| Sihtmärk | projekt ei pääse sihtkohale ligi või sihtkoha omanik pole andnud hallatavale identiteedile juurdepääsu | A4 testküsimus nurjub sisselogimis-, õiguste või leidmata vastusega. Ära „paranda“ seda võtmega, mida sulle pole antud |
| Protokoll | valitud mudel või alias ei toeta **Responses** protokolli, mida laborid kasutavad, või ei toeta tööriistade väljakutsumist | Learn'i enda kontroll: saada lihtne viip ja seejärel testi tööriistade väljakutsumist (A4). Lüüsiga ühenduse korral lõpeb baasaadress osaga `/openai/v1`, tee ei sisalda juurutuse nime ega `api-version` |
| Taustateenus | sa ei suuda nimetada selle taga olevat tegelikku mudelit, versiooni ja piirkonda või selle omanik ei taga mudeli kättesaadavust vähemalt kuus kuud pärast tundi | küsi sihtkoha omanikult kirjalikult. Alias või vahetatav võti võib muuta seda, milline mudel vastab, ilma et sinu projektis midagi muutuks |
| Suunamine | lüüs valib taustateenuse sinu eest (läbipaistmatu suunamine) või lülitub tõrke korral teisele mudelile | küsi suunamisreegleid. Kui võimalik on mõni taustateenus, mille olemasolu sa tõendada ei suuda, lükka ühendus tagasi |
| Hindaja | ühenduse kaudu kasutatav **mudelipõhine hindaja** (mudel, mis hindab teise mudeli vastuseid) , mille lisad hindamisharjutusse, läbib ise ühenduse, mis neid kontrolle ei läbi | selle lisamaterjali enda hindamine on lihtne Python (täpne vaste) ega vaja hindajat. Kui lisad hindaja, peab see olema kättesaadav sama kuus kuud nagu hinnatav mudel |
| Funktsioonid | labori samm vajab agendi mälu, kaitsepiirdeid, Foundry IQ-d, agendi optimeerimist, sünteetiliste andmete genereerimist, reaalajas heli või nägemisotsuse mudelit | Learn loetleb need ühendatud mudelitega mittetoetatavate funktsioonidena. Ära lisa neid klassi |

> **Edukas ühendus üksi ei tähenda mudeli heakskiitmist.** Ühendus näitab, et sinu projekt pääseb millelegi ligi. See ei ütle, milline mudel vastab, kas see mudel on veel kuue kuu pärast olemas, kes selle eest maksab ega milline kvoot kehtib. Selles juhendis ei kontrollitud ühendatud mudeli kasutustasude arvestust, seega küsi sihtkoha omanikult.

### A4. Testi eraldi üht viipa ja seejärel tööriista

Määra kaks keskkonnamuutujat nii, nagu on kirjeldatud failis [README.md](README.md), sammus 3, kuid kasuta mudelina ühenduse viidet:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Vaata väljundit kahes eraldi osas:

1. **Üks viip.** Rida `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` näitab, et agent salvestas sinu viite ja projekt tagastas selle. Järgmised read näitavad sildiga küsimust, näiteks `The agent answered 'setup', which counts as: setup`. See on üks ühenduse kaudu vastatud viip.
2. **Tööriista leping.** Read `Tool call: lookup_lesson(...)` ja `The answer contains the lesson path the tool returned: yes` näitavad, et mudel küsis funktsiooni käivitamist, sinu kood kontrollis argumente ja käivitas funktsiooni ning mudel kasutas tulemust. Mudel võib vastata lihtsale viibale, kuid tööriistakutsetega ikkagi hätta jääda, seega on see eraldi kontroll.

Kui ükskõik kumb osa nurjub, pole ühendus klassi jaoks valmis. Skript saadab umbes kolm mudelipäringut. Learn soovitab samade kahe kontrolli tegemiseks ka portaali Agent Playgroundi.

### A5. Tõrke korral peatu

Skriptid väljastavad ühe lühikese teate ja peatuvad. Teate lõpus on „Ühtegi muud mudelit, ühendust ega lõpp-punkti ei proovitud.“ Tee sama: paranda ühendus või vali teine heakskiidetud tee ning anna õppijatele teada. Ära kunagi:

* suuna skripti taustateenuse enda aadressile, sest nii möödud lüüsist ja kõigest, mida see jõustab;
* kopeeri sihtkoha võtit skripti, märkmikku või keskkonnamuutujasse;
* edasta õppija enda sisselogimistõend ühendatud mudelile või lüüsile (Learn hoiatab selle eest tööriistade puhul, mis tegutsevad kasutaja nimel, ning ükski siinsetest skriptidest seda ei tee);
* luba koodil tõrke korral vaikselt teist mudelit proovida.

Seda, millise vastuse tegelik teenus kustutatud või kättesaamatu ühenduse korral annab, pole kontrollitud. Skriptid vastavad olekukoodidele 400, 401, 403, 404 ja 429 konkreetse vihjega ning mis tahes muu HTTP-olekukoodi korral teatega „Teenus vastas HTTP-ga ...“ ja sama lõpulausega.

### A6. Lüüsid ja oma mudeli kasutamine: ainult juhendaja laiendused

Lüüs või **oma mudeli kaasatoomine** (kellegi teise majutatud mudeli kasutamine)ei kuulu õppija teekonda. Kui lisad sellise võimaluse:

* **Tõenda iga taustateenuse omadused** , mida lüüs võib kasutada: selle mudel, versioon ja piirkond, kas see kasutab Responses-protokolli ning kas toetab tööriistade väljakutsumist. Lükka tagasi läbipaistmatu suunamine, automaatne varuvalik ja kõik aliased, mida ei saa seostada nimetatud taustateenusega.
* Saada lüüsi täielik käitusaegne aadress, mitte kunagi taustateenuse oma. Responses'i puhul soovitab Learn kasutada baasaadressi, mis lõpeb osaga `/openai/v1`, ilma juurutuse nimeta teekonnas ja ilma `api-version`.
* Jäta **Serverless Model** ühendused, mis on eelversioonis, klassist välja, välja arvatud juhul, kui sinu meeskond on selle riskiga nõustunud.
* Ära koosta labori samme funktsioonile, mida ühendatud mudelid ei toeta (vt A3 viimast rida).

### A7. Mida kirja panna

Pea lühikest arvestust **väljaspool hoidlat**: kuupäev, projekti nimi (mitte selle lõpp-punkt), ühenduse nimi, allikas ja ulatus, sihtkoha omanik ning taustateenuse mudel, versioon ja piirkond *nii, nagu omanik need esitab*, kasutuselt kõrvaldamise kuupäev, testitud protokoll, väljund `03_prompt_agent.py`ja see, mida sa ei kontrollinud. Ära kunagi salvesta võtmeid, tõendeid, lõpp-punkte, rentniku või tellimuse ID-sid ega õppijate tegelikke sõnumeid.

## B osa: õppija harjutus (Kirjutuskaitstud)

Selles harjutuses loetled, mida sinu projekt sisaldab, ja selgitad välja, millised mudelid on *omapärased* ja millised töötavad *ühenduse kaudu*. Vajad seadistust failist [README.md](README.md), sammud 1–3 (paketid, sisselogimine ja keskkonnamuutujad). See skript ainult loeb `FOUNDRY_PROJECT_ENDPOINT`, nii et see töötab ka enne juurutuse valimist.

### B1. Salvesta skript

Salvesta see nimega `list_models.py` selles kaustas, faili kõrval `foundry_common.py`:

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

Sõnadega kirjeldatult teeb skript järgmist: logib sisse, kasutades `DefaultAzureCredential` (sinu `az login` seanssi), avab sinu projekti ja saadab kaks **GET** -päringut, ühe juurutuste ja teise ühenduste kohta. Kumbki loend on eraldi `try`vastuses, nii et kui ühe loendi vaatamine pole lubatud, näed ikkagi teist. Skript väljastab ühenduste nimed ja tüübid ning *ei väljasta nende kohta midagi muud*: ühenduse aadress, mandaadid ja metaandmed võivad sisaldada saladusi ning skript ei küsi teenuselt kunagi mandaate.

Käivitasime selle skripti korra päris projekti vastu. See saatis kaks `GET` päringut ja väljastas mõlemad loendid. Võrguühenduseta testid käivitavad selle ka võltsitud teenuse vastu ning kontrollivad, et see saadab ainult `GET` päringuid ega väljasta kunagi saladust.

### B2. Käivita see

```powershell
python list_models.py
```

Allolev väljund pärineb asukohas `tests/`olevast võrguühenduseta võltsitud teenusest. Nimed on testi jaoks välja mõeldud ega pärine päris projektist. Meie päris käivituses olid loendis samad veerud: üks natiivne juurutus oma mudeli, versiooni ja `GlobalStandard` tüübiga ning tühi ühenduste loend.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Väljundi lugemine

* **nimi** on see, mille sinu kood määrab väljale `FOUNDRY_MODEL_DEPLOYMENT` natiivse juurutuse korral.
* **mudel** ja **versioon** näitavad, mis sinu projekti järgi selle nime taga on. `not reported` tähendab, et projekt ei öelnud; see pole sama mis „mitte midagi“.
* **juurutuse tüüp** näitab, kuidas juurutust majutatakse ja selle eest arveldatakse. `Standard` ja `GlobalStandard` on näited.
* **ühendus** on `none (native)` natiivse juurutuse korral. Nimi tähendab, et juurutus tuleb selle ühenduse kaudu.
* **Ühendused** näitavad ainult nime ja tüüpi. Loendist ei näe, milliseid mudeleid ühendus pakub. Küsi juhendajalt või ava portaalis jaotis **Mudelid > Ühendused** .

Kaks tulemust on ootuspärased ega tähenda viga:

* `could not list: Sign-in or permission problem ...` tähendab, et sinu rollil ei pruugi olla õigust seda loendit lugeda. Kirjuta allolevasse tabelisse „juurdepääs puudub“ ja jätka. (Meie päris käivituses toimisid mõlemad loendid, kuid kontol olid laiemad rollid kui Foundry Useril, seega POLE KINNITATUD, milliste rollidega saab juurutusi või ühendusi loetleda.)
* Tühi ühenduste loend tähendab, et sinu projektil pole ühendusi.

Kõik teenuse vead, mida need skriptid selgitavad, lõpevad lausega `No other model, connection or endpoint was tried.` Mõnes sellises teates mainitakse `FOUNDRY_MODEL_DEPLOYMENT`, mida see skript ei kasuta. Eira seda osa siin.

### B4. Täida tabel ja vasta küsimustele

Kopeeri see tabel ja täida iga nähtud juurutuse kohta üks rida:

| Nimi | Natiivne või ühenduse kaudu? | Mida sisestaksin väljale `FOUNDRY_MODEL_DEPLOYMENT` | Kellele mudel kuulub? |
|---|---|---|---|
| | | | |

Seejärel vasta oma sõnadega:

1. Millised juurutused on natiivsed ja kuidas saad seda teada?
2. Kas mõne juurutuse nimes on ühendus? Mida see ütleb selle kohta, kus selle mudelit käitatakse?
3. Kummagi tee puhul, millise täpse stringi määraksid väljale `FOUNDRY_MODEL_DEPLOYMENT`, ja kust saaksid selle osad?
4. Kellele kuulub ühenduse taga olev mudel? Nimeta kaks asja, mida see omanik saaks teha nii, et sina seda enda poolel ei märkaks.

### B5. Ennusta, ära käivita

Määrad `FOUNDRY_MODEL_DEPLOYMENT` ühenduse viiteks ja käivitad seejärel `01_first_response.py`. Mida skript prindib *enne* viiba saatmist? Millist päringut see **ei** saada? Mis juhtub, kui teenus viite tagasi lükkab? Kirjuta oma ennustus üles ja kontrolli seda seejärel vastuste abil.

### Vastused juhendajatele

| Küsimus | Vastus |
|---|---|
| B4.1 | Need read, kus ühenduse veerus on kirjas `none (native)` |
| B4.2 | Nimega ühendus tähendab, et juurutus tuleb selle ühenduse kaudu, seega käitatakse mudelit sihtkohas, mitte sinu ressursis. Tühi tulemus ei tõesta midagi: me pole kontrollinud, kas teenus loetleb ühendatud mudeleid sel viisil |
| B4.3 | Natiivne: `<your-deployment-name>`Ühendus: `<connection-name>/<model-name>`Mudeli nimi või lüüsi alias pärineb juhendajalt või jaotisest **Mudelid > Ühendused** portaalis, sest loendist seda ei näe |
| B4.4 | Sihtkoha omanik. Ta võiks juurutuse kustutada, võtme asendada, projekti juurdepääsu tühistada, aliase teisele mudelile suunata või mudeli kasutuselt kõrvaldada. Tagasi lükatud päring kuvatakse veana, kuid alias, mis suunab märkamatult teisele mudelile, mitte; seepärast nõuab A3 taustsüsteemi kohta kirjalikku kinnitust |
| B5 | See prindib märkuse „`FOUNDRY_MODEL_DEPLOYMENT` looks like a project connection ('<connection-name>/<model-name>')“, mitte juurutuse nime, seega skript ei otsi seda üles ...“. See saadab **mitte ühtegi** juurutuse otsingupäringut. Seejärel saadab see viitega viiba, kasutades viidet mudelina. Kui teenus selle tagasi lükkab, prindib skript selgitatud vea ja peatub ning ütleb, et ühtegi muud mudelit, ühendust ega lõpp-punkti ei proovitud. Meie päris käivituses lükati väljamõeldud viide tagasi HTTP 400 veaga (connection not found), mis näitab, et teenus loeb kaldkriipsust vasakul oleva osa ühenduse nimena. Päris ühendust ei katsetatud |

## Mida see juhend ei kontrollinud

| Kontrollimata | Miks see oluline on |
|---|---|
| Kas projekti lõpp-punkti Responses-marsruut aktsepteerib päris `<connection-name>/<model-name>` selle otse välja kutsumisel (`01_first_response.py`) | Meie projektil polnud ühendust. Väljamõeldud viidet käsitati ühenduse nimena ja see lükati tagasi (HTTP 400), nii sellel otsemarsruudil kui ka agendi käivitamisel (`03_prompt_agent.py`). `03_prompt_agent.py` ja `04_agent_framework.py` viite salvestamine agenti, mis on dokumenteeritud kasutusviis |
| Kas ühenduse kaudu tulev juurutus esitab loendis oma ühenduse nime | SDK-l on väli `connection_name` , kuid päris loendis, mida nägime, polnud ühtegi ühendatud juurutust |
| Kustutatud või kättesaamatu ühenduse tegelik olekukood | väljamõeldud ühenduse korral saadi HTTP 400. Päris ühenduse puhul, mis on kustutatud või kättesaamatu, käsitlevad skriptid olukorda turvaliselt, kuid täpne vihje võib erineda |
| Milliste rollidega saab juurutusi ja ühendusi loetleda | B osa võib näidata `could not list` |
| Kuidas arveldatakse ühendatud mudeli kasutuse eest ja milline kvoot kehtib | küsi sihtkoha omanikult |
| Millise rolli peab sihtkoht andma projekti hallatavale identiteedile | Learn-i lehel pole ühtki rolli nimetatud |

## Viited

* [Agentide ühendatud mudelid (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Microsoft Foundry rollipõhine juurdepääsu reguleerimine (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Mudelite kasutuselt kõrvaldamise ajakava (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Millist SDK-d ja lõpp-punkti kasutada (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Tagasi lisa README-faili](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->