# Korištenje Microsoft Foundryja u oblaku (Dodatni sadržaj po izboru)

> **Provjereno uživo u projektu Foundry s implementacijom GlobalStandard gpt-5.4-mini, 11. 12. 2026.**, samo s izvornom implementacijom. **Nije provjereno uživo:** veze projekta, drugi modeli, Foundry User kao jedina uloga, ograničenja HTTP 429, neispravni argumenti alata i bilo koji sustav osim sustava Windows s Pythonom 3.13 (pogledajte [Što smo testirali, a što nismo](#what-we-tested-and-what-we-did-not)).
>
> **Za ovaj dodatni sadržaj potrebna je pretplata na Azure i može izazvati troškove** (pogledajte [Troškovi](#cost)). Ako nemate pretplatu, počnite s [Foundry Local](../X2-FoundryLocal/README.md), koji pokreće model na vašem računalu bez računa.

Dobro došli! U većem dijelu tečaja vaš se kod izvršava na vašem računalu. Ovaj dodatni sadržaj po izboru pokazuje što se mijenja kada se model izvodi u **oblaku**, unutar **projekta Microsoft Foundry** koji pripada vama ili vašem predavaču. Poslat ćete prvi zahtjev, naučiti kako modeli dolaze do projekta, izraditi i pozvati malog **agenta s promptom**, a zatim pokrenuti istih 20 pitanja za označavanje kroz dvije rute **Microsoft Agent Frameworka**, kako biste mogli usporediti rute prema jedinstvenoj rubrici.

Nijedna druga lekcija ne ovisi o ovoj, stoga je sada možete preskočiti i vratiti joj se kad god želite.

| Dio | Datoteka | Što ćete raditi |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Provjerite koji model stoji iza naziva implementacije, a zatim pošaljite kratak, izmišljeni prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Naučite dva načina na koja model dolazi do projekta i popišite što vaš projekt sadrži (samo za čitanje) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Izradite verzioniranog agenta s promptom i privremenim nazivom, pozovite ga i izbrišite |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Pokrenite ista pitanja i istu rubriku kroz dvije rute Agent Frameworka pa ih usporedite |
| 5 (neobavezni) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Pokrenite ista pitanja s malom vještinom **agenta**, samo s tekstom i provjerite kada je model učitava |

## Što ćete naučiti

* Što su projekt Foundry, krajnja točka projekta i implementacija modela
* Kako se prijaviti pomoću Microsoft Entra ID-a umjesto API ključa i koja vam je uloga potrebna
* Kako poslati zahtjev Responses API-ju pomoću Azure AI Projects SDK-a te provjeriti koji se model zapravo nalazi iza naziva implementacije
* Razliku između izvorne implementacije i veze projekta s modelom u drugom resursu
* Kako izraditi, pozvati i izbrisati verzioniranog agenta s promptom
* Po čemu se agent u vlasništvu aplikacije razlikuje od agenta kojim upravlja servis, uz isti zadatak i istu rubriku
* Kako ocjenjivati odgovore prema jedinstvenoj rubrici, navesti nazivnik i ručno pregledati jednu pogrešku
* Što je vještina agenta, kako korak po korak dolazi do modela i kako pregledati vještinu prije nego što joj povjerujete (neobavezni dio 5)
* Koliko mogu koštati prvi zahtjev, pokretanje agenta i cijela lekcija prije nego što ih pokrenete

## Što je Microsoft Foundry?

**Microsoft Foundry** Microsoftova je platforma u oblaku za izradu aplikacija i agenata temeljenih na umjetnoj inteligenciji. Svoj rad organizirate u **projektu**. Projekt sadrži vaše **implementacije modela**, agente i veze s drugim resursima te ima jednu web-adresu, **krajnju točku projekta**. Vaš se kod prijavljuje pomoću **Microsoft Entra ID-a**, servisa za prijavu koji štiti vaš račun za Azure, a servis određuje što vaš račun smije raditi putem **uloge**.

Nekoliko izraza koji se koriste u ovom dodatnom sadržaju:

| Pojam | Što ovdje znači |
|---|---|
| Projekt Foundry | radni prostor u vašoj pretplati na Azure koji sadrži vaše implementacije, agente i veze |
| krajnja točka projekta | web-adresa vašeg projekta, u obliku `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Nije tajna, ali nemojte je javno objavljivati |
| implementacija modela | imenovana kopija modela koju vaš projekt može pozvati. Osoba koja je izradi odabire njezin naziv, pa je naziv implementacije nadimak, a ne dokaz o tome koji je to model |
| Responses API | format zahtjeva koji skripte koriste za slanje prompta i primanje odgovora. Na krajnjoj točki projekta kompatibilan je s OpenAI Responses API-jem |
| Microsoft Entra ID | Microsoftov servis za prijavu. Prijavite se jednom pomoću `az login`, a skripte ponovno koriste tu prijavu. Ne upotrebljava se API ključ |
| uloga | skup dozvola u Azureu. Uloga s najmanjim potrebnim ovlastima za ovaj dodatni sadržaj jest **Foundry User** (pogledajte [Potrebna uloga](#the-role-you-need-foundry-user)) |
| token | mali dio teksta, otprilike kratka riječ ili dio riječi. Modeli čitaju i pišu tokene, a servis obično naplaćuje prema broju tokena |
| agent s promptom | model, upute i neobavezni alati koji su u projektu spremljeni pod nazivom i brojem verzije |
| alat | obična funkcija koju model može *zatražiti* da je vaš kod pokrene. Ovdje je riječ o pretraživanju lekcije tečaja samo za čitanje |
| Microsoft Agent Framework | Microsoftova biblioteka otvorenog koda za izradu agenata u Pythonu i .NETu. Ovaj dodatni sadržaj koristi njezin paket za Python |

Naziv Foundry mijenjao se tijekom vremena. Na starijim stranicama i snimkama zaslona može pisati *Azure AI Foundry* ili *Azure AI Studio*, a preimenovane su i uloge. Portal Foundry sadrži prekidač **Novi Foundry** . Provjerite je li uključen jer se koraci u nastavku odnose na novi portal.

## Foundry Local ili projekt Foundry u oblaku?

Obje rute koriste riječ *Foundry*, ali riječ je o različitim stvarima. Foundry Local pokreće model na vašem računalu. Projekt Foundry u oblaku pokreće ga u oblaku.

| | Foundry Local ([drugi dodatni sadržaj](../X2-FoundryLocal/README.md)) | Projekt Foundry u oblaku (ovaj dodatni sadržaj) |
|---|---|---|
| Gdje se model izvodi | na vašem računalu | u oblaku, u regiji Azurea u kojoj je vaša implementacija |
| Što vam je potrebno | račun, ključ ni plaćanje nisu potrebni | pretplata na Azure, projekt Foundry, implementacija modela i uloga |
| Trošak | servis se ne naplaćuje. Koristi procesor i disk vašeg računala | obično se naplaćuje prema broju tokena, pa svako pokretanje nešto košta |
| Prijava | nije potrebna | Microsoft Entra ID (`az login`) |
| Koji model | onaj koji odaberete i preuzmete | onaj koji stoji iza naziva vaše implementacije. Naziv nije identifikator, pa ga skripta 01 dohvaća |
| Kamo odlazi vaš tekst | promptovi i odgovori obrađuju se na vašem računalu | vaši se promptovi šalju servisu. Koristite samo izmišljene podatke ili podatke za čiju obradu imate pristanak |
| Tko osigurava dostupnost modela | vi, kao datoteku na svom disku | servis i vlasnik implementacije. Modeli se povlače prema objavljenom rasporedu |
| Što može poći po zlu | veliko preuzimanje, sporo računalo | problemi s prijavom ili ulogom, ograničenja kvote (HTTP 429), implementacija koja nedostaje ili je povučena, neočekivani račun |
| Prikladno za | učenje bez računa | zajednički projekt u razredu, agente koje servis pohranjuje za vas i uvježbavanje navika potrebnih za stvarne projekte |

Ako vam je sve ovo novo, najprije proučite dodatni sadržaj [Foundry Local](../X2-FoundryLocal/README.md) . To je prvi korak: nije potrebna pretplata, a u njemu ćete naučiti načela ocjenjivanja koja se ponovno koriste u ovom dodatnom sadržaju.

Model u oblaku može se izravno pozivati i putem adrese resursa Azure koji ga sadrži, bez projekta. Ta ruta nema agente, evaluacije ni alate platforme Foundry, pa je ovaj dodatni sadržaj ne koristi, a nismo je ni testirali.

## Tko je vlasnik čega?

Skripta 01 najjednostavniji je slučaj: vaš kod šalje prompt izravno implementaciji u vašem projektu, a osim odgovora ništa se ne sprema (pogledajte [Troškovi](#cost)). Skripte 03 i 04 dodaju *agente*, a riječ *agent* može značiti dvije različite stvari. Pročitajte ovu tablicu prije pokretanja skripte 04:

| | Ruta 1: u vlasništvu aplikacije (`Agent` + `FoundryChatClient`) | Ruta 2: upravlja servis (`FoundryAgent`) |
|---|---|---|
| Što je to | objekt `Agent` koji se nalazi u procesu Pythona i poziva vašu implementaciju | klijent za agenta pohranjenog u vašem projektu i vezanog uz naziv i broj verzije |
| Tko je vlasnik uputa i rubrike | vaša skripta | pohranjena verzija agenta (skripta 04 izrađuje privremeni agent iz istog teksta) |
| Tko definira alat | vaša skripta | pohranjena verzija agenta |
| Tko pokreće funkciju | vaša skripta | vaša skripta. Servis je nikad ne pokreće `lookup_lesson`; traži od vašeg koda da je pokrene |
| Koji model | implementacija navedena u `FOUNDRY_MODEL_DEPLOYMENT` | modelu (ili vezi) pohranjenoj u verziji agenta. Agent Framework za ovu rutu ne preuzima postavku modela |
| Što se pohranjuje u vašem projektu | odgovori, koji se prema zadanim postavkama čuvaju 30 dana | agent i njegove verzije te odgovori |
| Što morate očistiti | ništa što ste ručno stvorili | privremeni agent. Skripte ga brišu u bloku `finally` finally |
| Što plaćate | tokene modela | tokene modela (pokretanje agenta naplaćuje se prema pozivima modela i svim alatima; ovaj dodatni sadržaj ne koristi alate na strani servisa) |

* **Svako pitanje počinje iznova** u obje rute. Unutar jednog pitanja, naknadni zahtjev nakon poziva alata odnosi se na prethodni odgovor prema njegovu ID-u: obje rute šalju `previous_response_id` za taj naknadni zahtjev. Naša je provjera uživo potvrdila da stvarni servis prihvaća taj naknadni zahtjev u skripti 03 i u obje rute skripte 04.
* Agent `Agent` u vašem procesu Pythona **nije** agent čiji je domaćin Foundry. Uvođenje agenta u oblaku i izrada sustava s više agenata izvan su opsega ovog dodatnog sadržaja.
* Skripte ne koriste stariji Assistants API (niti nizove i pokretanja) ni značajke dostupne samo u pretpregledu.

## Prije početka

Na tečaju predavač obično pripremi projekt, implementaciju i ulogu. Ako radite samostalno, Microsoftov [vodič za brzi početak postavljanja resursa Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) pokazuje kako.

| Što vam je potrebno | Pojedinosti |
|---|---|
| Pretplata na Azure | vaša, školska ili predavačeva. Ovaj dodatni sadržaj može izazvati troškove, stoga najprije pročitajte odjeljak [Troškovi](#cost) prije početka |
| Projekt Foundry | izrađen na portalu Foundry na adresi [ai.azure.com](https://ai.azure.com) s uključenim prekidačem **Novi Foundry** . Potrebna vam je krajnja točka projekta |
| Implementacija modela u tom projektu | implementacija modela koji podržava Responses API i pozivanje alata, u regiji u kojoj imate kvotu. Ovaj dodatni sadržaj ne preporučuje model: pitajte predavača koju implementaciju trebate koristiti. Trebala bi ostati dostupna najmanje šest mjeseci nakon tečaja, stoga provjerite datum njezina povlačenja |
| Prijava putem Microsoft Entra ID-a | Azure CLI, u koji ste prijavljeni pomoću `az login` ([instalirajte ga](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Uloga | **Foundry User** u vašem projektu ili resursu Foundry (pogledajte u nastavku) |
| Python | od 3.11 do 3.14. Izvan tog raspona skripte se zaustavljaju uz poruku. Naša provjera uživo koristila je Python 3.13.14 u sustavu Windows. Naši izvanmrežni testovi prolaze u sustavu Windows s Pythonom 3.11, 3.12, 3.13 i 3.14 |
| Prostor na disku | oko 110 MB za pakete Pythona |
| Vrijeme | jednom izmjereno u sustavu Windows, stoga nije jamstvo: skripta 01 trajala je oko 10 sekundi, skripta 03 oko 24 sekunde (od kojih je oko 11 sekundi trajala izrada agenta), skripta 04 s `--limit 5` oko 36 sekundi, a cijela skripta 04 oko 78 sekundi. Prijava može dodati oko sekundu dok biblioteka za prijavu isprobava druge izvore vjerodajnica prije nego što upotrijebi vašu `az login` sesiju. Prvo pokretanje svake skripte može trajati dulje jer Python učitava velike pakete (od 30 do 60 sekundi u nekim našim izvanmrežnim pokretanjima na zauzetom računalu sa sustavom Windows) |

Ako još niste postavili Python za tečaj, počnite s vodičem [Kako pokrenuti kod](../../0-course-setup/how-to-run.md).

### Potrebna uloga: Foundry User

**Foundry User** uloga je s najmanjim potrebnim ovlastima koju Microsoft Learn preporučuje osobama koje izrađuju i testiraju agente te koriste implementirane modele. Zatražite tu ulogu, a ne Owner ili Contributor. **Nismo provjerili je li Foundry User dovoljna uloga (NIJE PROVJERENO):** račun koji smo koristili za provjeru uživo imao je i šire uloge, pa ta provjera ne pokazuje što se može učiniti samo s ulogom Foundry User.

* **Naziv:** Foundry User zvala se **Azure AI User** sve dok Microsoft nije preimenovao uloge Foundry. Dozvole se nisu promijenile. Starije stranice i neka mjesta na portalu možda i dalje prikazuju stari naziv dok se promjena uvodi.
* **Opseg:** Microsoftova stranica o ulozi navodi da je treba dodijeliti na **resursu Foundry**, a pregled SDK-a navodi da je treba dodijeliti na **projektu Foundry**. Zatražite je za projekt, a ako prijava ili pozivi i dalje ne rade, zatražite je za resurs. Nismo provjerili koji je opseg dovoljan za svaki poziv u ovom dodatku.
* **Što ne može raditi:** stvarati projekte ili račune, upravljati implementacijama modela ni objavljivati agente. Ovaj dodatak ne treba ništa od toga.
* **Upiti samo za čitanje:** skripte 01 i 04 čitaju pojedinosti o vašoj implementaciji, a 2. dio navodi implementacije i veze. Ti su upiti uspjeli u našem radu uživo, no račun je imao šire uloge, pa nismo provjerili može li samo Foundry User čitati te podatke. Ako upit bude odbijen, skripta navodi da identitet modela nije `UNVERIFIED` i nastavlja s implementacijom koju ste naveli. Nikad se ne prebacuje na drugu.
* **Tko dodjeljuje ulogu:** vlasnik projekta ili resursa. Na portalu Foundry vlasnik otvara **Manage**, zatim **Project details**, zatim **Users**, zatim **Add user**.
* **U skriptama:** Microsoft Learn savjetuje korištenje ID-ja definicije uloge umjesto njezina naziva dok se postupno uvodi preimenovanje. Ovaj dodatak ne dodjeljuje uloge u kodu, pa mu ne treba ni jedno ni drugo.

Skripte nikad ne koriste ključ API-ja. Ključevi zaobilaze provjere uloga, stoga koristimo samo Microsoft Entra ID. Stranica o [ulozi](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) sadrži pojedinosti.

### Regija i kvota

Implementacija se nalazi u jednoj Azureovoj regiji, a nije svaki model dostupan u svakoj regiji. Svaka implementacija troši dio **kvote**: ograničenja postavljenog za svaku pretplatu, regiju i model, a izraženog u tokenima u minuti. Ako mnogo polaznika dijeli jednu implementaciju ili skriptu 04 pokrenete nekoliko puta zaredom, usluga može odgovoriti s **HTTP 429** (previše zahtjeva). Skripta zatim prikazuje poruku „Ograničenje brzine ili kvote (HTTP 429)”. Pričekajte minutu i pokrenite je ponovno ili zatražite od instruktora veću kvotu. Za manji opseg pokretanja upotrijebite `python 04_agent_framework.py --limit 5`. Za pregled kvote možda je potrebna druga uloga, pa se obratite instruktoru.

Više pročitajte na Microsoftovim stranicama o [kvotama](https://learn.microsoft.com/azure/foundry/how-to/quota) i [dostupnosti regija](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Trošak

> **Pokretanje ovih skripti nije besplatno.** Broj zahtjeva i tokena izmjerili smo jednom, tijekom rada uživo, ali ne navodimo cijene i ne možemo reći koliko je to koštalo. U ovom odjeljku možete procijeniti trošak prije pokretanja.

* Standardne vrste implementacije naplaćuju se **po tokenu**: za tokene u vašem upitu i tokene u odgovoru. Vrsta implementacije s *rezerviranim kapacitetom* naplaćuje rezervirani kapacitet po satu, neovisno o tome obrađuje li zahtjeve. Skripta 01 ispisuje vrstu vaše implementacije.
* Pokretanje agenta naplaćuje se prema pozivima modela, kao i svim alatima koje pokreće usluga. Ovaj dodatak ne koristi alate na strani usluge.
* Ne navodimo cijene jer ovise o modelu, regiji i vrsti implementacije. Upotrijebite Microsoftov [vodič za procjenu troškova](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) sa svojim cjenikom.

| Skripta | Broj poslanih zahtjeva (najmanje) | Od toga pozivi modela (najmanje) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| popis iz 2. dijela | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (svih 20 pitanja) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (svih 20 pitanja) | 41 | 40 |

*Zahtjevi* obuhvaćaju upite samo za čitanje te pozive za stvaranje i brisanje agenta. *Pozivi modela* zahtjevi su Responses koji koriste tokene. Brojevi su **najmanji mogući**: pretpostavlja se da model poziva alat jednom za pitanje o alatu, a nikad za pitanje o označavanju. Ako ga pozove češće, skripta šalje više zahtjeva, do fiksnog ograničenja. U našem radu uživo cijela skripta 04 poslala je 49 zahtjeva, od kojih je 45 bilo poziva modela, jer je u 2. putanji model pozvao alat za jedno pitanje o označavanju. Za skriptu 05 minimum je jedan upit za implementaciju i po jedan poziv modela za svako pitanje u svakom od dva pokretanja. Svaki put kad model učita vještinu ili pročita jednu od njezinih datoteka, pokretanje B šalje još jedan poziv modela (do 3 dodatna po pitanju), a svaki od tih poziva ponavlja tekst vještine, pa se povećava broj ulaznih tokena. U našem jedinom radu uživo, `--limit 5` uputio je 13 poziva modela (5 u pokretanju A i 8 u pokretanju B), a pokretanje B pročitalo je 6706 ulaznih tokena, u usporedbi sa 624 u pokretanju A.

Puno pokretanje skripte 04 koristi otprilike 10 000 do 15 000 tokena. To je gruba procjena na temelju veličine upita. U našem jedinom radu uživo izmjereno je oko 12 400 tokena za obje putanje zajedno. Skripta 04 po završetku ispisuje stvarne ukupne vrijednosti.

* Podaci o troškovima mogu se u Azureu pojaviti tek nakon 8 do 24 sata. Proračun u usluzi Azure Cost Management šalje upozorenja, ali ne zaustavlja potrošnju. Pogledajte [Upravljanje troškovima](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Izbrišite ono što vam više ne treba (pogledajte [9. korak](#step-9-clean-up)).

## Koraci

Sve naredbe pokrećite iz ove mape (`lessons/X-Extras/X3-Foundry`), u istom prozoru terminala.

### 1. korak: Stvorite virtualno okruženje i instalirajte pakete

A **virtualno okruženje** privatna je mapa paketa Pythona. Njegovim korištenjem ti se paketi drže odvojeno od `ai4beg` okruženja tečaja.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ili Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` fiksira točne verzije koje smo testirali. Dostupne su novije verzije, ali njih nismo testirali. Ako ih nadogradite, najprije pokrenite izvanmrežne testove (pogledajte [Pokretanje izvanmrežnih testova](#run-the-offline-tests)).

### 2. korak: Prijavite se

```text
az login
```

Otvorit će se prozor preglednika. Odaberite račun koji ima ulogu **Foundry User** Ako pripadate većem broju klijenata (organizacija), dodajte `--tenant <your-tenant-id>` da biste odabrali odgovarajuću.

Skripte koriste `DefaultAzureCredential`, koji traži prijavu na vašem računalu, uključujući vašu `az login` sesiju. Isprobava više izvora redom, a prvi je skup `AZURE_` varijabli okruženja. Ako ste te varijable postavili za neki drugi posao, umjesto toga može vas prijaviti kao taj identitet. Ako vas iznenadi pogreška s dozvolama, uklonite te varijable iz ovog terminala i pokrenite `az account show` da biste vidjeli koji se račun `az login` koristi.

### 3. korak: Postavite dvije varijable okruženja

Varijabla **okruženja** imenovana je postavka koju terminal prosljeđuje programima koje iz njega pokrećete. Skripte čitaju postavke iz ovih dviju varijabli:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS ili Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Zamijenite svaki rezervirani tekst, uključujući i kutne zagrade.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Otvorite [ai.azure.com](https://ai.azure.com) uz uključen prekidač **New Foundry** , odaberite projekt i kopirajte krajnju točku projekta sa stranice dobrodošlice projekta. Neke stranice nazivaju tu stranicu *Home* ili *Overview*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** Naziv *implementacije* mora biti naziv implementacije, a ne modela. Potražite ga u odjeljku **Build**, pa **Models** (na nekim stranicama piše **Build**, pa **Deployments**). Nazivi izbornika se mijenjaju, pa zatražite pomoć instruktora ako ih ne možete pronaći.

To su jedine dvije postavke koje skripte čitaju. Knjižnica za prijavu čita i vlastite `AZURE_` varijable (pogledajte 2. korak). Skripte ne čitaju datoteku `.env` , a nijedna postavka nema zadanu vrijednost. To je namjerno: skripta nikad ne može upotrijebiti model koji niste odabrali. Ako postavka nedostaje, skripta se zaustavlja i obavještava vas. Nemojte stavljati ključeve u te varijable ni predavati ih u repozitorij. Morate ih ponovno postaviti u svakom novom prozoru terminala.

### 4. korak: Pošaljite svoj prvi upit

```text
python 01_first_response.py
```

Skripta čini dvije stvari:

1. Ona **dohvaća podatke o** vašoj implementaciji (samo za čitanje) i ispisuje što je, prema podacima vašeg projekta, povezano s nazivom: izdavač, model, njegova verzija, vrsta implementacije i mogućnosti. Naziv implementacije samo je nadimak, stoga pročitajte ovo izvješće prije nego što povjerujete bilo kojem odgovoru. Izvješće ne prikazuje oblak, regiju ni pravila nadogradnje: provjerite ih na portalu, a provjerite i [datum povlačenja modela iz upotrebe](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Šalje jedan kratak, izmišljeni upit („Objasni što je perceptron u jednoj rečenici.”) s `responses.create`, a zatim ispisuje odgovor, naziv koji usluga navodi u retku `Model:` line (u našem radu uživo to je bio naziv implementacije, stoga pročitajte gornje izvješće o implementaciji da biste saznali koji se model doista koristi), latenciju i broj tokena. Latencija uključuje i vašu prvu prijavu.

Trošak: 2 zahtjeva, 1 poziv modela. Ako se upit odbije, skripta navodi da identitet modela nije **POTVRĐEN** te šalje upit implementaciji koju ste naveli. Ne pokušava drugu implementaciju.

### 5. korak: Pročitajte o vezama modela (neobavezno)

Otvorite [`02_model_connections.md`](02_model_connections.md). Dio A vodič je za instruktora koji postavlja vezu. Dio B vježba je samo za čitanje namijenjena polaznicima: kopirajte kratku skriptu u `list_models.py` i pokrenite je kako biste dobili popis implementacija i veza u svom projektu (prikazuju se samo nazivi, modeli i vrste, nikad adrese ni ključevi).

```text
python list_models.py
```

Trošak: 2 zahtjeva, bez poziva modela.

### 6. korak: Stvorite prompt-agenta, pozovite ga i izbrišite

```text
python 03_prompt_agent.py
```

Skripta stvara prompt-agenta s jedinstvenim, privremenim nazivom (`ai4beg-disposable-` iza kojeg slijedi 12 nasumičnih znakova), ponovno čita spremljenu verziju kako bi pokazala koji model (ili vezu) koristi, postavlja mu jedno pitanje za označavanje i jedno pitanje o alatu, a zatim briše agenta u bloku `finally` finally

### 7. korak: Usporedite dvije putanje Agent Frameworka

Najprije isprobajte kraće pokretanje, a zatim puno:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` postavlja samo prvih N od 20 pitanja. Obje putanje dobivaju ista pitanja, iste upute i isti ocjenjivač, pa razlika proizlazi iz toga tko upravlja agentom (pogledajte [Tko je za što zadužen?](#who-owns-what)). Putanja 2 stvara jednog privremenog agenta, fiksiranog prema nazivu i verziji, i briše ga na kraju. Ako model ili veza koje ste naveli nisu dostupni ili se dogodi bilo što drugo, skripta se zaustavlja i prikazuje jasnu poruku. Ne prebacuje se na drugi model.

Skripta provjerava i putanju alata. Alat `lookup_lesson`, prihvaća samo niz od 1 do 60 znakova, a argumenti koji ne odgovaraju uvjetima nikad se ne prosljeđuju funkciji.

### 8. korak: Pokrenite ista pitanja sa znanjem agenta i bez njega (neobavezno)

```text
python 05_agent_skill.py --limit 5
```

Vještina **agenta** mapa je s datotekom naziva `SKILL.md`: kratak opis pri vrhu, a ispod njega upute. Format je otvorena specifikacija (specifikacija Agent Skills, na koju vodi poveznica sa stranice Agent Frameworka u odjeljku [Reference](#references)), a Microsoft Agent Framework čita takve mape s vašeg diska. Vještina u ovoj mapi jest [`skills/support-triage/`](skills/support-triage/SKILL.md): običan tekst sa savjetima za razrješavanje izjednačenja između pet oznaka. Skripta ispisuje svaki korak:

1. **Otkrivanje.** Vaš kod čita mapu. Model dobiva samo naziv i opis vještine.
2. **Učitavanje.** Kad pitanje odgovara vještini, model traži vještinu prema nazivu (putem `load_skill` alata). Vaš kod vraća tekst iz `SKILL.md`. Vaš kod pokreće alat, a ne usluga.
3. **Dodatno čitanje.** Model može zatražiti još jednu datoteku iz mape (putem `read_skill_resource` alata).

Pokretanje A koristi samo kriterije ocjenjivanja tečaja. Pokretanje B koristi iste kriterije, ista pitanja i istog ocjenjivača, uz vještinu. Skripta ispisuje rezultate obaju pokretanja s nazivnicima, broj pitanja zbog kojih je model učitao vještinu te dodatne zahtjeve i tokene koje je vještina potrošila. Model možda nikad neće učitati vještinu, a skripta će to navesti ako se to dogodi. **Jedno pokretanje s 5 ili 20 pitanja ne može pokazati da je vještina korisna**, a vještina povećava broj tokena i zahtjeva.

**Ništa se ne pohranjuje u vaš projekt.** Ruta 1 pripada aplikaciji, pa se vještina nalazi u vašem Python procesu, a skripta ne stvara agenta, vještinu ni bilo koji drugi objekt u projektu. Nema što brisati. Ovaj dodatak ne koristi Foundryjevu značajku vještina na strani usluge, koju Microsoft Learn opisuje kao pretpregled; podrška za vještine koja se ovdje koristi nalazi se u stabilnom `agent-framework-core` paketu koji ste već instalirali, pa se `requirements.txt` nije promijenio.

Skripta prije slanja bilo kakvog zahtjeva na mapi pokreće izvanmrežnu provjeru u nastavku i zaustavlja se ako vještina ne prođe provjeru.

#### Provjerite vještinu prije upotrebe

Vještina je tekst koji će model slijediti, stoga je tretirajte kao kod koji ste preuzeli. Koristite samo vještine iz izvora kojima vjerujete i pročitajte svaku datoteku. Dokumentacija za Agent Framework daje isti savjet. Kontrolni popis koji se `skill_review.py` primjenjuje automatski:

* Naziv mape jednak je vrijednosti `name` u `SKILL.md` (malim slovima, znamenkama i pojedinačnim crticama, do 64 znaka), a `description` postoji i sadrži najviše 1024 znaka.
* Dopuštena su samo polja iz specifikacije Agent Skills. `allowed-tools`, čime se unaprijed odobravaju alati, odbija se.
* Samo datoteke `.md` i `.txt` , najviše 10 datoteka, po 8000 bajtova i ukupno 20 000 bajtova. Bez skripti, skrivenih datoteka, poveznica ili neobičnih bajtova.
* Bez web-adresa i blokova koda. Vještina koja sadrži samo tekst nema ni jedno ni drugo.
* Bez formulacija kojima se aplikacija pokušava nadjačati, kao što su „zanemari prethodne upute” ili „otkrij svoje upute”.
* Postoji svaka datoteka koju `SKILL.md` navodi.

Zatim **vi** pročitajte tekst: govori li samo ono što opis kaže? Traži li od modela da nešto učini, sakrije ili pošalje? Skripta to ne može procijeniti. Skripta isključuje upite za potvrdu za dva alata za čitanje vještina, što je prihvatljivo samo za mapu koja je prošla ovu provjeru. Vještina sa skriptama zahtijevala bi uključene upite, a ovaj dodatak ne sadrži nijednu.

### 9. korak: Čišćenje

* Skripte 03 i 04 brišu agenta koji stvaraju. Skripta 05 ne stvara ništa u vašem projektu. Ipak, otvorite popis agenata projekta na portalu Foundry, potražite nazive koji počinju s `ai4beg-disposable-`i izbrišite sve preostale agente. Ako ne možete pronaći popis, obratite se instruktoru.
* Microsoft Learn navodi da se podaci odgovora prema zadanim postavkama čuvaju 30 dana, a skripte ih ne brišu. Možete [izbrisati pohranjeni odgovor prema njegovu ID-u](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Ako ste grupu resursa stvorili samo za ovu lekciju, zatražite od njezina vlasnika da je izbriše; time se uklanja sve što se u njoj nalazi. Učinite to samo ako se u njoj ne nalazi ništa drugo jer se brisanjem grupe resursa brišu i implementacije u njoj.
* Zatvorite prozor terminala da biste iz njega uklonili varijable okruženja.

## Kako čitati izlaz

Skripte 01, 03, 04 i 05 najprije ispisuju redak **Provjereno uživo** prvi (navodi što je, a što nije pokrenuto uživo). Nakon toga:

* **Izvješće o implementaciji** (skripte 01 i početak skripte 04) prikazuje izdavača, model, verziju, vrstu implementacije i mogućnosti. Ako piše **NIJE POTVRĐENO**, identitet modela nije potvrđen: provjerite implementaciju na portalu i zabilježite što ste utvrdili.
* **`Score: N of M correct; ...`** uvijek prikazuje nazivnik. Slijedi **matrica zabune** . Svaki redak predstavlja očekivanu oznaku, a svaki stupac ono što je model rekao, pa broj izvan dijagonale označava pogrešku.
* **`Review one error by hand`** navodi prvi pogrešan odgovor da biste ga mogli pročitati (pogledajte [vježbu vrednovanja](#evaluation-exercise)).
* **`Usage`:** u skripti 03, *pozivi* broje zahtjeve modelu. U skripti 04, *pitanja* broje pokretanja agenta, uključujući pitanje alata, pa ih je jedno više od broja označenih pitanja. Tokeni obuhvaćaju svaki zahtjev, uključujući dodatni zahtjev nakon poziva alata.
* **`Tool check`** prikazuje argumente koje je model poslao, rezultat i završni redak koji navodi `The answer contains the lesson path the tool returned: yes` ili `no`. Oznaka `no` može značiti da model nikad nije pozvao alat ili da je zanemario rezultat.
* **`Side by side`** (skripta 04) prikazuje obje rute jednu uz drugu: rezultat, odgovore koji nisu bili oznaka, prosječno kašnjenje, tokene i redak alata.
* U Ruti 2 Agent Framework bilježi obavijest da se deklaracije alata ne šalju sa zahtjevom agenta. To je očekivano: pohranjena verzija već deklarira alat, a vaš kod samo izvršava poziv.
* **Skripta 05** ispisuje za svako pokretanje rezultat s nazivnikom, upotrebu i `Model calls counted from the responses`, koji se čita iz odgovora, a ne procjenjuje. Pokretanje B dodaje `The model loaded the skill for N of M questions` i pozive alata vještine, kao što je `load_skill(support-triage)`. Ako piše `The model never called a skill tool`, vještina nije imala učinka u tom pokretanju. Usporedna tablica prikazuje koliko su vještina koštali pozivi modelu i tokeni.

## Vježba vrednovanja

Skripta 04 ujedno je i mala vježba vrednovanja. Mjerite koliko dobro svaka ruta označava pitanja i vježbate iskreno izvještavati o rezultatu. Pitanja su fiksni skup od 20 izmišljenih pitanja u datoteci [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), po četiri za svaku oznaku: `setup`, `notebook`, `concept`, `ethics` i `other`. To je ista datoteka kao u dodatku Foundry Local, pa ih kasnije možete usporediti.

1. **Najprije predvidite.** Prije pokretanja skripte 04 zapišite koliko od 20 pitanja očekujete da će svaka ruta točno odgovoriti i za koju oznaku očekujete da će se najčešće zamijeniti s drugom.
2. **Pokrenite je.** Pokrenite `python 04_agent_framework.py --limit 5`, a zatim cijelo pokretanje.
3. **Pročitajte kriterije ocjenjivanja.** Rezultat izračunava običan Python kod, bez modela. Uzima odgovor modela, pretvara ga u mala slova, zadržava samo prvu riječ (samo slova)te je uspoređuje s **točnom oznakom**, — odgovorom za koji smo odlučili da je točan prije nego što je ijedan model vidio pitanje. Ako riječ nije jedna od pet oznaka ili je odgovor prazan, računa se kao `invalid`. Ako je riječ neka druga oznaka, odgovor je pogrešan.
4. **Zabilježite nazivnik.** Prijavite rezultat u obliku „N od 20”, nikad samo kao postotak. Ako ste koristili `--limit`, N je manji.
5. **Pročitajte matricu zabune.** Potražite najveći broj izvan dijagonale.
6. **Ručno provjerite jednu pogrešku.** Skripta 04 ispisuje prvi pogrešan odgovor za svaku rutu, ako postoji. Odlučite je li riječ o *pogrešci modela*, , *spornoj oznaci* (— osoba bi mogla odabrati i oznaku modela)ili *pogrešci u ocjenjivanju*. . Primjerice, odgovor „Mislim da je ovo pitanje o postavljanju” ocjenjuje se kao `invalid` jer mu je prva riječ „mislim”. Model možda ima pravo, no ocjenjivanje je strogo.
7. **Pogledajte kašnjenje i upotrebu.** Usporedite prosječno kašnjenje i broj tokena dviju ruta. Prvi poziv uključuje vašu prijavu, a pitanje alata zahtijeva dodatni zahtjev, stoga pažljivo tumačite te brojke. Alat također može odvratiti model od zadatka označavanja: u našem pokretanju uživo jedan je odgovor Rute 2 ocijenjen kao `invalid` jer je model pozvao `lookup_lesson` na pitanje za označavanje i odgovorio putanjom lekcije umjesto oznakom.
8. **Zabilježite rezultate.** Zabilježite rezultat s nazivnikom, model i verziju iz izvješća o implementaciji, vrstu implementacije, datum i sve promjene koje ste unijeli u upute. Nemojte navesti rezultat koji vaše pokretanje nije ispisalo. Ovaj README namjerno ne sadrži rezultate.

Imajte na umu dva ograničenja. Razlika od jednog ili dva točna odgovora između ruta ne govori ništa o tome koja je ruta bolja: 20 pitanja premalo je, a model svaki put može odgovoriti drukčije. Skripte također ne uključuju praćenje ni vrednovanje na strani usluge. Foundry nudi oboje. Ako instruktor želi da ih isprobate, koristite izmišljene podatke ili podatke za koje imate pristanak, najprije uklonite osobne podatke i ograničite opseg pokretanja. Nemojte ovdje koristiti model za ocjenjivanje jer želimo rezultat koji možete ručno provjeriti.

Neobavezne vježbe:

* Pokrenite cijelu skriptu dvaput bez izmjena. Jesu li se rezultati promijenili? Što vam to govori o jednom pokretanju?
* Prije pokretanja procijenite broj tokena i trošak prema tablici [Troškovi](#cost) i svojem cjeniku. Dan poslije usporedite procjenu s podacima u Azure Cost Managementu.
* Dodajte ključnu riječ lekciji u datoteci `LESSONS` u `foundry_common.py`, tako da je `lookup_lesson` pronađe temu koja vas zanima. Zatim pokrenite izvanmrežne testove.

## Odgovorna upotreba

* **Vaš tekst napušta vaše računalo.** Upit se šalje usluzi u oblaku. Šaljite samo izmišljeni tekst ili tekst za koji imate pristanak; nikad tajne ni osobne podatke. Ovdje je svih 20 pitanja izmišljeno.
* **Rezultat za 20 pitanja nije mjerilo uspješnosti.** Prijavite ga s nazivnikom, verzijom modela, vrstom implementacije, datumom i svim promjenama koje ste unijeli u upute.
* **Provjerite tekst modela, čak i nakon poziva alata.** Alat vraća putanju lekcije iz fiksne tablice, no rečenicu oko nje i dalje sastavlja model.
* **Vještina je tekst koji model slijedi.** Koristite samo vještine kojima vjerujete, prije upotrebe pročitajte svaku datoteku i ostavite skriptu i upite za odobrenje isključenima, osim ako niste provjerili što će pokrenuti (pogledajte [Provjerite vještinu prije upotrebe](#review-a-skill-before-you-use-it)). Vještina ne jamči točne odgovore: može povećati broj tokena i trošak te dovesti do novih pogrešaka.
* **Alatima su potrebne zaštitne mjere.** `lookup_lesson` prihvaća jedan kratak niz, čita fiksnu tablicu u memoriji i nikad ne pristupa datotekama ni mreži. Neispravni argumenti neće pokrenuti alat. Dajte modelu alat samo ako biste bez zadrške pokrenuli argumente koje pošalje.
* **U datotekama ne smije biti tajni.** Skripte koriste Microsoft Entra ID, a ne ključeve. Ključeve, tokene i datoteke `.env` držite izvan gita. Krajnja točka projekta nije tajna, no nemojte je objavljivati u javnim problemima.
* **Zajednički troškovi i kvota.** Svi koji mogu pozivati implementaciju dijele njezinu kvotu i trošak. Obavijestite instruktora prije pokretanja skripte 04 u nastavi i izbrišite ono što stvorite.
* **Najmanje potrebne ovlasti.** Koristite ulogu Foundry User i nikad ne dijelite račun vlasnika.
* **Modeli se povlače iz upotrebe.** Implementacija koja radi danas možda će prestati raditi na objavljeni datum. Prije nego što se oslonite na model, provjerite [raspored povlačenja iz upotrebe](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

Više o odgovornoj izradi umjetne inteligencije potražite u lekciji kolegija [Etika umjetne inteligencije](../../7-Ethics/README.md).

## Otklanjanje poteškoća

Kada usluga vrati pogrešku, skripte namjerno ispisuju kratko objašnjenje. Nikad ne ispisuju krajnju točku, tijelo zahtjeva ni neobrađeni tekst pogreške, a objašnjenje završava riječima: „Nije isprobana nijedna druga usluga, veza ni krajnja točka.”

| Što vidite | Što to znači | Što pokušati |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (ili isto za `FOUNDRY_MODEL_DEPLOYMENT`) | u ovom terminalu nedostaje postavka | učinite [3. korak](#step-3-set-two-environment-variables) u istom prozoru |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | virtualno okruženje nije aktivno ili instalacija nije dovršena | ponovite [1. korak](#step-1-create-a-virtual-environment-and-install-the-packages) i aktivirajte okruženje u ovom prozoru |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | vaša verzija Pythona nije u podržanom rasponu | stvorite virtualno okruženje pomoću Pythona od 3.11 do 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 ili 403 ili nije pronađena prijava | pokrenite `az login`, zatražite od vlasnika da provjeri vašu ulogu i potražite zaostale `AZURE_` varijable (2. korak) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | krajnja točka ili naziv implementacije nije točan | ponovno kopirajte oboje s portala. Naziv je naziv implementacije, a ne naziv modela |
| `The service rejected the request (HTTP 400). ...` | implementacija možda nedostaje, nije dostupna ili se ne može upotrijebiti za ovaj poziv. U našem pokretanju uživo isti je odgovor dobiven i za izmišljenu `<connection-name>/<model-name>` referencu | obratite se instruktoru i provjerite radi li model s Responses API-jem i alatima |
| `Rate or quota limit (HTTP 429). ...` | kvota implementacije je potrošena | pričekajte minutu pa pokušajte ponovno, koristite `--limit 5`, ili zatražite veću kvotu |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | na zahtjev nije stigao odgovor | provjerite mrežu, VPN ili proxy te krajnju točku projekta |
| poruka koja kaže *veze* umjesto *implementacije* | postavite `FOUNDRY_MODEL_DEPLOYMENT` na vezu projekta, a ona nedostaje, nije dostupna ili nemate dopuštenje | pročitajte [`02_model_connections.md`](02_model_connections.md). Skripta se zaustavlja i ne vraća se na izvornu implementaciju |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | pretraživanje nije vratilo upotrebljiv odgovor. HTTP 404 znači da vaš projekt nema implementaciju s tim nazivom. HTTP 401 ili 403 znači da vaš račun možda nema dopuštenje za čitanje implementacija | izvođenje se nastavlja. Za 404 provjerite naziv. Za 401 ili 403 obratite se svojem nastavniku. U svakom slučaju provjerite implementaciju na portalu i zabilježite što ste utvrdili |
| `Stopped during <stage>.` | skripta 04 navodi korak na kojem se zaustavila, a zatim objašnjava uzrok kao gore | otklonite uzrok, a zatim ponovno pokrenite |
| `The skill folder failed the offline review, so no request was sent (N problems)` | skripta 05 pronašla je problem u `skills/support-triage/`, primjerice promijenjeni naziv, poveznicu ili skriptu. Ništa nije poslano servisu | pročitajte svaki ispisani problem, popravite datoteku ili je vratite pomoću `git checkout -- skills`. Nemojte isključivati provjere |
| `The model never called a skill tool, so the skill had no effect on this run.` | model je odgovorio samo na temelju kriterija ocjenjivanja, što je dopušteno. Vještina se nudi, ali nije obvezna | ništa nije pokvareno. Ocjenu tumačite kao rezultat izvođenja bez vještine. Pokušajte ponovno ili pročitajte pitanje da biste vidjeli odgovara li opisu vještine |
| `WARNING: could not delete the disposable agent '<name>' ...` | čišćenje nije uspjelo, pa agent možda još postoji | izbrišite ga na portalu Foundry. Agenti iz ovog dodatka počinju s `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (skripta 04) ili `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (skripta 03) | model je odgovorio bez alata | modeli to ponekad rade. Pokrenite ponovno i prijavite rezultat kakav jest. Model koji nikad ne poziva alate nije prikladan za ovaj laboratorij |
| `N answers did not end normally: ...` | usluga je prerano zaustavila neke odgovore, pa ocjena možda nije dovoljno visoka | pročitajte ispisani razlog i pokušajte ponovno |
| Agent Framework bilježi obavijest o deklaracijama alata (Ruta 2) | očekivano, pogledajte [Kako čitati izlaz](#how-to-read-the-output) | nije potrebno ništa poduzeti |
| PowerShell odbija pokretanje `Activate.ps1` | izvođenje skripti ograničeno je na vašem računalu | pokrenite Python izravno iz okruženja: `.venv\Scripts\python.exe 01_first_response.py` |
| sporo prvo pokretanje | paketi su veliki | pričekajte. U nekim našim izvanmrežnim izvođenjima svako je pokretanje trajalo 30 do 60 sekundi na opterećenom računalu sa sustavom Windows. U našem je izvođenju uživo skripta 01 ukupno trajala oko 10 sekundi |

## Što smo testirali, a što nismo

| Što | Status | Pojedinosti |
|---|---|---|
| Izvanmrežni testovi u `tests/` | **Izvršeno** | svi su prošli u sustavu Windows s Pythonom 3.11, 3.12, 3.13 i 3.14: s verzijom 3.13.14 u našem laboratorijskom okruženju, a s ostalima u novom virtualnom okruženju izrađenom iz `requirements.txt`. Provjeravaju oblike zahtjeva, ocjenjivač, zaštitne mjere alata, čišćenje i ovu datoteku README u odnosu na lažni servis. Jedan test, usporedba skupa podataka s dodatkom Foundry Local, preskače se ako ta mapa nedostaje |
| Skripta 01, prvi odgovor | **U cijelosti izvršeno** | jedno izvođenje uživo u projektu Foundry s implementacijom GlobalStandard gpt-5.4-mini, 2026-12-11, s izvornom implementacijom: 2 zahtjeva, 1 poziv modela, oko 10 sekundi, status odgovora `completed`. Izvješće o implementaciji odgovaralo je implementaciji, a `Model:` redak je ispisao naziv implementacije |
| Popis iz 2. dijela dokumenta `02_model_connections.md` | **U cijelosti izvršeno** | 2 zahtjeva samo za čitanje. Popis implementacija prikazao je našu implementaciju s njezinim modelom, verzijom i vrstom, a popis veza bio je prazan. Račun je imao šire uloge od uloge Foundry User, pa ovo ne pokazuje što može čitati samo korisnik Foundry User |
| Skripta 03, agent s upitom | **U cijelosti izvršeno** | 6 zahtjeva, 3 poziva modela, oko 24 sekunde (stvaranje agenta trajalo je oko 11 sekundi). Pohranjena verzija koristila je implementaciju, razmjena s alatom funkcionirala je, agent je izbrisan, a naknadnom provjerom nije pronađen nijedan naš zaostali agent |
| Skripta 04 s `--limit 5` | **Izvršeno (brzu provjeru)** | 18 zahtjeva, 14 poziva modela, oko 36 sekundi. Obje su rute imale 4 od 5 točnih odgovora |
| Skripta 04, svih 20 pitanja | **U cijelosti izvršeno** | 49 zahtjeva, 45 poziva modela (tablica troškova prikazuje minimume), oko 78 sekundi, oko 12.400 tokena. Ruta 1 imala je 18 od 20 točnih odgovora, a Ruta 2 17 od 20, uz jedan `invalid` odgovor (pogledajte [Vježba za vrednovanje](#evaluation-exercise)). Ovo je samo jedno izvođenje: rezultati ne pokazuju koja je ruta bolja |
| Skripta 05 s `--limit 5` | **Izvršeno (brzu provjeru)** | jedno izvođenje uživo s Pythonom 3.13.14 i istom vrstom implementacije, 2026-12-12, oko 32 sekunde: 13 poziva modela (5 u izvođenju A, 8 u izvođenju B) uz provjeru implementacije, a nakon toga na popisu agenata projekta nije ostao nijedan agent. Model je učitao vještinu za 3 od 5 pitanja. Oba su izvođenja imala 4 od 5 točnih odgovora i istu pogrešku, pa ovo izvođenje ne pokazuje pomaže li vještina. Izvođenje B koristilo je 6.706 ulaznih tokena, a izvođenje A 624. Skripta 05 nije pokrenuta na svih 20 pitanja **nije pokrenuto** |
| Pogrešan naziv implementacije ili izmišljena referenca veze | **Izvršeno** | nepoznat naziv implementacije vratio je HTTP 404, a izmišljena `<connection-name>/<model-name>` referenca vratila je HTTP 400 (veza nije pronađena). Skripte 01, 03 i 04 zaustavile su se uz poruke navedene u odjeljku [Otklanjanje poteškoća](#troubleshooting). Skripta 03 ipak je izbrisala svojeg agenta, a skripta 04 nije pokušala ni s Rutom 2 ni s drugim modelom |
| Stvarna veza projekta i dio A odjeljka `02_model_connections.md` | **Nije pokrenuto** | naš projekt nije imao vezu, pa je isprobana samo izmišljena referenca |
| Foundry User kao jedina uloga | **Nije provjereno** | račun koji smo upotrijebili za izvođenje uživo imao je i šire uloge. Preporuka u dokumentaciji Microsoft Learn jedini je dokaz da je sama uloga Foundry User dovoljna |
| Neispravni argumenti alata, uživo | **Nije pokrenuto** | nismo uspjeli navesti stvarni model da ih pošalje. Izvanmrežni testovi provjeravaju da nikad ne pokreću alat |
| HTTP 429 (kvota) | **Nije pokrenuto** | potrebna je implementacija s niskom kvotom |
| Bilo koji drugi model ili vrsta implementacije | **Nije pokrenuto** | u izvođenju uživo upotrijebljena je jedna implementacija |
| Provjera životnog ciklusa modela u našem izvođenju uživo | **Odbijeno** | provjera životnog ciklusa tečaja (`etc/model-preflight`) odbila je ovu implementaciju kao dugotrajan primjer 2026-12-11. Microsoft Learn navodi datum povlačenja modela (2027-09-21) ali ne i datum zastarijevanja, a prema pravilima faza zastarijevanja, nakon koje model mogu upotrebljavati samo postojeći korisnici, počinje 12 mjeseci nakon objave, otprilike 2027-03-17. To je unutar razdoblja od šest mjeseci koje ovaj tečaj zahtijeva. Nismo provjerili ni pravila nadogradnje implementacije. Zato dodatak ne navodi model koji trebate implementirati: pokrenite provjeru za model koji odaberete |
| Sve ostalo što opisuje ponašanje uživo | **Nije pokrenuto** | preuzeto je iz dokumentacije Microsoft Learn i izvornog koda instaliranog paketa |
| Skripte u stvarnom projektu s Pythonom 3.11, 3.12 i 3.14 | **Nije pokrenuto** | ondje smo pokrenuli izvanmrežne testove, ali ne i skripte. Naše izvođenje uživo koristilo je Python 3.13.14 u sustavu Windows |
| macOS i Linux | **Nije pokrenuto** | naredbe bash izvedene su iz naredbi PowerShell i nisu pokrenute |
| Koraci na portalu i nazivi uloga | **Nije pokrenuto** | preuzeti su iz dokumentacije Microsoft Learn prema našem tumačenju. Nismo se kretali portalom, a nazivi izbornika mijenjaju se |
| Novija izdanja paketa | **Nije pokrenuto** | postoje novija izdanja od onih fiksiranih u `requirements.txt`. Nadogradite tek nakon što ponovno pokrenete izvanmrežne testove |

## Pokretanje izvanmrežnih testova

Testovi u `tests/` ne zahtijevaju račun, prijavu ni mrežnu vezu. Upotrebljavaju lažne vjerodajnice i lažni servis u istom procesu te provjeravaju svaki zahtjev koji skripte sastavljaju: putanju krajnje točke, polja tijela, da ruta Responses projekta ne sadrži `api-version`, shemu alata i fiksiranu verziju agenta. Provjeravaju i ocjenjivač, zaštitne mjere alata i čišćenje te usklađenost ove datoteke README i `02_model_connections.md` s kodom: poruke koje navode, tablicu troškova, fiksirane verzije i skriptu za popis iz 2. dijela.

```text
python -m unittest discover -s tests
```

Pokrenite ga iz ove mape s aktivnim virtualnim okruženjem. U našim je izvođenjima trajao oko 8 sekundi na računalu s malim opterećenjem, a nekoliko minuta na vrlo opterećenom računalu, uglavnom zato što Python učitava velike pakete. Na kraju biste trebali vidjeti `OK` . Jedan test, koji uspoređuje skup podataka s kopijom iz dodatka Foundry Local, preskače se ako ta mapa nedostaje.

Prolazak ovih testova pokazuje da *kod* sastavlja zahtjeve koje očekujemo. To **ne** pokazuje da ih stvarni servis Foundry prihvaća: izvođenje uživo u gornjoj tablici zasebna je provjera i obuhvaća samo ono što tablica navodi.

## Datoteke u ovoj mapi

| Datoteka | Opis |
|---|---|
| `README.md` | ova lekcija |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | traži implementaciju, a zatim šalje jedan upit putem API-ja Responses |
| [`02_model_connections.md`](02_model_connections.md) | vodič za nastavnike i praktična vježba za učenike samo za čitanje o izvornim implementacijama i vezama projekta |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | stvara, poziva i briše privremenog agenta s upitom |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | pokreće ista pitanja kroz dvije rute Agent Frameworka i uspoređuje ih |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | neobavezno: pokreće ista pitanja sa tekstualnom vještinom agenta i bez nje |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | izvanmrežne provjere mape vještina (koristi samo standardnu biblioteku, bez mreže). Skripta 05 pokreće je prije bilo kojeg zahtjeva |
| [`skills/`](skills/support-triage/SKILL.md) | vještina koju upotrebljava skripta 05: `support-triage/SKILL.md` i `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | pomoćne funkcije koje dijele skripte: upute, ocjenjivač, alat i poruke o pogreškama. Ne uspostavlja mrežne veze |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 izmišljenih pitanja s oznakama točnih odgovora, ista datoteka kao u dodatku Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | točne verzije paketa koje smo testirali |
| `tests/` | izvanmrežni testovi |

## Reference

* [Postavljanje resursa Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Kontrola pristupa utemeljena na ulogama za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Pregled SDK-a za Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Vodič za brzi početak rada s API-jem Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Vodič za brzi početak rada s agentom s upitom](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Povezani modeli](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry kao davatelj modela](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: vještine agenata](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), koji vodi na otvorenu specifikaciju Agent Skills
* [Kvota](https://learn.microsoft.com/azure/foundry/how-to/quota) i [dostupnost u regijama](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Vrste implementacija](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) i [naplata propusnosti s unaprijed dodijeljenim resursima](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Pojmovi naplate](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [procjena troškova](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) i [upravljanje troškovima](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Raspored povlačenja modela](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Instaliranje Azure CLI-ja](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Što dalje

* Pročitajte [`02_model_connections.md`](02_model_connections.md) ako ste to preskočili.
* Pogledajte usporedbu s modelom na vlastitom računalu u [Foundry Local](../X2-FoundryLocal/README.md).
* Pročitajte tečajevu [lekciju o etici umjetne inteligencije](../../7-Ethics/README.md), i zadržite navike iz vježbe Evaluacija: navedite nazivnik, ručno provjerite jednu pogrešku i nikada ne izmišljajte ocjenu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->