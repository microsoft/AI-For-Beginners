# Uporabite Microsoft Foundry v oblaku (Izbirni dodatek)

> **V živo preverjeno s projektom Foundry z uvedbo GlobalStandard gpt-5.4-mini, 11. 12. 2026**, in samo z izvorno uvedbo. **Ni preverjeno v živo:** povezave projekta, drugi modeli, Foundry User kot edina vloga, omejitve HTTP 429, nepravilni argumenti orodij in kateri koli sistem razen sistema Windows s Pythonom 3.13 (glejte [Kaj smo preizkusili in česa nismo](#what-we-tested-and-what-we-did-not)).
>
> **Za ta dodatek potrebujete naročnino Azure, uporaba pa je lahko plačljiva** (glejte [Stroški](#cost)). Če nimate naročnine, začnite z [Foundry Local](../X2-FoundryLocal/README.md), ki zažene model v vašem računalniku brez računa.

Dobrodošli! V večini tečaja se vaša koda izvaja v vašem računalniku. Ta izbirni dodatek pokaže, kaj se spremeni, ko se model izvaja v **oblaku**, znotraj **projekta Microsoft Foundry** , ki je v vaši ali učiteljevi lasti. Poslali boste prvo zahtevo, izvedeli, kako modeli dostopajo do projekta, ustvarili majhnega **agenta s pozivom**, in nato skozi dve poti v **Microsoft Agent Framework**, izvedli istih 20 vprašanj za označevanje, da boste lahko poti primerjali z enotno rubriko.

Nobena od drugih lekcij ni odvisna od te, zato jo lahko zdaj preskočite in se k njej vrnete, kadar koli želite.

| Del | Datoteka | Kaj boste naredili |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Preverite, kateri model je za imenom vaše uvedbe, nato pa pošljite kratek izmišljen poziv |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Spoznajte dva načina, kako model dostopa do projekta, in naštejte, kaj vsebuje vaš projekt (samo za branje) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Ustvarite različicno določenega agenta s pozivom in začasnim imenom, ga pokličite in izbrišite |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Pošljite ista vprašanja z isto rubriko skozi dve poti Agent Framework in ju primerjajte |
| 5 (izbirno) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Izvedite ista vprašanja z majhno besedilno **zmožnostjo agenta**, in preverite, kdaj jo model naloži |

## Kaj se boste naučili

* Kaj so projekt Foundry, končna točka projekta in uvedba modela
* Kako se prijaviti z Microsoft Entra ID namesto s ključem API in katero vlogo potrebujete
* Kako poslati zahtevo API-ju Responses z Azure AI Projects SDK in kako preveriti, kateri model se dejansko skriva za imenom uvedbe
* Razlika med izvorno uvedbo in povezavo projekta z modelom v drugem viru
* Kako ustvariti, poklicati in izbrisati različicno določenega agenta s pozivom
* Kako se agent v lasti aplikacije razlikuje od agenta, ki ga upravlja storitev, pri uporabi iste naloge in iste rubrike
* Kako ocenjevati odgovore z enotno rubriko, navesti imenovalec in ročno pregledati eno napako
* Kaj je zmožnost agenta, kako postopoma doseže model in kako pregledati zmožnost, preden ji zaupate (izbirni 5. del)
* Koliko lahko stanejo prva zahteva, zagon agenta in celotna lekcija, še preden jih izvedete

## Kaj je Microsoft Foundry?

**Microsoft Foundry** je Microsoftova oblačna platforma za gradnjo aplikacij in agentov z umetno inteligenco. Delo organizirate v **projektu**. Projekt vsebuje vaše **uvedbe modelov**, agente in povezave z drugimi viri ter ima en spletni naslov, **končno točko projekta**. Vaša koda se prijavi z **Microsoft Entra ID**, storitvijo za prijavo, ki ščiti vaš račun Azure, storitev pa prek **vloge**.

določi, kaj lahko vaš račun počne. Nekaj izrazov, ki jih uporablja ta dodatek:

| Izraz | Kaj pomeni tukaj |
|---|---|
| Projekt Foundry | delovni prostor v vaši naročnini Azure, ki vsebuje vaše uvedbe, agente in povezave |
| končna točka projekta | spletni naslov vašega projekta v obliki `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Ni skrivnost, vendar ga ne objavite |
| uvedba modela | poimenovana kopija modela, ki jo lahko pokliče vaš projekt. Ime izbere oseba, ki jo ustvari, zato je ime uvedbe vzdevek in ne dokaz, za kateri model gre |
| API Responses | oblika zahtev, ki jo skripti uporabljajo za pošiljanje poziva in prejem odgovora. Na končni točki projekta je združljiva z API-jem OpenAI Responses |
| Microsoft Entra ID | Microsoftova storitev za prijavo. Enkrat se prijavite z `az login`, skripti pa to prijavo znova uporabijo. Ključ API ni potreben |
| vloga | nabor dovoljenj v Azure. Vloga z najmanjšimi potrebnimi pravicami za ta dodatek je **Foundry User** (glejte [Potrebna vloga](#the-role-you-need-foundry-user)) |
| žeton | majhen del besedila, približno kratka beseda ali del besede. Modeli berejo in zapisujejo žetone, storitev pa običajno zaračunava glede na število žetonov |
| agent s pozivom | model, navodila in izbirna orodja, shranjeni v projektu pod imenom in številko različice |
| orodje | običajna funkcija, za katero lahko model *zaprosi* vašo kodo, da jo izvede. Tukaj gre za iskanje po lekcijah tečaja, ki omogoča samo branje |
| Microsoft Agent Framework | Microsoftova odprtokodna knjižnica za gradnjo agentov v Pythonu in .NET. Ta dodatek uporablja njen paket za Python |

Ime Foundry se je sčasoma spreminjalo. Na starejših straneh in posnetkih zaslona je lahko navedeno *Azure AI Foundry* ali *Azure AI Studio*, spremenila so se tudi imena vlog. Portal Foundry ima stikalo **New Foundry** . Prepričajte se, da je vključeno, saj se spodnja navodila nanašajo na novi portal.

## Foundry Local ali gostovani projekt Foundry?

Obe poti uporabljata besedo *Foundry*, , vendar gre za različni stvari. Foundry Local zažene model v vašem računalniku. Gostovani projekt Foundry ga zažene v oblaku.

| | Foundry Local ([drugi dodatek](../X2-FoundryLocal/README.md)) | Gostovani projekt Foundry (ta dodatek) |
|---|---|---|
| Kje se model izvaja | v vašem računalniku | v oblaku, v regiji Azure vaše uvedbe |
| Kaj potrebujete | brez računa, ključa ali plačila | naročnino Azure, projekt Foundry, uvedbo modela in vlogo |
| Stroški | za storitev jih ni. Uporablja procesor in disk vašega računalnika | običajno se zaračunava glede na število žetonov, zato je vsak zagon plačljiv |
| Prijava | ni je | Microsoft Entra ID (`az login`) |
| Kateri model | tisti, ki ga izberete in prenesete | tisti, ki se skriva za imenom vaše uvedbe. Ime ni identiteta, zato ga skript 01 prebere nazaj |
| Kam gre vaše besedilo | pozivi in odgovori se obdelujejo v vašem računalniku | vaši pozivi se pošljejo storitvi. Uporabljajte samo izmišljene podatke ali podatke, za katere imate dovoljenje |
| Kdo skrbi, da je model na voljo | vi, kot datoteko na svojem disku | storitev in lastnik uvedbe. Modeli se umaknejo po objavljenem urniku |
| Kaj gre lahko narobe | velik prenos, počasen računalnik | težave s prijavo ali vlogo, omejitve kvote (HTTP 429), manjkajoča ali umaknjena uvedba, nepričakovan račun |
| Primerno za | učenje brez računa | skupni razredni projekt, agente, ki jih storitev shrani za vas, in urjenje navad, potrebnih za resnične projekte |

Če ste v vsem tem novi, najprej opravite dodatek [Foundry Local](../X2-FoundryLocal/README.md) . To je prvi korak: naročnina ni potrebna, nauči pa vas idej ocenjevanja, ki jih ta dodatek znova uporablja.

Gostovani model lahko pokličete tudi neposredno prek naslova vira Azure, ki ga vsebuje, brez projekta. Ta pot nima agentov, vrednotenj ali orodij platforme Foundry, zato je ta dodatek ne uporablja in je nismo preizkusili.

## Kdo je lastnik česa?

Skript 01 je najpreprostejši primer: vaša koda pošlje poziv neposredno uvedbi v vašem projektu, shranjen pa ni nič razen odgovora (glejte [Stroški](#cost)). Skripta 03 in 04 dodata *agente*, in beseda *agent* ima lahko dva različna pomena. Preden zaženete skript 04, preberite to tabelo:

| | Pot 1: v lasti aplikacije (`Agent` + `FoundryChatClient`) | Pot 2: upravljana s strani storitve (`FoundryAgent`) |
|---|---|---|
| Kaj je to | an `Agent` objekt, ki obstaja v vašem procesu Python in kliče vašo uvedbo | odjemalec agenta, ki je shranjen v vašem projektu in vezan na ime ter številko različice |
| Kdo je lastnik navodil in rubrike | vaš skript | shranjena različica agenta (skript 04 iz istega besedila ustvari začasnega agenta) |
| Kdo določi orodje | vaš skript | shranjena različica agenta |
| Kdo izvede funkcijo | vaš skript | vaš skript. Storitev je nikoli ne izvede `lookup_lesson`; vašo kodo zaprosi, naj jo izvede |
| Kateri model | uvedba z imenom, navedenim v `FOUNDRY_MODEL_DEPLOYMENT` | modelu (ali povezavi) shranjeni v različici agenta. Agent Framework pri tej poti ne nastavi modela |
| Kaj se shrani v vašem projektu | odgovori, ki so privzeto shranjeni 30 dni | agent in njegove različice ter odgovori |
| Kaj morate počistiti | ničesar, kar ste ustvarili ročno | začasnega agenta. Skripti ga izbrišejo v bloku `finally` block |
| Za kaj plačate | žetone modela | žetone modela (zagon agenta se zaračuna glede na klice modela in morebitna orodja; ta dodatek ne uporablja orodij na strani storitve) |

* **Vsako vprašanje se začne na novo** pri obeh poteh. Znotraj enega vprašanja se nadaljnja zahteva po klicu orodja sklicuje na prejšnji odgovor z njegovim ID-jem: obe poti za to nadaljnjo zahtevo pošljeta `previous_response_id` . Naš preizkus v živo je potrdil, da resnična storitev sprejme to nadaljnjo zahtevo v skriptu 03 in pri obeh poteh v skriptu 04.
* An `Agent` v vašem procesu Python je **ne** agent, gostovan v Foundry. Uvedba gostovanega agenta in gradnja sistemov z več agenti ne spadata v obseg tega dodatka.
* Skripti ne uporabljajo starejšega API-ja Assistants (niti niti izvajanj) niti funkcij, ki so na voljo samo v predogledu.

## Pred začetkom

Pri pouku projekt, uvedbo in vlogo običajno pripravi učitelj. Če delate sami, si oglejte Microsoftov [hitri začetek za nastavitev virov Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) , kjer je opisano, kako to storiti.

| Kaj potrebujete | Podrobnosti |
|---|---|
| Naročnino Azure | svojo, šolsko ali učiteljevo. Ta dodatek je lahko plačljiv, zato najprej preberite [Stroški](#cost) to |
| Projekt Foundry | ustvarjen na portalu Foundry na naslovu [ai.azure.com](https://ai.azure.com) z vključenim stikalom **New Foundry** . Potrebujete končno točko projekta |
| Uvedbo modela v tem projektu | uvedbo modela, ki podpira API Responses in klice orodij, v regiji, kjer imate kvoto. Ta dodatek ne priporoča modela: vprašajte učitelja, katero uvedbo uporabiti. Na voljo naj ostane vsaj šest mesecev po pouku, zato preverite datum umika |
| Prijavo Microsoft Entra | vmesnik Azure CLI, v katerega ste prijavljeni z računom `az login` ([namestite ga](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Vlogo | **Foundry User** v svojem projektu ali viru Foundry (glejte spodaj) |
| Python | od različice 3.11 do 3.14. Zunaj tega razpona se skripti ustavijo s sporočilom. Naš preizkus v živo je uporabil Python 3.13.14 v sistemu Windows. Naši preskusi brez povezave so uspešni v sistemu Windows s Pythonom 3.11, 3.12, 3.13 in 3.14 |
| Prostor na disku | približno 110 MB za pakete Python |
| Čas | enkrat izmerjeno v sistemu Windows, zato ne gre za zagotovilo: skript 01 je potreboval približno 10 sekund, skript 03 približno 24 (ustvarjanje agenta je trajalo približno 11 od teh sekund), skript 04 z `--limit 5` približno 36, celoten skript 04 pa približno 78 sekund. Prijava lahko traja približno sekundo dlje, medtem ko knjižnica za prijavo poskusi uporabiti druge vire poverilnic, preden uporabi vašo `az login` sejo. Prvi zagon vsakega skripta lahko traja dlje, ker Python naloži velike pakete (v nekaterih naših preskusih brez povezave na obremenjenem računalniku Windows od 30 do 60 sekund) |

Če Pythona za tečaj še niste nastavili, začnite z navodili [Kako zagnati kodo](../../0-course-setup/how-to-run.md).

### Potrebna vloga: Foundry User

**Foundry User** je vloga z najmanjšimi potrebnimi pravicami, ki jo Microsoft Learn priporoča osebam, ki gradijo in preizkušajo agente ter uporabljajo uvedene modele. Zaprosite zanjo, ne za vlogo Owner ali Contributor. **Nismo preverili, ali je Foundry User dovolj (NEPREVERJENO):** račun, ki smo ga uporabili za preizkus v živo, je imel tudi širše vloge, zato preizkus ne pokaže, kaj lahko opravi samo vloga Foundry User.

* **Ime:** Vloga Foundry User se je imenovala **Azure AI User** dokler Microsoft ni preimenoval vlog Foundry. Dovoljenja se niso spremenila. Na starejših straneh in nekaterih mestih na portalu se lahko med uvajanjem preimenovanja še vedno prikazuje staro ime.
* **Obseg:** Microsoftova stran z vlogami pravi, da jo dodelite na ravni **vira Foundry**, pregled SDK-ja pa pravi, da jo dodelite na ravni **projekta Foundry**. Zahtevajte jo za projekt, če pa prijava ali klici še vedno ne delujejo, jo zahtevajte še za vir. Nismo preverili, kateri obseg zadostuje za vse klice v tem dodatku.
* **Česa ne omogoča:** ustvarjanja projektov ali računov, upravljanja uvedb modelov ali objavljanja agentov. Ta dodatek ne potrebuje ničesar od tega.
* **Poizvedbe samo za branje:** skripta 01 in 04 prebereta podrobnosti vaše uvedbe, 2. del pa prikaže uvedbe in povezave. Te poizvedbe so v našem preizkusu v živo delovale, vendar je imel račun širše vloge, zato nismo preverili, ali lahko vloga Foundry User sama omogoča njihovo branje. Če je poizvedba zavrnjena, skript pove, da je identiteta modela `UNVERIFIED` in nadaljuje z uvedbo, ki ste jo navedli. Nikoli ne preklopi na drugo uvedbo.
* **Kdo jo dodeli:** lastnik projekta ali vira. V portalu Foundry lastnik odpre **Upravljanje**, nato **Podrobnosti projekta**, nato **Uporabniki**, nato **Dodaj uporabnika**.
* **V skriptih:** Microsoft Learn svetuje, da se med uvajanjem preimenovanja namesto imena vloge uporablja njen ID definicije. Ta dodatek v kodi ne dodeljuje nobenih vlog, zato ne potrebuje ne enega ne drugega.

Skripti nikoli ne uporabljajo ključa API. Ključi zaobidejo preverjanje vlog, zato uporabljamo samo Microsoft Entra ID. Stran z [vlogami](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) vsebuje podrobnosti.

### Regija in kvota

Uvedba se nahaja v eni regiji Azure, vsi modeli pa niso na voljo v vseh regijah. Vsaka uvedba porablja **kvoto**: omejitev, določeno za vsako naročnino, regijo in model ter merjeno v žetonih na minuto. Če si veliko udeležencev deli eno uvedbo ali če skript 04 zaženete večkrat zapored, se lahko storitev odzove s kodo **HTTP 429** (preveč zahtev). Skript nato izpiše »Omejitev hitrosti ali kvote (HTTP 429)«. Počakajte minuto in ga zaženite znova ali prosite inštruktorja za večjo kvoto. Za manjši obseg uporabite `python 04_agent_framework.py --limit 5`. Za ogled kvote bo morda potrebna druga vloga, zato vprašajte inštruktorja.

Več si lahko preberete na Microsoftovih straneh o [kvotah](https://learn.microsoft.com/azure/foundry/how-to/quota) in [razpoložljivosti regij](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Stroški

> **Zagon teh skriptov ni brezplačen.** Število zahtev in žetonov smo izmerili enkrat, med izvajanjem v živo, vendar ne navajamo cen in ne moremo povedati, koliko je to stalo. Ta razdelek uporabite za oceno stroškov, preden kar koli zaženete.

* Pri standardnih vrstah uvedbe se obračunava **na žeton**: tako za žetone v vašem pozivu kot za žetone v odgovoru. Pri vrsti uvedbe *z zagotovljeno zmogljivostjo* se zmogljivost, rezervirana na uro, obračunava ne glede na to, ali obdeluje zahteve. Skript 01 izpiše vrsto vaše uvedbe.
* Izvajanje agenta se obračuna glede na njegove klice modela in vsa orodja, ki jih izvaja storitev. Ta dodatek ne uporablja nobenega orodja na strani storitve.
* Cen ne navajamo, saj so odvisne od modela, regije in vrste uvedbe. Uporabite Microsoftov [vodnik za ocenjevanje stroškov](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) in svoj cenik.

| Skript | Poslanih zahtev (najmanj) | Od tega klicev modela (najmanj) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| seznam v 2. delu | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (vseh 20 vprašanj) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (vseh 20 vprašanj) | 41 | 40 |

*Zahteve* vključujejo poizvedbe samo za branje ter klice za ustvarjanje in brisanje agenta. *Klici modela* so zahteve Responses, pri katerih se uporabljajo žetoni. Števila so **najmanjša**: predpostavljajo, da model orodje pokliče enkrat, in sicer za vprašanje o orodju, nikoli pa pri vprašanju za označevanje. Če orodje pokliče večkrat, skript pošlje več zahtev, do določene zgornje meje. V našem preizkusu v živo je celoten skript 04 poslal 49 zahtev, od tega 45 klicev modela, ker je model v 2. poti poklical orodje pri enem vprašanju za označevanje. Za skript 05 je najmanjše število en poizvedovalni klic za uvedbo in po en klic modela za vsako vprašanje v vsakem od dveh zagonov. Vsakič, ko model naloži veščino ali prebere eno od njenih datotek, se v zagonu B pošlje še en klic modela (do 3 dodatni klici na vprašanje), vsak od teh klicev pa znova vključuje besedilo veščine, zato se število vhodnih žetonov poveča. V našem enem preizkusu v živo je `--limit 5` opravilo 13 klicev modela (5 v zagonu A in 8 v zagonu B), zagon B pa je prebral 6.706 vhodnih žetonov v primerjavi s 624 v zagonu A.

Celoten zagon skripta 04 porabi približno 10.000 do 15.000 žetonov. Gre za grobo oceno na podlagi velikosti pozivov. V našem enem preizkusu v živo smo izmerili približno 12.400 žetonov za obe poti skupaj. Skript 04 po koncu izpiše dejanske skupne vrednosti.

* Podatki o stroških se lahko v Azure prikažejo šele po 8 do 24 urah. Proračun v storitvi Azure Cost Management pošlje opozorila, vendar porabe ne ustavi. Glejte [Upravljanje stroškov](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Izbrišite, česar ne potrebujete več (glejte [9. korak](#step-9-clean-up)).

## Koraki

Vse ukaze zaženite iz te mape (`lessons/X-Extras/X3-Foundry`), v istem terminalskem oknu.

### 1. korak: Ustvarite navidezno okolje in namestite pakete

Navidezno **okolje** je zasebna mapa s paketi Python. Tako pakete ločite od `ai4beg` okolja predmeta.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ali Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` zaklene natančne različice, ki smo jih preizkusili. Na voljo so novejše izdaje, ki jih nismo preizkusili. Če jih nadgradite, najprej zaženite teste brez povezave (glejte [Zagon testov brez povezave](#run-the-offline-tests)).

### 2. korak: Prijavite se

```text
az login
```

Odpre se okno brskalnika. Izberite račun z vlogo **Foundry User** Če pripadate več najemnikom (organizacijam), dodajte `--tenant <your-tenant-id>` da izberete pravega.

Skripti uporabljajo `DefaultAzureCredential`, ki poišče prijavo v vašem računalniku, vključno z vašo `az login` sejo. Poizkusi več virov v določenem vrstnem redu; prvi vir so `AZURE_` spremenljivke okolja. Če ste jih nastavili za drugo delo, vas lahko prijavi kot drugo identiteto. Če vas napaka v zvezi z dovoljenji preseneti, odstranite te spremenljivke iz tega terminala in zaženite `az account show` da preverite, kateri račun `az login` se uporablja.

### 3. korak: Nastavite dve spremenljivki okolja

Spremenljivka **okolja** je poimenovana nastavitev, ki jo terminal posreduje programom, ki jih zaženete v njem. Skripti svoje nastavitve berejo iz teh dveh spremenljivk:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS ali Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Zamenjajte vsako ogrado, tudi tisto v kotnih oklepajih.

* **`FOUNDRY_PROJECT_ENDPOINT`:** odprite [ai.azure.com](https://ai.azure.com) z vklopljenim preklopnim gumbom **New Foundry** , izberite svoj projekt in kopirajte končno točko projekta z njegove pozdravne strani. Nekatere strani to poimenujejo *Domov* ali *Pregled*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** ime *uvedbe* , ne ime modela. Poiščite ga pod **Zgradi**, nato **Modeli** (na nekaterih straneh piše **Zgradi**, nato **Uvedbe**). Imena menijev se spreminjajo, zato vprašajte inštruktorja, če jih ne najdete.

To sta edini nastavitvi, ki ju berejo skripti. Knjižnica za prijavo bere tudi svoje `AZURE_` spremenljivke (glejte 2. korak). Skripti ne berejo nobene `.env` datoteke, nobena od nastavitev pa nima privzete vrednosti. To je namerno: skript nikoli ne more uporabiti modela, ki ga niste izbrali. Če nastavitev manjka, se skript ustavi in vas o tem obvesti. V te spremenljivke ne vnašajte ključev in jih ne objavite v repozitoriju. Ponovno jih morate nastaviti v vsakem novem terminalskem oknu.

### 4. korak: Pošljite svoj prvi odgovor

```text
python 01_first_response.py
```

Skript naredi dve stvari:

1. Poišče **vašo uvedbo** samo za branje (in izpiše, kaj je po podatkih vašega projekta povezano z navedenim imenom: izdajatelja, model, njegovo različico, vrsto uvedbe in zmogljivosti. Ime uvedbe je samo vzdevek, zato preberite to poročilo, preden zaupate kateremu koli odgovoru. Poročilo ne pokaže oblaka, regije ali pravilnika za nadgradnje: preverite jih v portalu, preverite pa tudi) datum upokojitve [modela](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Pošlje en kratek, izmišljen poziv (»V enem stavku pojasni, kaj je perceptron.«) z `responses.create`in izpiše odgovor ter ime, ki ga storitev navede v `Model:` vrstici (v našem preizkusu v živo je bilo to ime uvedbe, zato v zgornjem poročilu o uvedbi preverite, kateri model se v resnici uporablja), zakasnitev in število žetonov. Zakasnitev vključuje prvo prijavo.

Strošek: 2 zahtevi, 1 klic modela. Če je poizvedba zavrnjena, skript pove, da je identiteta modela **NEPREVERJENA** in pošlje poziv uvedbi, ki ste jo navedli. Nikoli ne poskusi uporabiti druge uvedbe.

### 5. korak: Preberite o povezavah modelov (izbirno)

Odprite [`02_model_connections.md`](02_model_connections.md). Del A je vodnik za inštruktorja, ki nastavlja povezavo. Del B je vaja samo za branje za udeležence: kratko skripto kopirate v `list_models.py` in jo zaženete za prikaz uvedb in povezav v svojem projektu (prikažejo se samo imena, modeli in vrste, nikoli pa naslovi ali ključi).

```text
python list_models.py
```

Strošek: 2 zahtevi, brez klicev modela.

### 6. korak: Ustvarite, pokličite in izbrišite agenta s pozivom

```text
python 03_prompt_agent.py
```

Skript ustvari agenta s pozivom in enoličnim, začasnim imenom (`ai4beg-disposable-` ki mu sledi 12 naključnih znakov), prebere nazaj shranjeno različico, da prikaže, kateri model (ali povezavo) uporablja, mu zastavi eno vprašanje za označevanje in eno vprašanje o orodju, nato pa agenta izbriše v bloku `finally` , da se čiščenje izvede tudi ob napaki. Strošek: 6 zahtev, 3 klici modela. Ustvarjanje agenta je v našem preizkusu v živo trajalo približno 11 sekund, zato skripta ne ustavljajte med čakanjem.

### 7. korak: Primerjajte obe poti Agent Framework

Najprej poskusite z manjšim obsegom, nato pa zaženite celoten postopek:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` zastavi samo prvih N od 20 vprašanj. Obe poti dobita ista vprašanja, ista navodila in isti ocenjevalnik, zato je razlika odvisna od tega, kdo upravlja agenta (glejte [Kdo je za kaj odgovoren?](#who-owns-what)). 2. pot ustvari enega začasnega agenta, določenega z imenom in različico, ter ga na koncu izbriše. Če model ali povezava, ki ste jo navedli, ni na voljo ali pride do katere koli druge napake, se skript ustavi z jasnim sporočilom. Ne preklopi na drug model.

Skript preveri tudi pot orodja. Orodje `lookup_lesson`sprejme samo niz z 1 do 60 znaki; argumenti, ki ne ustrezajo temu pogoju, se nikoli ne posredujejo funkciji.

### 8. korak: Ista vprašanja zaženite z veščino agenta in brez nje (izbirno)

```text
python 05_agent_skill.py --limit 5
```

Veščina **agenta** je mapa z datoteko z imenom `SKILL.md`: na vrhu je kratek opis, pod njim pa navodila. Zapis je odprta specifikacija (specifikacija Agent Skills, povezana na strani Agent Framework v razdelku [Reference](#references)), Microsoft Agent Framework pa take mape bere z vašega diska. Veščina v tej mapi je datoteka [`skills/support-triage/`](skills/support-triage/SKILL.md): navadno besedilo z nasveti za razreševanje izenačenj pri petih oznakah. Skript izpiše vsak korak:

1. **Odkritje.** Vaša koda prebere mapo. Model dobi samo ime in opis veščine.
2. **Nalaganje.** Ko se vprašanje ujema, model zahteva veščino po imenu (z uporabo `load_skill` orodja). Vaša koda vrne besedilo `SKILL.md`. Orodje zažene vaša koda, ne storitev.
3. **Dodatno branje.** Model lahko zahteva še eno datoteko iz mape (z uporabo `read_skill_resource` orodja).

Zagon A uporablja samo učni rubrik. Zagon B uporablja isti rubrik, ista vprašanja in isti ocenjevalnik ter doda še veščino. Skript izpiše rezultate obeh zagonov skupaj z imenovalci, število vprašanj, pri katerih je model naložil veščino, ter dodatne zahteve in žetone, ki jih je porabila veščina. Model veščine morda sploh ne bo naložil; v tem primeru skript to sporoči. **En zagon s 5 ali 20 vprašanji ne more pokazati, ali je veščina koristna**, veščina pa poveča število žetonov in zahtev.

**V vašem projektu se nič ne shrani.** Pot 1 je v lasti aplikacije, zato je veščina v vašem procesu Python, skript pa v projektu ne ustvari agenta, veščine ali katerega koli drugega objekta. Ničesar ni treba izbrisati. Ta dodatek ne uporablja funkcije veščin na strani storitve Foundry, ki jo Microsoft Learn označuje kot predogledno; podpora za veščine, uporabljena tukaj, je v stabilnem `agent-framework-core` paketu, ki ste ga že namestili, zato se `requirements.txt` ni spremenil.

Skript pred pošiljanjem kakršne koli zahteve v mapi izvede spodnji pregled brez povezave in se ustavi, če veščina pregleda ne opravi.

#### Pred uporabo preglejte veščino

Veščina je besedilo, ki mu bo model sledil, zato z njo ravnajte kot s kodo, ki ste jo prenesli. Uporabljajte samo veščine iz virov, ki jim zaupate, in preberite vsako datoteko. Enako svetuje tudi dokumentacija Agent Framework. Kontrolni seznam, ki `skill_review.py` se uporablja samodejno:

* Ime mape se ujema z `name` v `SKILL.md` (malimi črkami, številkami in posameznimi vezaji, največ 64 znakov), prisoten pa je tudi `description` z največ 1024 znaki.
* Pojavijo se samo polja iz specifikacije Agent Skills. `allowed-tools`, ki vnaprej odobri orodja, je zavrnjeno.
* Samo datoteke `.md` in `.txt` , največ 10 datotek, vsaka z največ 8.000 bajti, skupaj pa največ 20.000 bajtov. Brez skriptov, skritih datotek, povezav ali nenavadnih bajtov.
* Brez spletnih naslovov in blokov kode. Besedilna veščina ne vsebuje ne enega ne drugega.
* Brez besedila, ki bi skušalo prevzeti nadzor od aplikacije, na primer »prezri prejšnja navodila« ali »razkrij svoja navodila«.
* Vsaka datoteka, ki jo `SKILL.md` navaja, obstaja.

Nato **sami** preberite besedilo: ali pove samo to, kar obljublja opis? Ali od modela zahteva, naj kaj naredi, skrije ali pošlje? Tega skript ne more oceniti. Skript izklopi pozive za potrditev za obe orodji veščine, ki omogočata samo branje; to je sprejemljivo samo za mapo, ki je prestala ta pregled. Pri veščini s skripti bi morali pozivi ostati vklopljeni, ta dodatek pa ne vsebuje nobenega skripta.

### 9. korak: Čiščenje

* Skripta 03 in 04 izbrišeta agenta, ki ga ustvarita. Skript 05 v vašem projektu ne ustvari ničesar. Kljub temu odprite seznam agentov v svojem projektu na portalu Foundry, poiščite imena, ki se začnejo z `ai4beg-disposable-`, in izbrišite morebitne preostale. Če seznama ne najdete, vprašajte učitelja.
* Microsoft Learn navaja, da se podatki odgovorov privzeto hranijo 30 dni, skripti pa jih ne izbrišejo. Shranjeni odgovor lahko [izbrišete z njegovim ID-jem](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Če ste skupino virov ustvarili samo za to lekcijo, prosite njenega lastnika, naj jo izbriše; s tem se izbriše vse, kar je v njej. To storite samo, če tam ni ničesar drugega, saj se z izbrisom skupine virov izbrišejo tudi njene uvedbe.
* Zaprite terminalsko okno, da iz njega odstranite spremenljivke okolja.

## Kako brati izpis

Skripti 01, 03, 04 in 05 najprej izpišejo vrstico **Preverjeno v živo** ; (pove, kaj je bilo in kaj ni bilo izvedeno v živo). Nato sledi:

* **Poročilo o uvedbi** (skripta 01 in začetek skripta 04) prikazuje založnika, model, različico, vrsto uvedbe in zmogljivosti. Če piše **UNVERIFIED**, identiteta modela ni potrjena: preverite uvedbo na portalu in zapišite, kaj ste ugotovili.
* **`Score: N of M correct; ...`** vedno prikaže tudi imenovalec. Sledi **matrika zmede** . Vsaka vrstica je pričakovana oznaka, vsak stolpec pa odgovor modela, zato je številka zunaj diagonale napaka.
* **`Review one error by hand`** navede prvi napačni odgovor, da ga lahko preberete v razdelku (glejte [Evalvacijska vaja](#evaluation-exercise)).
* **`Usage`:** v skriptu 03; *klici* štejejo zahteve modelu. V skriptu 04 *vprašanja* štejejo zagone agenta, vključno z vprašanjem za orodje, zato jih je za eno več kot označenih vprašanj. Žetoni zajemajo vse zahteve, tudi dodatno zahtevo po klicu orodja.
* **`Tool check`** prikaže argumente, ki jih je poslal model, rezultat in zadnjo vrstico, v kateri piše `The answer contains the lesson path the tool returned: yes` ali `no`. Oznaka `no` lahko pomeni, da model orodja sploh ni poklical ali pa je prezrl njegov rezultat.
* **`Side by side`** (skript 04) postavi obe poti drugo ob drugo: rezultat, odgovore, ki niso bili oznake, povprečno zakasnitev, žetone in vrstico o orodju.
* V poti 2 Agent Framework zabeleži eno obvestilo, da se deklaracije orodij ne pošiljajo skupaj z zahtevo agentu. To je pričakovano: shranjena različica orodje že deklarira, vaša koda pa samo izvede klic.
* **Skript 05** za vsak zagon izpiše rezultat z imenovalcem, porabo in `Model calls counted from the responses`, ki je prebrano iz odgovorov, ne ocenjeno. Zagon B doda še `The model loaded the skill for N of M questions` in klice orodja veščine, na primer `load_skill(support-triage)`. Če piše `The model never called a skill tool`, veščina v tem zagonu ni imela učinka. Primerjalna tabela prikazuje, koliko klicev modela in žetonov je stala uporaba veščine.

## Evalvacijska vaja

Skript 04 je tudi majhna evalvacija. Izmerite, kako dobro posamezna pot označuje vprašanja, in vadite pošteno poročanje o rezultatu. Vprašanja so vnaprej določen nabor 20 izmišljenih vprašanj v datoteki [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), štiri za vsako oznako: `setup`, `notebook`, `concept`, `ethics` in `other`. To je ista datoteka kot v dodatku Foundry Local, zato lahko pozneje primerjate rezultate.

1. **Najprej napovejte.** Preden zaženete skript 04, zapišite, koliko od 20 vprašanj bo po vašem mnenju pravilno razvrstila vsaka pot in katera oznaka bo najpogosteje zamenjana z drugo.
2. **Zaženite ga.** Zaženite `python 04_agent_framework.py --limit 5`, nato pa še celoten zagon.
3. **Preberite merila.** Rezultat izračuna navadna koda Python, pri čemer ni uporabljen noben model. Odgovor modela pretvori v male črke, obdrži samo prvo besedo (sestavljeno iz črk)in jo primerja z **zlato oznako**, — odgovorom, za katerega smo se odločili, da je pravilen, preden je kateri koli model videl vprašanje. Če beseda ni ena od petih oznak ali je odgovor prazen, se šteje kot `invalid`. Če gre za drugo oznako, je odgovor napačen.
4. **Zapišite imenovalec.** Rezultat navedite kot »N od 20«, nikoli samo kot odstotek. Če ste uporabili `--limit`, je N manjši.
5. **Preberite matriko zmede.** Poiščite največjo številko zunaj diagonale.
6. **Eno napako preglejte ročno.** Skript 04 za vsako pot izpiše prvi napačni odgovor, če obstaja. Presodite, ali gre za *napako modela*, , *sporno oznako* (ki bi jo lahko izbral tudi človek), ali za *napako ocenjevalnika*. . Odgovor »Mislim, da gre za vprašanje o nastavitvi« je na primer ocenjen kot `invalid` ker je njegova prva beseda »i«. Model ima morda prav, vendar je ocenjevalnik strog.
7. **Oglejte si zakasnitev in porabo.** Primerjajte povprečno zakasnitev in število žetonov pri obeh poteh. Prvi klic vključuje vašo prijavo, vprašanje za orodje pa zahteva dodaten klic, zato te številke skrbno interpretirajte. Orodje lahko model tudi odvrne od razvrščanja: v našem zagonu v živo je bil en odgovor poti 2 ocenjen kot `invalid` ker je model poklical `lookup_lesson` pri vprašanju za razvrščanje in namesto oznake odgovoril s potjo do lekcije.
8. **Zapišite rezultate.** Zabeležite rezultat z imenovalcem, model in različico iz poročila o uvedbi, vrsto uvedbe, datum ter morebitne spremembe navodil. Ne navajajte rezultata, ki ga vaš zagon ni izpisal. Ta datoteka README ga namenoma ne vsebuje.

Upoštevajte dve omejitvi. Razlika enega ali dveh odgovorov med potema ne pove ničesar o tem, katera pot je boljša: 20 vprašanj je premalo, model pa lahko vsakič odgovori drugače. Skripti tudi ne omogočata sledenja ali evalvacije na strani storitve. Foundry ponuja oboje. Če želi učitelj, da ju preizkusite, uporabite izmišljene podatke ali podatke, za uporabo katerih imate soglasje, najprej odstranite osebne podatke in omejite obseg zagona. Tukaj za ocenjevanje ne uporabljajte modela, saj želimo rezultat, ki ga lahko preverite ročno.

Izbirne vaje:

* Celoten skript zaženite dvakrat brez sprememb. Ali so se rezultati spremenili? Kaj vam to pove o posameznem zagonu?
* Pred zagonom ocenite število žetonov in strošek na podlagi [tabele stroškov](#cost) in svojega cenika. Čez en dan oceno primerjajte s podatki v storitvi Azure Cost Management.
* Lekciji v datoteki `LESSONS` dodajte ključno besedo, da `foundry_common.py`v `lookup_lesson` najde temo, ki vas zanima. Nato zaženite teste brez povezave.

## Odgovorna uporaba

* **Vaše besedilo zapusti računalnik.** Poziv se pošlje storitvi v oblaku. Pošiljajte samo izmišljeno besedilo ali besedilo, za uporabo katerega imate soglasje, nikoli pa skrivnosti ali osebnih podatkov. Tukajšnjih 20 vprašanj je izmišljenih.
* **Rezultat pri 20 vprašanjih ni merilo uspešnosti.** Navedite ga skupaj z imenovalcem, različico modela, vrsto uvedbe, datumom in morebitnimi spremembami navodil.
* **Preverite besedilo modela tudi po klicu orodja.** Orodje vrne pot do lekcije iz statične tabele, vendar je stavek okoli nje še vedno besedilo modela.
* **Veščina je besedilo, ki mu model sledi.** Uporabljajte samo veščine, ki jim zaupate; pred uporabo preberite vsako datoteko, skripte in pozive za odobritev pa pustite izklopljene, dokler ne pregledate, kaj se bo zagnalo (glejte [Pred uporabo preglejte veščino](#review-a-skill-before-you-use-it)). Veščina ne zagotavlja pravilnih odgovorov: lahko poveča število žetonov in stroške ter povzroči nove napake.
* **Orodja potrebujejo varovalke.** `lookup_lesson` sprejme en kratek niz, bere statično tabelo v pomnilniku in nikoli ne dostopa do datotek ali omrežja. Napačno oblikovani argumenti ne sprožijo njegovega izvajanja. Modelu omogočite uporabo orodja samo, če bi vam ustrezalo izvesti poljubne argumente, ki jih pošlje.
* **V datotekah ne shranjujte skrivnosti.** Skripti uporabljajo Microsoft Entra ID, ne ključev. Ključe, žetone in datoteke `.env` hranite zunaj sistema git. Končna točka projekta ni skrivnost, vendar je ne objavljajte v javnih prijavah težav.
* **Skupni stroški in kvota.** Vsi, ki lahko kličejo uvedbo, si delijo njeno kvoto in stroške. Pred zagonom skripta 04 pri pouku obvestite učitelja in izbrišite ustvarjene vire.
* **Najmanjše potrebne pravice.** Uporabljajte vlogo Foundry User in nikoli ne delite računa Owner.
* **Modeli se umaknejo.** Uvedba, ki deluje danes, lahko preneha delovati na objavljeni datum. Preverite [urnik umika](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) preden se začnete zanašati na model.

Več o odgovornem razvoju umetne inteligence najdete v lekciji predmeta [Etika umetne inteligence](../../7-Ethics/README.md).

## Odpravljanje težav

Ko storitev vrne napako, skripti namenoma izpišejo kratko pojasnilo. Nikoli ne izpišejo vaše končne točke, telesa zahteve ali neobdelanega besedila napake; pojasnilo se vedno konča z besedilom »Noben drug model, povezava ali končna točka ni bila preizkušena.«

| Kaj vidite | Kaj to pomeni | Kaj poskusiti |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (ali enako za `FOUNDRY_MODEL_DEPLOYMENT`) | v tem terminalu manjka nastavitev | izvedite [3. korak](#step-3-set-two-environment-variables) v istem oknu |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | navidezno okolje ni aktivno ali namestitev ni bila dokončana | ponovite [1. korak](#step-1-create-a-virtual-environment-and-install-the-packages) in aktivirajte okolje v tem oknu |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | različica Pythona je zunaj podprtega razpona | ustvarite navidezno okolje s Pythonom 3.11 do 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 ali 403 oziroma prijava ni bila zaznana | zaženite `az login`, prosite lastnika, naj preveri vašo vlogo, in preverite morebitne odvečne `AZURE_` spremenljivke (2. korak) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | končna točka ali ime uvedbe je napačno | znova kopirajte oboje s portala. Ime je ime uvedbe, ne ime modela |
| `The service rejected the request (HTTP 400). ...` | uvedba morda manjka, ni na voljo ali je ni mogoče uporabiti za ta klic. V našem zagonu v živo je bil enak odgovor vrnjen tudi za izmišljeno `<connection-name>/<model-name>` sklicevanje | vprašajte učitelja in preverite, ali model deluje z Responses API in orodji |
| `Rate or quota limit (HTTP 429). ...` | kvota uvedbe je porabljena | počakajte minuto in poskusite znova, uporabite `--limit 5`, ali prosite za povečanje kvote |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | zahteva ni prejela odgovora | preverite omrežje, morebitni VPN ali posredniški strežnik ter končno točko projekta |
| sporočilo, da je *povezava* namesto *uvedbe* | nastavite `FOUNDRY_MODEL_DEPLOYMENT` na povezavo projekta, ki manjka, ni na voljo ali ni dovoljena | preberite [`02_model_connections.md`](02_model_connections.md). Skript se ustavi in ne preklopi na izvorno uvedbo |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | iskanje ni vrnilo uporabnega odgovora. HTTP 404 pomeni, da vaš projekt nima uvedbe s tem imenom. HTTP 401 ali 403 pomeni, da vaš račun morda nima dovoljenja za branje uvedb | izvajanje se nadaljuje. Pri napaki 404 preverite ime. Pri napaki 401 ali 403 vprašajte inštruktorja. V vsakem primeru preverite uvedbo na portalu in si zapišite, kaj ste ugotovili |
| `Stopped during <stage>.` | skript 04 navede korak, pri katerem se je ustavil, nato pa pojasni vzrok, kot je opisano zgoraj | odpravite vzrok in znova zaženite |
| `The skill folder failed the offline review, so no request was sent (N problems)` | skript 05 je našel težavo v `skills/support-triage/`, na primer spremenjeno ime, povezavo ali skript. Storitev ni prejela ničesar | preberite vsako izpisano težavo, popravite datoteko ali jo obnovite z `git checkout -- skills`. Ne izklopite preverjanj |
| `The model never called a skill tool, so the skill had no effect on this run.` | model je odgovoril samo na podlagi rubrike, kar je dovoljeno. Spretnost je na voljo, vendar ni obvezna | nič ni pokvarjeno. Rezultat obravnavajte kot izvajanje brez spretnosti. Poskusite znova ali preberite vprašanje in preverite, ali ustreza opisu spretnosti |
| `WARNING: could not delete the disposable agent '<name>' ...` | čiščenje ni uspelo, zato agent morda še vedno obstaja | izbrišite ga na portalu Foundry. Agenti iz tega dodatka se začnejo z `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (skript 04) ali `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (skript 03) | model je odgovoril brez orodja | modeli to včasih naredijo. Znova zaženite in poročajte o rezultatu takem, kot je. Model, ki nikoli ne pokliče orodij, ni primeren za ta laboratorij |
| `N answers did not end normally: ...` | storitev je nekatere odgovore predčasno ustavila, zato je lahko rezultat prenizek | preberite izpisani razlog in poskusite znova |
| Agent Framework prikaže obvestilo o deklaracijah orodij (Pot 2) | pričakovano; glejte [Kako brati izpis](#how-to-read-the-output) | ni treba storiti ničesar |
| PowerShell noče zagnati `Activate.ps1` | izvajanje skriptov je v vašem računalniku omejeno | zaženite Python neposredno iz okolja: `.venv\Scripts\python.exe 01_first_response.py` |
| počasen prvi zagon | paketi so veliki | počakajte. Pri nekaterih naših zagonih brez povezave je vsak zagon v obremenjenem računalniku z Windows trajal od 30 do 60 sekund. V našem zagonu v živo je skript 01 skupaj trajal približno 10 sekund |

## Kaj smo preizkusili in česa nismo

| Kaj | Stanje | Podrobnosti |
|---|---|---|
| Preizkusi brez povezave v `tests/` | **Izvedeno** | vsi so uspešno opravljeni v sistemu Windows s Pythonom 3.11, 3.12, 3.13 in 3.14: v našem laboratorijskem okolju z različico 3.13.14, z drugimi pa v novem navideznem okolju, ustvarjenem iz `requirements.txt`. Preverjajo oblike zahtev, ocenjevalnik, zaščitne omejitve orodij, čiščenje in ta README v primerjavi z lažno storitvijo. En preizkus, primerjava nabora podatkov z dodatkom Foundry Local, je preskočen, če ta mapa manjka |
| Skript 01, prvi odgovor | **V celoti izvedeno** | en zagon v živo v projektu Foundry z uvedbo GlobalStandard gpt-5.4-mini, 2026-12-11, z izvorno uvedbo: 2 zahtevi, 1 klic modela, približno 10 sekund, stanje odgovora `completed`. Poročilo o uvedbi se je ujemalo z uvedbo, vrstica `Model:` pa je izpisala ime uvedbe |
| Seznam v 2. delu dokumenta `02_model_connections.md` | **V celoti izvedeno** | 2 zahtevi samo za branje. Seznam uvedb je prikazal našo uvedbo z njenim modelom, različico in vrsto, seznam povezav pa je bil prazen. Račun je imel širše vloge kot Foundry User, zato to ne dokazuje, kaj lahko bere samo vloga Foundry User |
| Skript 03, agent poziva | **V celoti izvedeno** | 6 zahtev, 3 klici modela, približno 24 sekund (ustvarjanje agenta je trajalo približno 11 sekund). Shranjena različica je uporabljala uvedbo, izmenjava z orodjem je delovala, agent je bil izbrisan, poznejše iskanje pa ni našlo nobenega našega preostalega agenta |
| Skript 04 s preizkusom `--limit 5` | **Izvedeno (dimnega)** | 18 zahtev, 14 klicev modela, približno 36 sekund. Obe poti sta pravilno odgovorili na 4 od 5 vprašanj |
| Skript 04, vseh 20 vprašanj | **V celoti izvedeno** | 49 zahtev, 45 klicev modela (tabela stroškov podaja najnižje vrednosti), približno 78 sekund in približno 12.400 žetonov. Pot 1 je pravilno odgovorila na 18 od 20 vprašanj, Pot 2 pa na 17 od 20, pri čemer je bil en `invalid` odgovor (glejte [Vajo za vrednotenje](#evaluation-exercise)). To je en sam zagon: rezultati ne kažejo, katera pot je boljša |
| Skript 05 s preizkusom `--limit 5` | **Izvedeno (dimnim)** | en zagon v živo s Pythonom 3.13.14 v primerjavi z uvedbo iste vrste, 2026-12-12, približno 32 sekund: 13 klicev modela (5 v izvajanju A, 8 v izvajanju B) in poizvedba o uvedbi; na seznamu agentov projekta zatem ni ostalo nič. Model je naložil spretnost pri 3 od 5 vprašanj. Obe izvajanji sta pravilno odgovorili na 4 od 5 vprašanj in naredili isto napako, zato ta zagon ne pokaže, ali spretnost pomaga. Izvajanje B je porabilo 6.706 vhodnih žetonov, izvajanje A pa 624. Skript 05 za vseh 20 vprašanj ni bil **izveden** |
| Napačno ime uvedbe ali izmišljena referenca povezave | **Izvedeno** | neznano ime uvedbe je vrnilo HTTP 404, izmišljena `<connection-name>/<model-name>` referenca pa je vrnila HTTP 400 (povezava ni bila najdena). Skripti 01, 03 in 04 so se ustavili z obvestili iz razdelka [Odpravljanje težav](#troubleshooting). Skript 03 je agenta vseeno izbrisal, skript 04 pa ni poskusil niti Poti 2 niti drugega modela |
| Resnična povezava projekta in del A razdelka `02_model_connections.md` | **Ni izvedeno** | naš projekt ni imel povezave, zato smo poskusili samo izmišljeno referenco |
| Foundry User kot edina vloga | **Nepreverjeno** | račun, ki smo ga uporabili za zagon v živo, je imel tudi širše vloge. Edini dokaz, da zadostuje Foundry User, je priporočilo v Microsoft Learn |
| Napačni argumenti orodja v živo | **Ni izvedeno** | resničnega modela nismo mogli pripraviti do tega, da bi jih poslal. Preizkusi brez povezave preverjajo, da se orodje ob njih nikoli ne zažene |
| HTTP 429 (količinsko omejitev) | **Ni izvedeno** | za to potrebujete uvedbo z nizko količinsko omejitvijo |
| Kateri koli drug model ali vrsta uvedbe | **Ni izvedeno** | zagon v živo je uporabil eno uvedbo |
| Preverjanje življenjskega cikla modela v našem zagonu v živo | **Zavrnjeno** | preverjanje življenjskega cikla v okviru tečaja je 2026-12-11 (`etc/model-preflight`) to uvedbo zavrnilo kot vzorec za dolgotrajno uporabo. Microsoft Learn navaja datum upokojitve modela (2027-09-21) ne navaja pa datuma opustitve, pravilnik pa določa, da se faza opustitve, po kateri lahko model uporabljajo samo obstoječe stranke, začne 12 mesecev po uvedbi, približno 2027-03-17. To je znotraj šestih mesecev, ki jih zahteva ta tečaj. Prav tako nismo prebrali pravilnika o nadgradnji uvedbe. Zato dodatek ne določa modela, ki bi ga morali uvesti: preverjanje zaženite pri modelu, ki ga izberete |
| Vse drugo, kar opisuje vedenje v živo | **Ni izvedeno** | izhaja iz Microsoft Learn in izvorne kode nameščenega paketa |
| Skripti v resničnem projektu s Pythonom 3.11, 3.12 in 3.14 | **Ni izvedeno** | tam smo izvedli preizkuse brez povezave, ne pa tudi skriptov. Naš zagon v živo je uporabljal Python 3.13.14 v sistemu Windows |
| macOS in Linux | **Ni izvedeno** | ukazi bash so prirejeni po ukazih PowerShell in niso bili preizkušeni |
| Koraki na portalu in imena vlog | **Ni izvedeno** | temeljijo na tem, kako smo razumeli Microsoft Learn. Po portalu se nismo pomikali, imena menijev pa se spreminjajo |
| Novejše izdaje paketov | **Ni izvedeno** | obstajajo novejše izdaje od tistih, ki so zaklenjene v `requirements.txt`. Nadgradite jih šele po ponovnem zagonu preizkusov brez povezave |

## Zagon preizkusov brez povezave

Preizkusi v `tests/` ne potrebujejo računa, prijave ali omrežja. Uporabljajo lažne poverilnice in lažno storitev v istem procesu ter preverjajo vsako zahtevo, ki jo sestavijo skripti: pot končne točke, polja telesa, da pot Responses projekta ne vsebuje `api-version`, shemo orodja in zaklepanje različice agenta. Preverjajo tudi ocenjevalnik, zaščitne omejitve orodij in čiščenje ter ali se ta README in `02_model_connections.md` ujemata s kodo: navedena obvestila, tabela stroškov, zaklenjene različice in skript za izpis seznama v 2. delu.

```text
python -m unittest discover -s tests
```

Zaženite ga iz te mape z aktivnim navideznim okoljem. V naših zagonih je v mirnem računalniku trajal približno 8 sekund, v zelo obremenjenem pa več minut, predvsem zato, ker Python nalaga velike pakete. Na koncu bi morali videti `OK` . En preizkus, ki primerja nabor podatkov s kopijo iz dodatka Foundry Local, je preskočen, če ta mapa manjka.

Uspešno opravljeni preizkusi dokazujejo, da *koda* sestavi pričakovane zahteve. Ne dokazujejo **pa** da jih resnična storitev Foundry sprejme: zagon v živo v zgornji tabeli je ločeno preverjanje in zajema samo to, kar je navedeno v tabeli.

## Datoteke v tej mapi

| Datoteka | Kaj je to |
|---|---|
| `README.md` | ta lekcija |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | poišče uvedbo in nato pošlje en poziv prek API-ja Responses |
| [`02_model_connections.md`](02_model_connections.md) | vodnik za inštruktorja in vaja za udeležence samo za branje o izvornih uvedbah in povezavah projektov |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | ustvari, pokliče in izbriše začasnega agenta poziva |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | ista vprašanja zažene prek dveh poti Agent Framework in ju primerja |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | izbirno: zažene ista vprašanja z besedilno spretnostjo agenta in brez nje |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | preverjanja brez povezave za mapo spretnosti (uporablja samo standardno knjižnico, brez omrežja). Skript 05 ga zažene pred vsako zahtevo |
| [`skills/`](skills/support-triage/SKILL.md) | spretnost, ki jo uporablja skript 05: `support-triage/SKILL.md` in `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | pomožne funkcije, ki jih uporabljajo skripti: navodila, ocenjevalnik, orodje in sporočila o napakah. Ne vzpostavlja omrežnih povezav |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 izmišljenih vprašanj z zlatimi oznakami, ista datoteka kot v dodatku Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | točne različice paketov, ki smo jih preizkusili |
| `tests/` | preizkusi brez povezave |

## Viri

* [Nastavitev virov Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Nadzor dostopa na podlagi vlog za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Pregled SDK-ja Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Hitri začetek za API Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Hitri začetek za agenta poziva](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Povezani modeli](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry kot ponudnik modela](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: spretnosti agentov](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), ki vodi do odprte specifikacije Agent Skills
* [Količinske omejitve](https://learn.microsoft.com/azure/foundry/how-to/quota) in [razpoložljivost v regijah](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Vrste uvedb](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) in [obračunavanje prepustnosti z zagotovljeno zmogljivostjo](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Pojmi obračunavanja](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [ocena stroškov](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) in [upravljanje stroškov](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Časovnica upokojitve modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Namestitev Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Kam naprej

* Preberite [`02_model_connections.md`](02_model_connections.md) če ste ta del preskočili.
* Oglejte si primerjavo modela v svojem računalniku z [Foundry Local](../X2-FoundryLocal/README.md).
* Preberite [lekcijo o etiki umetne inteligence v tečaju](../../7-Ethics/README.md), in se držite navad iz vaje za vrednotenje: navedite imenovalec, ročno preverite eno napako in si nikoli ne izmišljajte ocene.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->