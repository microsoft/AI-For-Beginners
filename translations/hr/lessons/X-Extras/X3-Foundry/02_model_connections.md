# Veze s modelima: izvorna implementacija ili veza s drugim modelom?

> **Uživo provjereno u odnosu na projekt Foundry s implementacijom GlobalStandard gpt-5.4-mini, 2026-12-11**, samo za dio B: skripta za popis jednom je stvarno pokrenuta. **Nije provjereno uživo:** Dio A (vodič za instruktora i koraci na portalu), stvarna veza s projektom i Foundry User kao jedina uloga. Pogledajte [README.md](README.md) za cijeli dodatak, a na kraju ovog vodiča saznajte što nije provjereno.

Dobro došli! Svaka vježba u ovoj mapi šalje tekst **modelu** koji se izvodi u oblaku. Vaš kod nikad ne kaže „upotrijebi ovu datoteku modela”. Navodi nešto što postoji u vašem projektu Foundry, a projekt određuje ostalo. Ovaj vodič objašnjava dvije vrste naziva koje možete upotrijebiti i pomaže vam odabrati koji je siguran za nastavu.

Sastoji se od dva dijela:

* **Dio A** namijenjen je *instruktoru*: osobi koja priprema projekt Foundry i odlučuje koje modele razred može upotrebljavati.
* **Dio B** namijenjen je *polazniku*: kratkoj, **samo za čitanje** vježbi. Navodi što projekt sadrži kako biste mogli razlikovati te dvije vrste naziva. Ništa ne mijenja.

Dio B možete pročitati i bez dijela A, a za učenje s ove stranice ne morate pokrenuti nijednu skriptu.

## Dva načina na koja model dolazi do vašeg koda

Nekoliko pojmova koje ovaj vodič upotrebljava:

| Pojam | Što ovdje znači |
|---|---|
| **implementacija** | imenovana kopija modela spremna za upotrebu unutar resursa Foundry vašeg projekta. Vaš kod upotrebljava *naziv*, koji je netko odabrao, a ne naziv samog modela |
| **veza** | veza pohranjena u vašem projektu s nečim izvan njega, primjerice s modelom koji je već implementiran u drugom resursu Foundry, u resursu Azure OpenAI ili iza pristupnika. Projekt pohranjuje adresu i podatke za prijavu, tako da vaš kod ne |
| **opseg** | tko može upotrebljavati vezu: samo jedan projekt (*opseg projekta*), ili svaki projekt u istom resursu (*opseg resursa*) |
| **pozadinska usluga** | usluga koja zapravo pokreće model iza nekog naziva |
| **pristupnik** | usluga ispred jedne ili više pozadinskih usluga koja im daje jednu adresu. Azure API Management jedan je primjer |
| **pseudonim** | naziv koji pristupnik dodjeljuje modelu na koji preusmjerava zahtjeve. Iza pseudonima pristupnik odlučuje koja će pozadinska usluga odgovoriti |
| **upravljani identitet** | identitet koji Azure dodjeljuje vašem projektu kako bi mogao pozivati druge usluge Azure bez lozinke ili ključa |
| **samo za čitanje** | čita informacije i ništa ne mijenja |

Ovaj dodatak usporedno obrađuje dva načina:

