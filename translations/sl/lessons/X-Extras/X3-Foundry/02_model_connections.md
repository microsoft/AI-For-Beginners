# Povezave z modeli: izvorna uvedba ali povezava z drugim modelom?

> **Preverjeno v živo v projektu Foundry z uvedbo GlobalStandard gpt-5.4-mini, 11. 12. 2026**, samo za Del B: skript za izpis seznama je bil enkrat dejansko zagnan. **Ni preverjeno v živo:** Del A (vodnik za inštruktorja in koraki na portalu), resnična povezava projekta in Foundry User kot edina vloga. Glejte [README.md](README.md) za celotno dodatno gradivo; na koncu tega vodnika je navedeno, kaj ostaja nepreverjeno.

Dobrodošli! Vsaka vaja v tej mapi pošlje besedilo **modelu** ki deluje v oblaku. Vaša koda nikoli ne reče »uporabi to datoteko modela«. Poimenuje nekaj, kar obstaja v vašem projektu Foundry, projekt pa poskrbi za vse ostalo. Ta vodnik pojasnjuje dve vrsti imen, ki ju lahko uporabite, in vam pomaga odločiti, katera je varna za pouk.

Ima dva dela:

* **Del A** je namenjen *inštruktorju*: osebi, ki pripravi projekt Foundry in odloči, katere modele lahko uporablja razred.
* **Del B** je namenjen *udeležencu*: kratki **samo za branje** vaji. Navaja, kaj vsebuje vaš projekt, da boste lahko razlikovali med obema vrstama imen. Ničesar ne spreminja.

Del B lahko preberete, ne da bi opravili Del A, za učenje iz te strani pa vam ni treba zagnati nobenega skripta.

## Dva načina, kako model doseže vašo kodo

Nekaj izrazov, uporabljenih v tem vodniku:

| Izraz | Kaj pomeni v tem vodniku |
|---|---|
| **uvedba** | poimenovana, pripravljena kopija modela v viru Foundry vašega projekta. Vaša koda uporablja *ime*, ki ga je izbral nekdo drug, ne pa lastnega imena modela |
| **povezava** | povezava, shranjena v vašem projektu, do nečesa zunaj njega, na primer do modela, ki je že uveden v drugem viru Foundry, viru Azure OpenAI ali za prehodom. Projekt hrani naslov in podatke za prijavo, zato vaša koda ne |
| **obseg** | kdo lahko uporablja povezavo: samo en projekt (*obseg projekta*), ali vsi projekti v istem viru (*obseg vira*) |
| **zaledni sistem** | storitev, ki dejansko izvaja model za nekim imenom |
| **prehod** | storitev pred enim ali več zalednimi sistemi, ki jim dodeli en sam naslov. Azure API Management je en primer |
| **vzdevek** | ime, ki ga prehod dodeli modelu, na katerega usmerja zahteve. Pri vzdevku prehod odloča, kateri zaledni sistem bo odgovoril |
| **upravljana identiteta** | identiteta, ki jo Azure dodeli vašemu projektu, da lahko kliče druge storitve Azure brez gesla ali ključa |
| **samo za branje** | bere podatke in ničesar ne spreminja |

To dodatno gradivo vzporedno predstavi dve poti:

| | Izvorna uvedba | Povezava projekta |
|---|---|---|
| Kaj je to | model, uveden v viru Foundry vašega projekta | povezava do modela, ki je že uveden drugje |
| Kaj nastavite v `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Pri prehodu je `<model-name>` vzdevek, izbran za povezavo |
| `01_first_response.py` | poišče uvedbo (samo za branje), izpiše njen model, različico in vrsto uvedbe, nato pa zastavi eno vprašanje | izpiše opombo, preskoči iskanje in vseeno zastavi vprašanje. Če storitev zahtevo zavrne, se skript ustavi in izpiše odgovor |
| `03_prompt_agent.py` in `04_agent_framework.py` | shrani ime v posrednika ter ga prebere nazaj: »uporablja uvedbo modela '...'« | shrani sklic in ga prebere nazaj: »uporablja povezavo projekta '...'« (model '...')" |
| Kdo upravlja celoten življenjski cikel modela | lastnik vašega vira Foundry | lastnik cilja, ki je lahko druga oseba ali ekipa |
| Kaj se lahko spremeni, ne da bi vi karkoli naredili | kvota in datum ukinitve modela | oboje našteto, poleg tega pa še zamenjan ključ, preklicano dovoljenje, izbrisana uvedba ali vzdevek, ki zdaj kaže na drug model |

Learn drugo pot imenuje *povezani model* (prej se je imenoval *model, povezan s skrbniškim računom*). Obstajajo tudi druge vrste povezav, na primer povezava s storitvijo za iskanje, vendar nimajo nobene zveze s tem vodnikom.

## Del A: Vodnik za inštruktorje

Ta del preberite, preden razredu naročite, naj uporabi povezavo. Če vas zanima samo izvorna pot, preskočite na Del B.

### A1. Najprej uporabite izvorno uvedbo

Uporabite izvorno uvedbo, razen če imate razlog za drugačno izbiro. Dodatno delo s povezavo se splača, kadar je model, ki ga potrebujete, *že* uveden drugje, na primer v viru Azure OpenAI, ki ga vaša organizacija že uporablja, ali za prehodom, ki ga nadzira vaša organizacija. Izvorna uvedba je preprostejša, njen celoten življenjski cikel pa nadzorujete sami.

### A2. Ustvarite povezavo (Samo za inštruktorje)

**Skript udeleženca ne sme nikoli ustvariti ali spremeniti povezave**, in zvezek za pouk ne sme nikoli konfigurirati skupne infrastrukture. Povezave so v pristojnosti oseb, ki upravljajo projekt in cilj. Ustvarite jo na portalu Foundry (imena menijev se spreminjajo, zato sledite strani Learn v razdelku Viri, če so pri vas drugačna):

1. Prijavite se v <https://ai.azure.com> in preverite, ali je preklopni gumb **New Foundry** vklopljen.
2. Odprite svoj projekt in izberite **Povezave**. (**Modeli > Povezave** prikaže povezave z modeli.)
3. Izberite **Dodaj povezavo**, nato **Model**.
4. Izberite vir. Za pouk so zajeti viri **Microsoft Foundry**, **Azure OpenAI** in **AI Gateway** v tem vodniku. Vir **OpenAI** (naslov, združljiv z OpenAI, in ključ) (naslov, združljiv z OpenAI, in ključ) in vir **Serverless Model (v predogledu)** tukaj nista privzeti možnosti.
5. Izberite **najmanjši obseg**. Uporabite *obseg projekta*, da lahko povezavo uporablja samo projekt razreda. Povezava z *obsegom vira* je na voljo vsem projektom v tem viru, med katerimi so lahko tudi drugi razredi.
6. Izberite **samo modele ali vzdevke, ki jih razred potrebuje.** Learn zahteva »vsaj en model ali vzdevek, ki podpira protokol in orodja vašega posrednika«. Za to dodatno gradivo to pomeni protokol Responses in klicanje orodij s funkcijo (funkcije) klicanje.
7. Upravljani identiteti projekta dodelite dostop do cilja. Lastnika cilja prosite za **vlogo z najmanjšimi potrebnimi dovoljenji, ki dovoljuje samo klicanje modela**, nikoli vlogi Owner ali Contributor. Stran Learn za ta korak ne navaja vloge, zato je tudi ta vodnik ne navaja.

Če lahko izbirate, dajte prednost ID-ju Microsoft Entra (upravljani identiteti projekta) pred ključem. Ključ zaobide preverjanje vlog in je še ena skrivnost, ki jo je treba varovati. Če povezava vsebuje ključ, ga pustite tam, kjer je: ne kopirajte ga v skript, zvezek, `.env` datoteko ali ta repozitorij.

### A3. Odločite se, ali boste povezavo sprejeli

Preverite vsako vrstico. Če katero koli preverjanje ni uspešno, **zavrnite povezavo**.

| Preverjanje | Zavrnite jo, kadar | Kako to ugotovite |
|---|---|---|
| Obseg | je širši od obsega razreda (gre za povezavo z obsegom vira, ki jo lahko uporabljajo drugi projekti v tem viru), ali pa je v drugem projektu kot projekt udeležencev | portal prikazuje obseg. Povezavo odprite v projektu udeležencev |
| Cilj | projekt ne more dostopati do cilja ali pa lastnik cilja upravljani identiteti ni odobril dostopa | preskusni poziv v A4 se konča z odgovorom o prijavi, dovoljenjih ali manjkajočem viru. Težave ne »odpravljajte« s ključem, ki vam ni bil izročen |
| Protokol | izbrani model ali vzdevek ne podpira protokola **Responses** ki ga uporabljajo vaje, ali pa ne podpira klicanja orodij | Learn priporoča lastno preverjanje: pošljite preprost poziv in nato preskusite klicanje orodij (A4). Pri prehodu se osnovni URL konča z `/openai/v1`, na poti pa ni imena uvedbe in ni `api-version` |
| Zaledni sistem | ne morete navesti pravega modela, različice in regije v ozadju ali pa njegov lastnik ne bo zagotovil njegove razpoložljivosti vsaj šest mesecev po pouku | lastnika cilja vprašajte pisno. Vzdevek ali ključ, ki ga zamenjajo, lahko spremeni odgovor, ne da bi se v vašem projektu karkoli spremenilo |
| Usmerjanje | prehod namesto vas izbere zaledni sistem (nepregledno usmerjanje) ali ob napaki preklopi na drug model | zahtevajte pravila usmerjanja. Če je mogoč kateri koli zaledni sistem, ki ga ne morete preveriti, povezavo zavrnite |
| Ocenjevalnik | ocenjevalnik, ki temelji na **modelu** (model, ki ocenjuje odgovore drugega modela) ki ga dodate v vajo vrednotenja, je sam dosegljiv prek povezave, ki ne prestane teh preverjanj | ocena v tem dodatnem gradivu se izračuna z običajno kodo Python (natančno ujemanje) in ne potrebuje ocenjevalnika. Če ga dodate, mora biti na voljo enakih šest mesecev kot model, ki ga ocenjuje |
| Funkcije | korak laboratorijske vaje potrebuje pomnilnik posrednika, zaščitne ukrepe, Foundry IQ, optimizacijo posrednika, ustvarjanje sintetičnih podatkov, zvok v realnem času ali model za odločanje na podlagi vida | Learn navaja, da te funkcije niso podprte pri povezanih modelih. Ne vključite jih v pouk |

> **Sama uspešna povezava še ne pomeni, da je model odobren.** Povezava pokaže, da lahko vaš projekt nekaj doseže. Ne pove pa, kateri model odgovarja, ali bo ta model še obstajal čez šest mesecev, kdo ga plačuje ali katera kvota velja. Ta vodnik ni preveril, kako se obračuna uporaba povezanega modela, zato vprašajte lastnika cilja.

### A4. Ločeno preskusite en poziv in nato orodje

Nastavite spremenljivki okolja, kot je opisano v [README.md](README.md), 3. korak, vendar kot model uporabite sklic na povezavo:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Oglejte si izhod v dveh ločenih delih:

1. **En poziv.** Vrstica `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` pokaže, da je posrednik shranil vaš sklic in vam ga je projekt vrnil. Naslednje vrstice prikazujejo označeno vprašanje, na primer `The agent answered 'setup', which counts as: setup`. To je odgovor na en poziv prek povezave.
2. **Pogodba orodja.** Vrstici `Tool call: lookup_lesson(...)` in `The answer contains the lesson path the tool returned: yes` pokažeta, da je model zahteval funkcijo, vaša koda je preverila argumente in jo zagnala, model pa je uporabil rezultat. Model lahko odgovori na običajen poziv, pri klicih orodij pa vseeno odpove, zato je to ločeno preverjanje.

Če kateri koli del ne uspe, povezava še ni pripravljena za pouk. Skript pošlje približno tri zahteve modelu. Learn za enaki preverjanji priporoča tudi Agent Playground na portalu.

### A5. Če gre kaj narobe, se ustavite

Skripti izpišejo eno kratko sporočilo in se ustavijo. Sporočilo se konča z »Noben drug model, povezava ali končna točka ni bil preizkušen.« Enako ravnajte tudi vi: popravite povezavo ali izberite drugo odobreno pot in obvestite udeležence. Nikoli ne:

* usmerjajte skripta neposredno na naslov zalednega sistema, saj s tem obidete prehod in vse, kar ta uveljavlja;
* kopirajte ključa s cilja v skript, zvezek ali spremenljivko okolja;
* posredujte žetona za prijavo udeleženca povezanemu modelu ali prehodu (Learn na to opozarja pri orodjih, ki delujejo v imenu uporabnika, vendar tega ne počne noben od tukajšnjih skriptov);
* dovolite, da koda ob napaki potiho poskusi z drugim modelom.

Ni preverjeno, kaj dejanska storitev vrne za izbrisano ali nedosegljivo povezavo. Skripti za odgovore 400, 401, 403, 404 in 429 izpišejo posebno namigovalno sporočilo, pri vseh drugih kodah stanja HTTP pa »Storitev je odgovorila s HTTP ...« in enak zaključni stavek.

### A6. Prehodi in modeli po lastni izbiri: samo razširitve za inštruktorje

Prehod ali **uporaba lastnega modela** (z uporabo modela, ki ga gosti nekdo drug)ni del poti za udeležence. Če ga dodate:

* **Preverite vsak zaledni sistem** ki ga lahko uporabi prehod: njegov model, različico in regijo, ali podpira protokol Responses in klicanje orodij. Zavrnite nepregledno usmerjanje, samodejni preklop in vsak vzdevek, ki ga ne morete povezati z imenovanim zalednim sistemom.
* Pošljite celoten izvajalni naslov prehoda, nikoli naslova zalednega sistema. Learn za Responses pravi, da uporabite osnovni URL, ki se konča z `/openai/v1`, brez imena uvedbe na poti in brez `api-version`.
* Izključite povezave **Serverless Model** ki so v predogledu, iz pouka, razen če se je vaša ekipa strinjala s tem tveganjem.
* Korakov laboratorijske vaje ne zasnujte na funkciji, ki je povezani modeli ne podpirajo (glejte zadnjo vrstico razdelka A3).

### A7. Kaj zapisati

Vodite kratek zapis **zunaj repozitorija**: zapišite datum in ime projekta (ne pa njegove končne točke), ime, vir in obseg povezave, lastnika cilja, model zalednega sistema, različico in regijo *kot jih navede lastnik*, datum ukinitve, preskušeni protokol, izhod `03_prompt_agent.py`in kaj niste preverili. Nikoli ne zapisujte ključev, žetonov, končnih točk, ID-jev najemnika ali naročnine ali resničnih sporočil udeležencev.

## Del B: Vaja za udeležence (Samo za branje)

V tej vaji izpišete, kaj vsebuje vaš projekt, in ugotovite, kateri modeli so *izvorni* in kateri so na voljo prek *povezave*. Potrebujete nastavitev iz [README.md](README.md), koraki od 1 do 3 (pakete, prijavo in spremenljivke okolja). Ta skript samo bere `FOUNDRY_PROJECT_ENDPOINT`, zato deluje, še preden izberete uvedbo.

### B1. Shranite skript

To shranite kot `list_models.py` v tej mapi, poleg `foundry_common.py`:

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

Kaj skript počne, povedano z besedami: prijavi se z `DefaultAzureCredential` (vašo `az login` sejo), odpre vaš projekt in izvede dve **bralni** zahtevi, eno za uvedbe in eno za povezave. Vsak seznam je v svojem `try`, zato še vedno vidite drugi seznam, če dostop do enega ni dovoljen. Izpiše imena in vrste povezav ter *ničesar drugega o njih*: naslov, poverilnice in metapodatki povezave lahko vsebujejo skrivnosti, skript pa storitve nikoli ne zahteva poverilnic.

Ta skript smo enkrat zagnali v resničnem projektu. Poslal je dve `GET` zahtevi in izpisal oba seznama. Tudi testi brez povezave ga izvajajo v primerjavi z lažno storitvijo in preverjajo, da pošlje samo `GET` zahtevi in nikoli ne izpiše skrivnosti.

### B2. Zaženite ga

```powershell
python list_models.py
```

Izhod spodaj prihaja iz lažne storitve brez povezave v `tests/`. Imena so izmišljena za test in niso iz resničnega projekta. V našem zagonu v živo je imel resnični seznam enake stolpce: eno izvorno uvedbo z modelom, različico in `GlobalStandard` vrsto ter prazen seznam povezav.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Branje izhoda

* **ime** je tisto, kar vaša koda vnese v `FOUNDRY_MODEL_DEPLOYMENT` za izvorno uvedbo.
* **model** in **različica** sta podatka o tem, kaj je po navedbah vašega projekta za tem imenom. `not reported` pomeni, da projekt tega ni navedel, kar ni isto kot »nič«.
* **vrsta uvedbe** pove, kako je uvedba gostovana in obračunana. `Standard` in `GlobalStandard` sta primera.
* **povezava** je `none (native)` za izvorno uvedbo. Ime pomeni, da uvedba prihaja prek te povezave.
* **Povezave** prikazujejo samo ime in vrsto. Seznam ne prikazuje, katere modele povezava izpostavlja. Vprašajte inštruktorja ali odprite **Modeli > Povezave** na portalu.

Dva rezultata sta veljavna in ne pomenita napake:

* `could not list: Sign-in or permission problem ...` pomeni, da vaša vloga morda nima dovoljenja za branje tega seznama. V spodnjo tabelo zapišite »ni dovoljeno« in nadaljujte. (Oba seznama sta v našem zagonu v živo delovala, vendar je imel račun širše vloge kot Foundry User, zato NI PREVERJENO, katere vloge lahko izpišejo uvedbe ali povezave.)
* Prazen seznam povezav pomeni, da vaš projekt nima povezav.

Vsaka napaka storitve, ki jo ti skripti pojasnijo, se konča s stavkom `No other model, connection or endpoint was tried.` Nekatera od teh sporočil omenjajo `FOUNDRY_MODEL_DEPLOYMENT`, česar ta skript ne uporablja. Tega dela tukaj ne upoštevajte.

### B4. Izpolnite tabelo in odgovorite

Kopirajte to tabelo in izpolnite eno vrstico za vsako uvedbo, ki ste jo videli:

| Ime | Izvorna ali povezana? | Kaj bi vnesel v `FOUNDRY_MODEL_DEPLOYMENT` | Kdo je lastnik modela? |
|---|---|---|---|
| | | | |

Nato odgovorite s svojimi besedami:

1. Katere uvedbe so izvorne in kako to ugotovite?
2. Ali katera uvedba navaja povezavo? Kaj vam to pove o tem, kje se njen model izvaja?
3. Za vsako od obeh poti, kateri natančen niz bi nastavili v `FOUNDRY_MODEL_DEPLOYMENT`, in kje bi dobili posamezen del?
4. Kdo je lastnik modela za povezavo? Navedite dve stvari, ki bi jih ta lastnik lahko naredil, ne da bi vi to opazili.

### B5. Napovejte, ne zaženite

Nastavite `FOUNDRY_MODEL_DEPLOYMENT` na referenco povezave in nato zaženete `01_first_response.py`. Kaj skript izpiše *preden* pošlje poziv? Katero zahtevo **ne** pošlje? Kaj se zgodi, če storitev zavrne referenco? Zapišite svojo napoved in jo nato preverite s ključem odgovorov.

### Ključ odgovorov za inštruktorje

| Vprašanje | Odgovor |
|---|---|
| B4.1 | Vrstice, kjer je v stolpcu povezave zapisano `none (native)` |
| B4.2 | Poimenovana povezava pomeni, da uvedba prihaja prek te povezave, zato se model izvaja na cilju, ne v vašem viru. Prazen rezultat ne dokazuje ničesar: nismo preverili, ali storitev na ta način izpiše povezane modele |
| B4.3 | Izvorno: `<your-deployment-name>`. Povezava: `<connection-name>/<model-name>`. Ime modela ali vzdevek prehoda dobite od inštruktorja ali iz **Modeli > Povezave** na portalu, ker seznam tega ne prikazuje |
| B4.4 | Lastnik cilja. Lahko izbriše uvedbo, zamenja ključ, prekliče dostop projekta, preusmeri vzdevek na drug model ali umakne model. Zavrnjena zahteva se prikaže kot napaka, tiho preusmerjen vzdevek na drug model pa ne, zato A3 zahteva, da je zaledni sistem naveden pisno |
| B5 | Izpiše opombo »`FOUNDRY_MODEL_DEPLOYMENT` je videti kot povezava projekta ('<connection-name>/<model-name>'), ne ime uvedbe, zato ga ta skript ne poišče ...«. Pošlje **nobenega** iskanja uvedbe. Nato pošlje poziv z referenco kot modelom. Če jo storitev zavrne, skript izpiše pojasnjeno napako in se ustavi ter pove, da ni poskusil nobenega drugega modela, povezave ali končne točke. V našem zagonu v živo je bila izmišljena referenca zavrnjena s HTTP 400 (povezava ni najdena), kar kaže, da storitev del pred poševnico bere kot ime povezave. Resnične povezave nismo preizkusili |

## Česa ta vodnik ni preveril

| Ni preverjeno | Zakaj je to pomembno |
|---|---|
| Da pot Responses na končni točki projekta sprejme resnično `<connection-name>/<model-name>` , ko jo pokličete neposredno (`01_first_response.py`) | naš projekt ni imel povezave. Izmišljena referenca je bila prebrana kot ime povezave in zavrnjena (HTTP 400), tako na tej neposredni poti kot pri priklicu agenta (`03_prompt_agent.py`). `03_prompt_agent.py` in `04_agent_framework.py` shranijo referenco v agenta, kar je dokumentirana uporaba |
| Da uvedba, ki prihaja prek povezave, na seznamu navaja ime svoje povezave | SDK ima polje `connection_name` , vendar resnični seznam, ki smo ga videli, ni imel povezane uvedbe |
| Dejanska koda stanja za izbrisano ali nedosegljivo povezavo | izmišljena povezava je vrnila HTTP 400. Za resnično povezavo, ki je bila izbrisana ali do katere ni mogoče dostopati, skripti to varno obravnavajo, vendar se natančno sporočilo lahko razlikuje |
| Katere vloge lahko izpišejo uvedbe in povezave | Del B lahko prikaže `could not list` |
| Kako se obračunava uporaba povezanega modela in katera kvota velja | vprašajte lastnika cilja |
| Katero vlogo mora cilj dodeliti upravljani identiteti projekta | na strani Learn ni navedena |

## Viri

* [Povezani modeli za agente (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Nadzor dostopa na podlagi vlog za Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Urnik umika modelov (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Kateri SDK in končno točko uporabiti (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Nazaj na README dodatka](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->