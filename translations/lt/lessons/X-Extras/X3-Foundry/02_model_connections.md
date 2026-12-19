# Modelių ryšiai: vietinis diegimas ar ryšys su kitu modeliu?

> **Tiesiogiai patikrinta naudojant Foundry projektą su GlobalStandard gpt-5.4-mini diegimu, 2026-12-11**, tik B daliai: sąrašo sudarymo scenarijus buvo realiai paleistas vieną kartą. **Tiesiogiai nepatikrinta:** A dalis (instruktoriaus vadovas ir portalo veiksmai), tikras projekto ryšys ir Foundry User kaip vienintelis vaidmuo. Žr. [README.md](README.md) visą papildomą medžiagą ir šio vadovo pabaigą, kur nurodyta, kas lieka nepatikrinta.

Sveiki! Kiekviena laboratorinė užduotis šiame aplanke siunčia tekstą į **modelį** kuris veikia debesyje. Jūsų kodas nenurodo „naudok šį modelio failą“. Jis nurodo tai, kas yra jūsų Foundry projekte, o visa kita sutvarko projektas. Šiame vadove paaiškinami du galimi pavadinimų tipai ir padedama nuspręsti, kurį saugu naudoti pamokoje.

Vadovą sudaro dvi dalys:

* **A dalis** skirta *instruktoriui*: asmeniui, kuris paruošia Foundry projektą ir nusprendžia, kuriuos modelius klasė gali naudoti.
* **B dalis** skirta *mokiniui*: trumpas, **tik skaitymo** pratimas. Jame išvardyta, kas yra jūsų projekte, kad galėtumėte atskirti šiuos du pavadinimų tipus. Jis nieko nekeičia.

B dalį galite skaityti neatlikę A dalies, o norint pasimokyti iš šio puslapio nereikia paleisti jokio scenarijaus.

## Du būdai, kaip modelis pasiekia jūsų kodą

Keletas šiame vadove vartojamų terminų:

| Terminas | Ką jis čia reiškia |
|---|---|
| **diegimas** | pavadintą, paruoštą naudoti modelio kopiją jūsų projekto Foundry ištekliuje. Jūsų kodas naudoja diegimo *pavadinimą*, kurį kažkas pasirinko, o ne paties modelio pavadinimą |
| **ryšys** | jūsų projekte saugomą nuorodą į išorinį objektą, pavyzdžiui, modelį, kuris jau įdiegtas kitame Foundry ištekliuje, Azure OpenAI ištekliuje arba veikia per šliuzą. Projekte saugomas adresas ir prisijungimo duomenys, todėl jūsų kodas nenurodo |
| **apimtis** | kas gali naudoti ryšį: tik vienas projektas (*projekto apimtis*)arba visi to paties ištekliaus projektai (*ištekliaus apimtis*) |
| **vidinė sistema** | paslauga, kuri iš tikrųjų vykdo modelį, pasiekiamą nurodytu pavadinimu |
| **šliuzas** | paslauga, esanti prieš vieną ar kelias vidines sistemas ir suteikianti joms vieną adresą. Azure API Management yra vienas pavyzdžių |
| **alternatyvusis pavadinimas** | pavadinimas, kurį šliuzas suteikia modeliui, į kurį nukreipia užklausas. Pagal alternatyvųjį pavadinimą šliuzas nusprendžia, kuri vidinė sistema atsakys |
| **valdoma tapatybė** | tapatybė, kurią Azure suteikia jūsų projektui, kad šis galėtų iškviesti kitas Azure paslaugas be slaptažodžio ar rakto |
| **tik skaitymo** | nuskaito informaciją ir nieko nekeičia |

Šioje papildomoje medžiagoje greta nagrinėjami du būdai:

| | Vietinis diegimas | Projekto ryšys |
|---|---|---|
| Kas tai | modelis, įdiegtas jūsų projekto Foundry ištekliuje | nuoroda į modelį, kuris jau įdiegtas kitur |
| Ką nustatote lauke `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Šliuzo atveju `<model-name>` yra ryšiui pasirinktas alternatyvusis pavadinimas |
| `01_first_response.py` | suranda diegimą (tik skaitymo), išveda jo modelį, versiją ir diegimo tipą, tada užduoda vieną klausimą | išveda pranešimą, praleidžia paiešką ir vis tiek užduoda klausimą. Jei paslauga atmeta užklausą, scenarijus sustoja ir parodo atsakymą |
| `03_prompt_agent.py` ir `04_agent_framework.py` | išsaugo pavadinimą agente ir perskaito jį atgal: „naudoja modelio diegimą „...““ | išsaugo nuorodą ir perskaito ją atgal: „naudoja projekto ryšį „...““ (modelį „...“)" |
| Kas valdo visą modelio gyvavimo ciklą | jūsų Foundry ištekliaus savininkas | paskirties vietos savininkas, kuris gali būti kitas asmuo ar komanda |
| Kas gali pasikeisti jums nieko nedarant | kvota ir modelio išėmimo iš eksploatacijos data | šie du dalykai, taip pat pakeistas raktas, atšauktas leidimas, panaikintas diegimas arba alternatyvusis pavadinimas, dabar nurodantis kitą modelį |

Learn antrąjį būdą vadina *prijungtu modeliu* (anksčiau jis vadinosi *administratoriaus prijungtu modeliu*). Yra ir kitokių ryšių, pavyzdžiui, ryšys su paieškos paslauga, tačiau jie nesusiję su šiuo vadovu.

## A dalis. Instruktoriaus vadovas

Perskaitykite šią dalį prieš nurodydami klasei naudoti ryšį. Jei norite naudoti tik vietinį būdą, pereikite prie B dalies.

### A1. Pradėkite nuo vietinio diegimo

Jei nėra priežasties elgtis kitaip, naudokite vietinį diegimą. Papildomas ryšio konfigūravimo darbas vertas pastangų, kai jums reikalingas modelis *jau* įdiegtas kitur, pavyzdžiui, jūsų organizacijos jau valdomame Azure OpenAI ištekliuje arba per jūsų organizacijos valdomą šliuzą. Vietinis diegimas paprastesnis, be to, jūs valdote visą jo gyvavimo ciklą.

### A2. Sukurkite ryšį (Tik instruktoriams)

**Mokinio scenarijus niekada neturi kurti ar keisti ryšio**, o klasės užrašinė niekada neturi konfigūruoti bendrosios infrastruktūros. Ryšius kuria projektą ir paskirties vietą valdantys asmenys. Sukurkite ryšį Foundry portale (meniu pavadinimai keičiasi, todėl jei jie skiriasi, vadovaukitės skiltyje „Nuorodos“ pateiktu Learn puslapiu):

1. Prisijunkite adresu <https://ai.azure.com> ir įsitikinkite, kad **New Foundry** jungiklis įjungtas.
2. Atidarykite projektą ir pasirinkite **Connections**. (**Models > Connections** rodo modelių ryšius.)
3. Pasirinkite **Add connection**, tada **Model**.
4. Pasirinkite šaltinį. Pamokai **Microsoft Foundry**, **Azure OpenAI** ir **AI Gateway** yra šiame vadove aptariami šaltiniai. Šaltinis **OpenAI** (suderinamas) (su OpenAI adresu ir raktu) ir šaltinis **Serverless Model ((peržiūros versija))** čia nėra numatytieji pasirinkimai.
5. Pasirinkite **mažiausią apimtį**. Naudokite *projekto apimtį*, kad ryšį galėtų naudoti tik klasės projektas. Ištekliaus apimties *ryšys* pasiekiamas visiems to ištekliaus projektams, kuriuose gali būti ir kitų klasių projektų.
6. Pasirinkite **tik tuos modelius ar alternatyviuosius pavadinimus, kurių reikia klasei.** Learn reikalauja „bent vieno modelio ar alternatyviojo pavadinimo, palaikančio jūsų agento protokolą ir įrankius“. Šioje papildomoje medžiagoje tai reiškia Responses protokolą ir įrankių (funkcijų) iškvietimą.
7. Suteikite projekto valdomai tapatybei prieigą prie paskirties vietos. Paprašykite paskirties vietos savininko suteikti **mažiausių privilegijų vaidmenį, leidžiantį tik iškviesti modelį**, niekada nesuteikite Owner ar Contributor vaidmens. Learn puslapyje šiam veiksmui nenurodomas vaidmuo, todėl jo nenurodo ir šis vadovas.

Jei galite rinktis, pirmenybę teikite Microsoft Entra ID (projekto valdomai tapatybei) o ne raktui. Raktas apeina vaidmenų patikras ir yra dar viena paslaptis, kurią reikia saugoti. Jei ryšyje yra raktas, palikite jį ten, kur yra: nekopijuokite jo į scenarijų, užrašinę, `.env` failą ar šią saugyklą.

### A3. Nuspręskite, ar jį priimti

Patikrinkite kiekvieną eilutę. Jei bent viena patikra nepraeina, **atmeskite ryšį**.

| Patikra | Atmeskite, jei | Kaip tai sužinoti |
|---|---|---|
| Apimtis | ji platesnė nei klasės (ištekliaus apimties ryšys, kurį gali naudoti kiti to ištekliaus projektai), arba jis yra kitame projekte nei mokinių projektas | portale rodoma apimtis. Atidarykite ryšį iš mokinių projekto |
| Paskirties vieta | projektas negali pasiekti paskirties vietos arba jos savininkas nesuteikė valdomai tapatybei prieigos | A4 bandomoji užklausa nepavyksta ir pateikiamas atsakymas apie prisijungimą, teises arba nerastą objektą. Nebandykite to „taisyti“ jums neduotu raktu |
| Protokolas | pasirinktas modelis ar alternatyvusis pavadinimas nepalaiko **Responses** protokolo, kurį naudoja laboratorinės užduotys, arba nepalaiko įrankių iškvietimo | Pačios Learn patikros: išsiųskite paprastą užklausą, tada išbandykite įrankių iškvietimą (A4). Šliuzo atveju bazinis URL baigiasi `/openai/v1`, URL kelyje nėra diegimo pavadinimo ir nėra `api-version` |
| Vidinė sistema | negalite įvardyti už jo esančio tikrojo modelio, versijos ir regiono arba jo savininkas neužtikrins, kad modelis bus pasiekiamas dar bent šešis mėnesius po pamokos | raštu paklauskite paskirties vietos savininko. Alternatyvusis pavadinimas arba pakeistas raktas gali pakeisti atsakantį modelį, nors jūsų projekte niekas nepasikeitė |
| Maršrutizavimas | šliuzas parenka vidinę sistemą už jus (nepermatomas maršrutizavimas) arba, vienai sistemai sutrikus, automatiškai persijungia į kitą modelį | paprašykite maršrutizavimo taisyklių. Jei įmanoma bet kuri vidinė sistema, kurios negalite patikrinti, ryšį atmeskite |
| Vertintojas | prie ryšio prijungtas **modeliu pagrįstas vertintojas** (modelis, vertinantis kito modelio atsakymus) kurį įtraukiate į vertinimo pratimą, pats pasiekiamas per ryšį, neatitinkantį šių patikrų | šioje papildomoje medžiagoje naudojamas balų skaičiavimas yra paprastas Python kodas (tikslus atitikmuo) ir jam nereikia vertintojo. Jei jį įtraukiate, jis turi būti pasiekiamas tiek pat laiko, kiek vertinamas modelis – šešis mėnesius |
| Funkcijos | laboratoriniam darbui reikia agento atminties, apsaugos priemonių, Foundry IQ, agento optimizavimo, sintetinių duomenų generavimo, tikralaikio garso arba regos sprendimų priėmimo modelio | Learn nurodo, kad šios funkcijos nepalaikomos su prijungtais modeliais. Neįtraukite jų į pamoką |

> **Vien tai, kad ryšys veikia, dar nereiškia, jog modelis patvirtintas.** Ryšys parodo, kad jūsų projektas gali pasiekti tam tikrą objektą. Jis nepasako, kuris modelis atsako, ar tas modelis dar veiks po šešių mėnesių, kas už jį moka ir kokia kvota taikoma. Šiame vadove nebuvo tikrinama, kaip apmokestinamas prijungto modelio naudojimas, todėl pasiteiraukite paskirties vietos savininko.

### A4. Atskirai patikrinkite vieną užklausą ir įrankį

Nustatykite du aplinkos kintamuosius, kaip nurodyta [README.md](README.md), 3 žingsnyje, tačiau kaip modelį naudokite ryšio nuorodą:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Peržiūrėkite išvestį, atskirai įvertindami dvi jos dalis:

1. **Viena užklausa.** Eilutė `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` rodo, kad agentas išsaugojo jūsų nuorodą ir projektas ją grąžino. Tolesnėse eilutėse rodomas klausimas su žyma, pavyzdžiui, `The agent answered 'setup', which counts as: setup`. Tai viena per ryšį atsakyta užklausa.
2. **Įrankio sąsaja.** Eilutės `Tool call: lookup_lesson(...)` ir `The answer contains the lesson path the tool returned: yes` rodo, kad modelis paprašė iškviesti funkciją, jūsų kodas patikrino argumentus ir ją paleido, o modelis panaudojo rezultatą. Modelis gali atsakyti į paprastą užklausą, bet vis tiek nesugebėti iškviesti įrankių, todėl tai yra atskira patikra.

Jei nepavyksta kuri nors dalis, ryšys klasei dar neparuoštas. Scenarijus išsiunčia maždaug tris užklausas modeliui. Learn taip pat siūlo atlikti tas pačias dvi patikras portalo Agent Playground.

### A5. Jei kažkas nepavyksta, sustokite

Scenarijai pateikia vieną trumpą pranešimą ir sustoja. Pranešimas baigiasi sakiniu „Nebuvo bandyta naudoti jokio kito modelio, ryšio ar galinio punkto.“ Elkitės taip pat: pataisykite ryšį arba pasirinkite kitą patvirtintą būdą ir informuokite mokinius. Niekada:

* nenukreipkite scenarijaus į vidinės sistemos adresą, nes taip apeinamas šliuzas ir visos jo taikomos taisyklės;
* nekopijuokite rakto iš paskirties vietos į scenarijų, užrašinę ar aplinkos kintamąjį;
* neperduokite mokinio prisijungimo prieigos rakto prijungtam modeliui ar šliuzui (Learn įspėja apie tai kalbėdama apie įrankius, veikiančius naudotojo vardu, o nė vienas čia pateiktas scenarijus taip nedaro);
* neleiskite kodui nepastebimai bandyti kito modelio, jei vienas neveikia.

Nebuvo patikrinta, ką tikroji paslauga grąžina, kai ryšys panaikintas arba nepasiekiamas. Scenarijai į 400, 401, 403, 404 ir 429 atsako konkrečia užuomina, o į bet kurią kitą HTTP būseną – pranešimu „Paslauga atsakė HTTP ...“ ir tuo pačiu baigiamuoju sakiniu.

### A6. Šliuzai ir nuosavų modelių naudojimas: tik instruktorių papildymai

Šliuzas arba **nuosavo modelio naudojimas** (kai naudojamas kieno nors kito priglobtas modelis), nėra mokinių darbo dalis. Jei tai įtraukiate:

* **Patikrinkite kiekvieną vidinę sistemą** kuria gali naudotis šliuzas: jos modelį, versiją ir regioną, ar ji palaiko Responses protokolą ir įrankių iškvietimą. Atmeskite nepermatomą maršrutizavimą, automatinį perjungimą ir bet kurį alternatyvųjį pavadinimą, kurio negalite susieti su konkrečiu vidinės sistemos pavadinimu.
* Siųskite visą šliuzo vykdymo adreso URL, niekada – vidinės sistemos adresą. Responses atveju Learn nurodo naudoti bazinį URL, kuris baigiasi `/openai/v1`, URL kelyje nenurodant diegimo pavadinimo ir nenaudojant `api-version`.
* Neleiskite **Serverless Model** ryšių, kurie dar yra peržiūros versijos, naudoti pamokoje, nebent jūsų komanda sutiko prisiimti šią riziką.
* Nekurkite laboratorinių užduočių, kurioms reikia prijungtų modelių nepalaikomos funkcijos (žr. paskutinę A3 eilutę).

### A7. Ką užsirašyti

Trumpai užfiksuokite informaciją **ne saugykloje**: datą, projekto pavadinimą (ne jo galinį punktą), ryšio pavadinimą, šaltinį ir apimtį, paskirties vietos savininką, vidinės sistemos modelį, versiją ir regioną *kaip nurodo savininkas*, išėmimo iš eksploatacijos datą, patikrintą protokolą, `03_prompt_agent.py`išvestį ir tai, ko netikrinote. Niekada neužrašykite raktų, prieigos raktų, galinių punktų, nuomotojo ar prenumeratos ID arba tikrų mokinių pranešimų.

## B dalis. Mokinio pratimas (Tik skaitymo)

Atlikdami šį pratimą išvardysite, kas yra jūsų projekte, ir išsiaiškinsite, kurie modeliai yra *vietiniai* o kurie pasiekiami per *ryšį*. Jums reikės sąrankos, aprašytos faile [README.md](README.md), 1–3 žingsniuose (paketų, prisijungimo ir aplinkos kintamųjų). Šis scenarijus tik skaito `FOUNDRY_PROJECT_ENDPOINT`, todėl jis veikia dar nepasirinkus diegimo.

### B1. Išsaugokite scenarijų

Išsaugokite tai kaip `list_models.py` šiame aplanke, šalia `foundry_common.py`:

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

Žodžiais tariant, scenarijus prisijungia naudodamas `DefaultAzureCredential` (jūsų `az login` seansą)atidaro jūsų projektą ir pateikia dvi **skaitymo** užklausas. Kiekvienas sąrašas pateikiamas atskirame `try`, todėl jei vieno sąrašo skaityti neleidžiama, vis tiek matote kitą. Scenarijus išveda ryšių pavadinimus ir tipus bei *nieko daugiau apie juos*: ryšio adresas, kredencialai ir metaduomenys gali slėpti paslapčių, o scenarijus niekada neprašo paslaugos kredencialų.

Šį scenarijų vieną kartą paleidome su tikru projektu. Jis išsiuntė dvi `GET` užklausas ir išvedė abu sąrašus. Neprisijungus atliekami testai taip pat paleidžia jį su fiktyvia paslauga ir patikrina, kad jis siunčia tik `GET` užklausas ir niekada neišveda paslapčių.

### B2. Paleiskite jį

```powershell
python list_models.py
```

Toliau pateikta išvestis gauta naudojant neprisijungus veikiantį fiktyvų objektą iš `tests/`. Testui sugalvoti pavadinimai nėra iš tikro projekto. Mūsų bandyme su veikiančia paslauga tikrajame sąraše buvo tie patys stulpeliai: vienas savasis diegimas su jo modeliu, versija ir `GlobalStandard` tipu, o ryšių sąrašas buvo tuščias.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Perskaitykite išvestį

* **pavadinimas** yra tai, ką jūsų kodas įrašo į `FOUNDRY_MODEL_DEPLOYMENT` savojo diegimo atveju.
* **modelis** ir **versija** nurodo, ką jūsų projektas laiko susietu su tuo pavadinimu. `not reported` reiškia, kad projektas to nenurodė, o tai nereiškia to paties kaip „nieko“.
* **diegimo tipas** nurodo, kaip diegiamas ir apmokestinamas diegimas. `Standard` ir `GlobalStandard` yra pavyzdžiai.
* **ryšys** yra `none (native)` savojo diegimo atveju. Pavadinimas reiškia, kad diegimas pasiekiamas per tą ryšį.
* **Ryšiai** rodo tik pavadinimą ir tipą. Sąraše nenurodoma, kokius modelius ryšys pateikia. Paklauskite dėstytojo arba portale atidarykite **Modeliai > Ryšiai** .

Du galimi rezultatai nėra klaidos:

* `could not list: Sign-in or permission problem ...` reiškia, kad jūsų vaidmuo gali neleisti skaityti šio sąrašo. Toliau pateiktoje lentelėje įrašykite „neleidžiama“ ir tęskite. (Mūsų bandyme su veikiančia paslauga abu sąrašai buvo pasiekiami, tačiau paskyrai buvo priskirti platesni vaidmenys nei „Foundry User“, todėl NEPATIKRINTA, kurie vaidmenys gali pateikti diegimų ar ryšių sąrašus.)
* Tuščias ryšių sąrašas reiškia, kad jūsų projekte nėra ryšių.

Kiekvienas šiuose scenarijuose aprašytas paslaugos klaidos pranešimas baigiasi sakiniu `No other model, connection or endpoint was tried.` Kai kuriuose iš šių pranešimų minimas `FOUNDRY_MODEL_DEPLOYMENT`, kurio šis scenarijus nenaudoja. Čia nekreipkite į tai dėmesio.

### B4. Užpildykite lentelę ir atsakykite

Nukopijuokite šią lentelę ir užpildykite po vieną eilutę kiekvienam matytam diegimui:

| Pavadinimas | Savasis ar prijungtas? | Ką įrašyčiau į `FOUNDRY_MODEL_DEPLOYMENT` | Kam priklauso modelis? |
|---|---|---|---|
| | | | |

Tada atsakykite savais žodžiais:

1. Kurie diegimai yra savieji ir kaip tai galite nustatyti?
2. Ar prie kurio nors diegimo pavadinimo nurodytas ryšys? Ką tai pasako apie tai, kur veikia jo modelis?
3. Kokią tikslią eilutę nustatytumėte `FOUNDRY_MODEL_DEPLOYMENT`, ir iš kur gautumėte kiekvieną jos dalį?
4. Kam priklauso už ryšio esantis modelis? Įvardykite du dalykus, kuriuos savininkas galėtų padaryti jums to nepastebint.

### B5. Nuspėkite, bet nepaleiskite

Nustatote `FOUNDRY_MODEL_DEPLOYMENT` į ryšio nuorodą ir tada paleidžiate `01_first_response.py`. Ką scenarijus išveda *prieš* išsiųsdamas raginimą? Kurios užklausos jis **neišsiunčia** ? Kas nutinka, jei paslauga atmeta nuorodą? Užrašykite savo prognozę, tada palyginkite ją su atsakymų raktais.

### Atsakymai dėstytojams

| Klausimas | Atsakymas |
|---|---|
| B4.1 | Eilutės, kuriose ryšio stulpelyje nurodyta `none (native)` |
| B4.2 | Nurodytas ryšys reiškia, kad diegimas pasiekiamas per tą ryšį, todėl modelis veikia paskirties vietoje, o ne jūsų ištekliuje. Tuščias rezultatas nieko neįrodo: nepatikrinome, ar paslauga prijungtus modelius pateikia tokiu būdu |
| B4.3 | Savasis: `<your-deployment-name>`. Ryšys: `<connection-name>/<model-name>`. Modelio pavadinimą arba šliuzo pseudonimą pateikia dėstytojas arba jį rasite skiltyje **Modeliai > Ryšiai** portale, nes sąraše jis nenurodytas |
| B4.4 | Paskirties vietos savininkas. Jis galėtų panaikinti diegimą, pakeisti raktą, atšaukti projekto prieigą, perkelti pseudonimą į kitą modelį arba nebenaudoti modelio. Atmesta užklausa pateikiama kaip klaida, tačiau nepastebimai į kitą modelį nukreiptas pseudonimas – ne, todėl A3 prašoma raštu nurodyti vidinę sistemą |
| B5 | Išvedamas pranešimas „`FOUNDRY_MODEL_DEPLOYMENT` panašu į projekto ryšį ('<connection-name>/<model-name>')“, o ne diegimo pavadinimą, todėl šis scenarijus jo neieško... Tada siunčiama **jokia** diegimo paieškos užklausa. Tada raginimas siunčiamas naudojant nuorodą kaip modelį. Jei paslauga ją atmeta, scenarijus išveda paaiškintą klaidą ir sustoja, nurodydamas, kad nebandė jokio kito modelio, ryšio ar galinio punkto. Mūsų bandyme su veikiančia paslauga sugalvota nuoroda buvo atmesta pateikus HTTP 400 klaidą (ryšys nerastas), o tai rodo, kad paslauga dalį prieš pasvirąjį brūkšnį laiko ryšio pavadinimu. Tikras ryšys nebuvo išbandytas |

## Ko šiame vadove nepavyko patikrinti

| Nepatikrinta | Kodėl tai svarbu |
|---|---|
| Ar „Responses“ maršrutas projekto galiniame punkte priima tikrą `<connection-name>/<model-name>` jį iškvietus tiesiogiai (`01_first_response.py`) | mūsų projekte ryšio nebuvo. Sugalvota nuoroda buvo laikoma ryšio pavadinimu ir atmesta (HTTP 400 klaida), tiek šiame tiesioginiame maršrute, tiek iškvietus agentą (`03_prompt_agent.py`). `03_prompt_agent.py` ir `04_agent_framework.py` nuorodą išsaugoti agente – tai dokumentuose nurodytas naudojimo būdas |
| Ar prijungtas diegimas sąraše nurodo savo ryšio pavadinimą | SDK turi `connection_name` laukelį, tačiau tikrajame mūsų matytame sąraše prijungtų diegimų nebuvo |
| Tikrasis panaikinto arba nepasiekiamo ryšio būsenos kodas | Sugalvotas ryšys grąžino HTTP 400 klaidą. Jei tikras ryšys būtų panaikintas arba nepasiekiamas, scenarijai tai saugiai apdorotų, tačiau tikslus paaiškinimas gali skirtis |
| Kurie vaidmenys gali pateikti diegimų ir ryšių sąrašus | B dalyje gali būti rodoma `could not list` |
| Kaip apmokestinamas prijungto modelio naudojimas ir kokia kvota taikoma | klauskite paskirties vietos savininko |
| Kokį vaidmenį paskirties vieta turi suteikti projekto valdomai tapatybei | „Learn“ puslapyje toks vaidmuo nenurodytas |

## Nuorodos

* [Prijungti agentų modeliai („Learn“)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [„Microsoft Foundry“ vaidmenimis pagrįsta prieigos kontrolė („Learn“)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Modelių nebenaudojimo tvarkaraštis („Learn“)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Kurį SDK ir galinį punktą naudoti („Learn“)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Grįžti į papildomos medžiagos README](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->