| | Izvorna implementacija | Veza projekta |
|---|---|---|
| Što je to | model implementiran u resursu Foundry vašeg projekta | veza s modelom koji je već implementiran negdje drugdje |
| Što postavljate u `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Za pristupnik, `<model-name>` pseudonim je odabran za vezu |
| `01_first_response.py` | traži implementaciju (samo za čitanje), ispisuje njezin model, verziju i vrstu implementacije, a zatim postavlja jedno pitanje | ispisuje napomenu, preskače traženje i svejedno postavlja pitanje. Ako ga usluga odbije, skripta se zaustavlja uz taj odgovor |
| `03_prompt_agent.py` i `04_agent_framework.py` | pohranite naziv u agenta i pročitajte ga natrag: „upotrebljava implementaciju modela '...'” | pohranite referencu i pročitajte je natrag: „upotrebljava vezu projekta '...'” (model '...')" |
| Tko upravlja cijelim životnim ciklusom modela | vlasnik vašeg resursa Foundry | vlasnik odredišta, koji može biti druga osoba ili tim |
| Što se može promijeniti, a da vi ništa ne poduzmete | kvota i datum povlačenja modela iz upotrebe | to dvoje, uz promijenjeni ključ, povučeno dopuštenje, izbrisanu implementaciju ili pseudonim koji sad upućuje na drugi model |

Learn drugi način naziva *povezani model* (prije se govorio *model povezan s administratorskim ovlastima*). Postoje i druge vrste veza, primjerice veza s uslugom pretraživanja, koje nisu povezane s ovim vodičem.

## Dio A: vodič za instruktora

Pročitajte ovaj dio prije nego što kažete razredu da upotrebljava vezu. Ako vas zanima samo izvorni način, prijeđite na dio B.

### A1. Započnite s izvornom implementacijom

Upotrijebite izvornu implementaciju, osim ako za to nemate razloga. Dodatni trud oko veze isplati se kad je model koji vam treba *već* implementiran negdje drugdje, primjerice u resursu Azure OpenAI kojim se vaša organizacija već koristi ili iza pristupnika kojim vaša organizacija upravlja. Izvorna je implementacija jednostavnija, a vi upravljate njezinim cijelim životnim ciklusom.

### A2. Stvaranje veze (Samo za instruktore)

**Skripta polaznika ne smije nikad stvarati ni mijenjati vezu**, a bilježnica za nastavu ne smije nikad konfigurirati zajedničku infrastrukturu. Veze stvaraju osobe koje upravljaju projektom i odredištem. Stvorite je na portalu Foundry (nazivi izbornika se mijenjaju, stoga slijedite stranicu Learn u odjeljku Reference ako se vaši razlikuju):

1. Prijavite se na <https://ai.azure.com> i provjerite je li prekidač **New Foundry** uključen.
2. Otvorite projekt i odaberite **Connections**. (**Models > Connections** prikazuje veze s modelima.)
3. Odaberite **Add connection**, zatim **Model**.
4. Odaberite izvor. Za razred su obuhvaćeni ovim vodičem izvori **Microsoft Foundry**, **Azure OpenAI** i **AI Gateway** . Izvor **OpenAI** (adresa kompatibilna s OpenAI-jem i ključ) (i izvor) te izvor **Serverless Model ((pretpregled))** ovdje nisu zadani kao standardni.
5. Odaberite **najmanji potreban opseg**. Upotrijebite *opseg projekta*, kako bi vezu mogao upotrebljavati samo projekt razreda. Veza s *opsegom resursa* dostupna je svim projektima u tom resursu, što može uključivati i druge razrede.
6. Odaberite **samo modele ili pseudonime koji su potrebni razredu.** Learn traži „barem jedan model ili pseudonim koji podržava protokol i alate vašeg agenta”. Za ovaj dodatak to znači protokol Responses i pozivanje (funkcija) .
7. Dodijelite upravljanom identitetu projekta pristup odredištu. Zatražite od vlasnika odredišta **ulogu s najmanjim ovlastima koja dopušta samo pozivanje modela**, nikad ulogu Owner ili Contributor. Stranica Learn ne navodi ulogu za ovaj korak, pa je ne navodi ni ovaj vodič.

Ako možete birati, dajte prednost Microsoft Entra ID-u (upravljanom identitetu projekta) u odnosu na ključ. Ključ zaobilazi provjere uloga i još je jedna tajna koju treba zaštititi. Ako veza sadrži ključ, ostavite ga na mjestu: nemojte ga kopirati u skriptu, bilježnicu, `.env` datoteku ni ovo spremište.

### A3. Odlučite hoćete li prihvatiti vezu

Provjerite svaki redak. Ako neka provjera ne prođe, **odbacite vezu**.

| Provjera | Odbacite je kada | Kako to saznati |
|---|---|---|
| Opseg | širi je od opsega razreda (vezu s opsegom resursa mogu upotrebljavati drugi projekti u resursu), ili se nalazi u drugom projektu od projekta polaznika | portal prikazuje opseg. Otvorite vezu iz projekta polaznika |
| Odredište | projekt ne može pristupiti odredištu ili vlasnik odredišta nije dodijelio upravljanom identitetu pristup | testni upit u A4 ne uspijeva i prikazuje odgovor o prijavi, dopuštenju ili nepostojanju. Nemojte je „popravljati” ključem koji vam nije dodijeljen |
| Protokol | odabrani model ili pseudonim ne podržava protokol **Responses** koji upotrebljavaju laboratorijske vježbe ili ne podržava pozivanje alata | Learnova vlastita provjera: pošaljite osnovni upit, a zatim isprobajte pozivanje alata (A4). Za pristupnik osnovni URL završava s `/openai/v1`, bez naziva implementacije u putanji i bez `api-version` |
| Pozadinska usluga | ne možete navesti stvarni model, verziju i regiju iza nje ili njezin vlasnik neće jamčiti dostupnost barem šest mjeseci nakon nastave | zatražite od vlasnika odredišta pisanu potvrdu. Pseudonim ili promjena ključa može promijeniti odgovor bez ikakve promjene u vašem projektu |
| Usmjeravanje | pristupnik odabire pozadinsku uslugu umjesto vas (neprozirno usmjeravanje) ili prelazi na drugi model kada jedan ne radi | zatražite pravila usmjeravanja. Ako je moguć bilo koji model koji ne možete provjeriti, odbacite vezu |
| Ocjenjivač | ocjenjivač utemeljen na **modelu** (model koji ocjenjuje odgovore drugog modela) koji dodate u vježbu procjene i sam se dohvaća putem veze koja ne prolazi ove provjere | za ocjenjivanje u ovom dodatku upotrebljava se obični Python (točno podudaranje) i nije potreban ocjenjivač. Ako ga dodate, mora ostati dostupan jednako dugo kao i model koji ocjenjuje, odnosno šest mjeseci |
| Značajke | korak laboratorijske vježbe zahtijeva memoriju agenta, zaštitne mjere, Foundry IQ, optimizaciju agenta, generiranje sintetičkih podataka, zvuk u stvarnom vremenu ili model za odlučivanje na temelju vida | Learn navodi da te značajke nisu podržane s povezanim modelima. Nemojte ih uključivati u nastavu |

> **Sama uspješna veza ne znači da je model odobren.** Veza pokazuje da vaš projekt može pristupiti nečemu. Ne govori vam koji model odgovara, hoće li taj model postojati i za šest mjeseci, tko ga plaća ni koja se kvota primjenjuje. Ovaj vodič nije provjerio kako se naplaćuje povezani model, stoga pitajte vlasnika odredišta.

### A4. Zasebno isprobajte jedan upit, a zatim alat

Postavite dvije varijable okruženja kao u [README.md](README.md), u 3. koraku, ali upotrijebite referencu veze kao model:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Pogledajte izlaz u dva zasebna dijela:

1. **Jedan upit.** Redak `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` pokazuje da je agent pohranio vašu referencu i da ju je projekt vratio. U sljedećim se recima prikazuje označeno pitanje, primjerice `The agent answered 'setup', which counts as: setup`. To je jedan upit na koji je odgovoreno putem veze.
2. **Ugovor alata.** Retci `Tool call: lookup_lesson(...)` i `The answer contains the lesson path the tool returned: yes` pokazuju da je model zatražio funkciju, da je vaš kod provjerio argumente i pokrenuo je te da je model upotrijebio rezultat. Model može odgovoriti na običan upit, a ipak ne raditi s pozivima alata, pa je ovo zasebna provjera.

Ako bilo koji dio ne uspije, veza nije spremna za razred. Skripta šalje otprilike tri zahtjeva modelu. Learn za iste dvije provjere predlaže i Agent Playground na portalu.

### A5. Ako nešto ne uspije, zaustavite se

Skripte ispisuju jednu kratku poruku i zaustavljaju se. Poruka završava s „Nije pokušan nijedan drugi model, veza ni krajnja točka.” Postupite jednako: popravite vezu ili odaberite drugi odobreni način i obavijestite polaznike. Nikad nemojte:

* usmjeravati skriptu na vlastitu adresu pozadinske usluge jer time zaobilazite pristupnik i sve što on provodi;
* kopirati ključ odredišta u skriptu, bilježnicu ili varijablu okruženja;
* proslijediti token za prijavu polaznika povezanom modelu ili pristupniku (Learn na to upozorava za alate koji djeluju u ime korisnika, a nijedna skripta ovdje to ne radi);
* dopustiti kodu da neprimjetno pokuša upotrijebiti drugi model kad jedan ne radi.

Nije provjereno što stvarna usluga vraća za izbrisanu ili nedostupnu vezu. Skripte odgovaraju na statuse 400, 401, 403, 404 i 429 posebnom napomenom, a na bilo koji drugi HTTP status odgovaraju porukom „Usluga je odgovorila HTTP statusom ...” i istom završnom rečenicom.

### A6. Pristupnici i vlastiti modeli: samo dodatci za instruktore

Pristupnik ili **upotreba vlastitog modela** (modela čiji je domaćin netko drugi), nije dio načina rada za polaznike. Ako ga dodate:

* **Provjerite svaku pozadinsku uslugu** koju pristupnik može upotrijebiti: njezin model, verziju i regiju, podržava li protokol Responses i pozivanje alata. Odbacite neprozirno usmjeravanje, automatsko prebacivanje na drugi model i svaki pseudonim koji ne možete povezati s imenovanom pozadinskom uslugom.
* Pošaljite cijelu adresu pristupnika za vrijeme izvođenja, nikad adresu pozadinske usluge. Za Responses Learn navodi da treba upotrijebiti osnovni URL koji završava s `/openai/v1`, bez naziva implementacije u putanji i bez `api-version`.
* Nemojte uključivati veze **Serverless Model** , koje su u pretpregledu, u nastavu, osim ako se vaš tim složio s tim rizikom.
* Nemojte temeljiti laboratorijske korake na značajci koju povezani modeli ne podržavaju (pogledajte posljednji redak odjeljka A3).

### A7. Što zabilježiti

Vodite kratku evidenciju **izvan spremišta**: datuma, naziva projekta (ne njegove krajnje točke), naziva, izvora i opsega veze, vlasnika odredišta, modela pozadinske usluge, verzije i regije *prema navodima vlasnika*, datuma povlačenja, protokola koji ste provjerili, izlaza iz `03_prompt_agent.py`, kao i onoga što niste provjerili. Nikad ne bilježite ključeve, tokene, krajnje točke, ID-ove klijenata ni pretplata ni stvarne poruke polaznika.

## Dio B: vježba za polaznike (Samo za čitanje)

U ovoj vježbi navodite što vaš projekt sadrži i utvrđujete koji su modeli *izvorni* a koji dolaze putem *veze*. Potrebne su vam postavke iz [README.md](README.md), koraci od 1 do 3 (paketi, prijava i varijable okruženja). Ova skripta samo čita `FOUNDRY_PROJECT_ENDPOINT`, pa radi i prije nego što odaberete implementaciju.

### B1. Spremite skriptu

Spremite ovo kao `list_models.py` u ovu mapu, pokraj `foundry_common.py`:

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

Što skripta radi, riječima: prijavljuje se pomoću `DefaultAzureCredential` (vaše `az login` sesije), otvara vaš projekt i upućuje dva **za čitanje** zahtjeva, jedan za implementacije, a drugi za veze. Svaki se popis nalazi u vlastitom `try`, pa ako jedan popis nije dostupan, i dalje možete vidjeti drugi. Ispisuje nazive i vrste veza i *ništa drugo o njima*: adresa, vjerodajnice i metapodaci veze mogu sadržavati tajne, a skripta nikad ne traži vjerodajnice od usluge.

Ovu smo skriptu jednom pokrenuli u stvarnom projektu. Poslala je dva `GET` zahtjeva i ispisala oba popisa. Izvanmrežni testovi također je pokreću uz lažnu uslugu i provjeravaju da šalje samo `GET` zahtjeva i nikad ne ispisuje tajnu.

### B2. Pokrenite je

```powershell
python list_models.py
```

Izlaz u nastavku dolazi iz izvanmrežne lažne usluge u `tests/`. Nazivi su izmišljeni za test i ne potječu iz stvarnog projekta. U našem izvođenju uživo stvarni je popis imao iste stupce: jednu izvornu implementaciju s njezinim modelom, verzijom i `GlobalStandard` vrstom te prazan popis veza.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Protumačite izlaz

* **naziv** je ono što vaš kod stavlja u `FOUNDRY_MODEL_DEPLOYMENT` za izvornu implementaciju.
* **model** i **verzija** su ono što vaš projekt navodi kao ono što se nalazi iza tog naziva. `not reported` znači da projekt to nije naveo, što nije isto što i „ništa”.
* **vrsta implementacije** navodi kako se implementacija hosta i naplaćuje. `Standard` i `GlobalStandard` primjeri su.
* **veza** je `none (native)` za izvornu implementaciju. Naziv znači da implementacija dolazi preko te veze.
* **Veze** prikazuju samo naziv i vrstu. Popis ne prikazuje koje modele veza izlaže. Pitajte nastavnika ili otvorite **Modeli > Veze** na portalu.

Dvije vrste rezultata valjane su i nisu pogreške:

* `could not list: Sign-in or permission problem ...` znači da vaša uloga možda nema dopuštenje za čitanje tog popisa. U donju tablicu upišite „nije dopušteno” i nastavite. (Oba su popisa radila u našem izvođenju uživo, ali račun je imao šire uloge od uloge Foundry User, pa NIJE PROVJERENO koje uloge mogu ispisivati implementacije ili veze.)
* Prazan popis veza znači da vaš projekt nema veza.

Svaka servisna pogreška koju ove skripte objašnjavaju završava rečenicom `No other model, connection or endpoint was tried.` Neke od tih poruka spominju `FOUNDRY_MODEL_DEPLOYMENT`, što ova skripta ne koristi. Ovdje zanemarite taj dio.

### B4. Ispunite tablicu i odgovorite

Kopirajte ovu tablicu i ispunite po jedan redak za svaku implementaciju koju ste vidjeli:

| Naziv | Izvorna ili povezana? | Što bih unio/la u `FOUNDRY_MODEL_DEPLOYMENT` | Tko je vlasnik modela? |
|---|---|---|---|
| | | | |

Zatim odgovorite svojim riječima:

1. Koje su implementacije izvorne i kako to možete prepoznati?
2. Navodi li neka implementacija naziv veze? Što vam to govori o tome gdje se njezin model izvodi?
3. Za svaku od dviju putanja, koji točan niz biste postavili u `FOUNDRY_MODEL_DEPLOYMENT`, i odakle biste dobili svaki njegov dio?
4. Tko je vlasnik modela iza veze? Navedite dvije stvari koje bi taj vlasnik mogao učiniti, a da vi to ne biste primijetili sa svoje strane.

### B5. Predvidite, nemojte pokretati

Postavite `FOUNDRY_MODEL_DEPLOYMENT` na referencu veze, a zatim pokrenite `01_first_response.py`. Što skripta ispisuje *prije* nego što pošalje upit? Koji zahtjev **ne** šalje? Što se događa ako usluga odbije referencu? Zapišite svoje predviđanje, a zatim ga provjerite prema ključu odgovora.

### Ključ odgovora za nastavnike

| Pitanje | Odgovor |
|---|---|
| B4.1 | Redci u kojima je u stupcu veze navedeno `none (native)` |
| B4.2 | Naziv veze znači da implementacija dolazi preko te veze, pa se model izvodi na odredištu, a ne u vašem resursu. Prazan rezultat ne dokazuje ništa: nismo provjerili prikazuje li usluga povezane modele na ovaj način |
| B4.3 | Izvorna: `<your-deployment-name>`. Veza: `<connection-name>/<model-name>`. Naziv modela ili pseudonim pristupnika dobiva se od nastavnika ili iz **Modeli > Veze** na portalu jer se u popisu ne prikazuje |
| B4.4 | Vlasnik odredišta. Mogao bi izbrisati implementaciju, promijeniti ključ, ukinuti pristup projekta, preusmjeriti pseudonim na drugi model ili povući model. Odbijeni zahtjev prikazuje se kao pogreška, ali pseudonim koji se neprimjetno preusmjeri na drugi model ne prikazuje se, zbog čega A3 traži da se pozadinski model navede pisanim putem |
| B5 | Ispisuje napomenu „`FOUNDRY_MODEL_DEPLOYMENT` izgleda kao veza projekta ('<connection-name>/<model-name>'), a ne naziv implementacije, pa je ova skripta ne traži...”. Šalje **nikakav** zahtjev za traženje implementacije. Zatim šalje upit s referencom kao modelom. Ako je usluga odbije, skripta ispisuje objašnjenu pogrešku i zaustavlja se te navodi da nije pokušan nijedan drugi model, veza ni krajnja točka. U našem izvođenju uživo izmišljena je referenca odbijena uz HTTP 400 (veza nije pronađena), što pokazuje da usluga dio prije kose crte čita kao naziv veze. Stvarna veza nije testirana |

## Što ovaj vodič nije provjerio

| Nije provjereno | Zašto je to važno |
|---|---|
| Da ruta Responses na krajnjoj točki projekta prihvaća stvarni `<connection-name>/<model-name>` kada je pozovete izravno (`01_first_response.py`) | naš projekt nije imao vezu. Izmišljena referenca protumačena je kao naziv veze i odbijena (HTTP 400), i na toj izravnoj ruti i pri pozivanju agenta (`03_prompt_agent.py`). `03_prompt_agent.py` i `04_agent_framework.py` pohranjuju referencu u agentu, što je dokumentirana upotreba |
| Da implementacija koja dolazi preko veze u popisu navodi naziv svoje veze | SDK ima polje `connection_name` ali stvarni popis koji smo vidjeli nije sadržavao povezanu implementaciju |
| Stvarni kod statusa za izbrisanu ili nedostupnu vezu | izmišljena veza vratila je HTTP 400. Skripte sigurno obrađuju stvarnu vezu koja je izbrisana ili joj se ne može pristupiti, ali točna poruka može se razlikovati |
| Koje uloge mogu ispisivati implementacije i veze | Dio B može prikazati `could not list` |
| Kako se naplaćuje upotreba povezanog modela i koja se kvota primjenjuje | pitajte vlasnika odredišta |
| Koju ulogu odredište mora dodijeliti upravljanom identitetu projekta | stranica Learn ne navodi nijednu |

## Reference

* [Povezani modeli za agente (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Kontrola pristupa utemeljena na ulogama za Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Raspored povlačenja modela (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Koji SDK i krajnju točku koristiti (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Povratak na README dodatka](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->