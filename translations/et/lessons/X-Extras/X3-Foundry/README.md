# Kasuta Microsoft Foundryt pilves (Valikuline lisaosa)

> **Reaalajas kontrollitud Foundry projektiga, kus oli GlobalStandard gpt-5.4-mini juurutus, 2026-12-11**, ainult natiivse juurutusega. **Reaalajas kontrollimata:** projektiühendused, muud mudelid, Foundry User ainsa rollina, HTTP 429 piirangud, vigased tööriistaargumendid ja kõik süsteemid peale Windowsi koos Python 3.13-ga (vaata [Mida testisime ja mida mitte](#what-we-tested-and-what-we-did-not)).
>
> **See lisaosa eeldab Azure'i tellimust ja võib olla tasuline** (vaata [Maksumus](#cost)). Kui sul tellimust pole, alusta [Foundry Localist](../X2-FoundryLocal/README.md), mis käitab mudelit sinu arvutis ega vaja kontot.

Tere tulemast! Enamikus kursuse osades töötab sinu kood sinu arvutis. See valikuline lisaosa näitab, mis muutub, kui mudel töötab **pilves**, ühes **Microsoft Foundry projektis** mis kuulub sulle või sinu juhendajale. Saadad esimese päringu, õpid, kuidas mudelid projektini jõuavad, lood väikese **viibaagendi**, ning käivitad seejärel samad 20 sildistamisküsimust kahte moodi, kasutades **Microsoft Agent Frameworki**, et saaksid neid viise võrrelda ühe kindla hindamisjuhendi alusel.

Ükski teine õppetund sellest ei sõltu, nii et võid selle praegu vahele jätta ja millal tahes selle juurde tagasi tulla.

| Osa | Fail | Mida teed |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Uuri, milline mudel sinu juurutusnime taga on, ja saada seejärel üks lühike väljamõeldud viip |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Õpi, kuidas mudel projektini jõuab kahel viisil, ja vaata üle, mis sinu projektil olemas on (kirjutuskaitstud) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Loo versioonitud viibaagent ajutise nimega, kutsu see välja ja kustuta |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Käivita samad küsimused sama hindamisjuhendi alusel kahel Agent Frameworki viisil ning võrdle tulemusi |
| 5 (valikuline) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Käivita samad küsimused koos väikese ainult teksti kasutava **agendi oskusega**, ja vaata, millal mudel selle laadib |

## Mida õpid

* Mis on Foundry projekt, projekti lõpp-punkt ja mudeli juurutus
* Kuidas API-võtme asemel Microsoft Entra ID-ga sisse logida ja millist rolli vajad
* Kuidas saata Azure AI Projects SDK abil päring Responses API-le ja kontrollida, milline mudel tegelikult juurutusnime taga on
* Mis vahe on natiivsel juurutusel ja projektiühendusel teises ressursis oleva mudeliga
* Kuidas luua, välja kutsuda ja kustutada versioonitud viibaagent
* Mille poolest erineb rakenduse hallatav agent teenuse hallatavast agendist, kui kasutatakse sama ülesannet ja hindamisjuhendit
* Kuidas vastuseid kindla hindamisjuhendi alusel hinnata, nimetada nimetaja ja vaadata üks viga käsitsi üle
* Mis on agendi oskus, kuidas see samm-sammult mudelini jõuab ja kuidas oskust enne usaldamist kontrollida (valikuline 5. osa)
* Kui palju võivad maksta esimene päring, agendi käivitus ja kogu õppetund, enne kui need käivitad

## Mis on Microsoft Foundry?

**Microsoft Foundry** on Microsofti pilveplatvorm tehisintellektirakenduste ja agentide loomiseks. Korraldad oma tööd **projektis**. Projekt sisaldab sinu **mudelijuurutusi**, agente ja ühendusi muude ressurssidega ning sellel on üks veebiaadress ehk **projekti lõpp-punkt**. Sinu kood logib sisse teenuse abil: **Microsoft Entra ID**, sisselogimisteenus, mis kaitseb sinu Azure'i kontot. Teenus määrab **rolli**.

Järgnevad mõned selles lisaosas kasutatavad mõisted:

| Mõiste | Tähendus siin |
|---|---|
| Foundry projekt | tööruum sinu Azure'i tellimuses, mis sisaldab sinu juurutusi, agente ja ühendusi |
| projekti lõpp-punkt | sinu projekti veebiaadress kujul `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. See pole saladus, kuid ära jaga seda avalikult |
| mudeli juurutus | mudeli nimega koopia, mida sinu projekt saab kasutada. Juurutuse looja valib selle nime, seega on juurutusnimi hüüdnimi, mitte tõend mudeli identiteedi kohta |
| Responses API | päringuvorming, mida skriptid kasutavad viiba saatmiseks ja vastuse saamiseks. Projekti lõpp-punktis ühildub see OpenAI Responses API-ga |
| Microsoft Entra ID | Microsofti sisselogimisteenus. Logid ühe korra sisse käsuga `az login`, seejärel kasutavad skriptid sama sisselogimist. API-võtit pole vaja |
| roll | Azure'i õiguste kogum. Selle lisaosa puhul kehtib vähimate õiguste põhimõttega roll **Foundry User** (vaata [Vajalik roll](#the-role-you-need-foundry-user)) |
| tõmmis | väike tekstiosa, ligikaudu lühike sõna või sõnaosa. Mudelid loevad ja kirjutavad tõmmiseid ning teenus esitab arve tavaliselt tõmmiste arvu põhjal |
| viibaagent | mudel, juhised ja valikulised tööriistad, mis salvestatakse sinu projekti nime ja versiooninumbriga |
| tööriist | tavaline funktsioon, mille käivitamist mudel võib sinu koodilt *paluda* . Siin on selleks kursuse õppetunni kirjutuskaitstud päring |
| Microsoft Agent Framework | Microsofti avatud lähtekoodiga teek agentide loomiseks Pythonis ja .NET-is. Selles lisaosas kasutatakse selle Pythoni paketti |

Foundry nimi on aja jooksul muutunud. Vanematel lehtedel ja ekraanipiltidel võib olla kirjas *Azure AI Foundry* või *Azure AI Studio*, ning ka rollide nimed on muutunud. Foundry portaalis on lüliti **Uus Foundry** . Lülita see sisse, sest järgnevad juhised käivad uue portaali kohta.

## Foundry Local või majutatud Foundry projekt?

Mõlema puhul kasutatakse sõna *Foundry*, , kuid tegemist on erinevate asjadega. Foundry Local käitab mudelit sinu arvutis. Majutatud Foundry projekt käitab seda pilves.

| | Foundry Local ([teine lisaosa](../X2-FoundryLocal/README.md)) | Majutatud Foundry projekt (see lisaosa) |
|---|---|---|
| Kus mudel töötab | sinu arvutis | pilves, sinu juurutuse Azure'i regioonis |
| Mida vajad | pole vaja kontot, võtit ega makset | Azure'i tellimust, Foundry projekti, mudelijuurutust ja rolli |
| Maksumus | teenus on tasuta. Kasutatakse sinu arvuti protsessorit ja ketast | tavaliselt võetakse tasu tõmmiste arvu põhjal, seega maksab iga käivitus midagi |
| Sisselogimine | puudub | Microsoft Entra ID (`az login`) |
| Milline mudel | see, mille valid ja alla laadid | juurutusnime taga olev mudel. Nimi ei näita mudeli identiteeti, seepärast loeb skript 01 selle teenusest välja |
| Kuhu sinu tekst jõuab | viipasid ja vastuseid töödeldakse sinu arvutis | sinu viibad saadetakse teenusesse. Kasuta ainult väljamõeldud või kasutamiseks nõusoleku saanud andmeid |
| Kes tagab mudeli kättesaadavuse | sina, failina oma kettal | teenus ja juurutuse omanik. Mudelid eemaldatakse kasutuselt avaldatud ajakava alusel |
| Mis võib valesti minna | suur allalaadimine, aeglane arvuti | sisselogimis- või rolliprobleemid, kvoodipiirangud (HTTP 429), puuduolev või kasutuselt kõrvaldatud juurutus, ootamatu arve |
| Sobib | õppimiseks ilma kontota | ühise klassiprojekti, teenuses talletatavate agentide ja päris projektide jaoks vajalike harjumuste harjutamise jaoks |

Kui see kõik on sinu jaoks uus, alusta [Foundry Locali lisaosast](../X2-FoundryLocal/README.md) . See on esimene aste: tellimust pole vaja ning seal õpid hindamise põhimõtteid, mida selles lisaosas uuesti kasutatakse.

Majutatud mudelile saab päringuid saata ka otse selle Azure'i ressursi aadressi kaudu, kus mudel asub, ilma projekti kasutamata. Sellel viisil pole agente, hindamisi ega Foundry platvormi tööriistu, seega selles lisaosas seda ei kasutata ja me pole seda testinud.

## Kes mida haldab?

Skript 01 on kõige lihtsam juht: sinu kood saadab viiba otse sinu projekti juurutusele ja salvestatakse ainult vastus (vaata [Maksumus](#cost)). Skriptid 03 ja 04 lisavad *agendid*, ning sõnal *agent* võib olla kaks eri tähendust. Enne skripti 04 käivitamist vaata seda tabelit:

| | 1. viis: rakenduse hallatav (`Agent` + `FoundryChatClient`) | 2. viis: teenuse hallatav (`FoundryAgent`) |
|---|---|---|
| Mis see on | üks `Agent` objekt, mis asub sinu Pythoni protsessis ja kutsub välja sinu juurutuse | kliendipoolne agent, mis talletatakse sinu projektis ning millel on kindel nimi ja versiooninumber |
| Kes haldab juhiseid ja hindamisjuhendit | sinu skript | salvestatud agendiversioon (skript 04 loob sama teksti põhjal ajutise agendi) |
| Kes määrab tööriista | sinu skript | salvestatud agendiversioon |
| Kes käivitab funktsiooni | sinu skript | sinu skript. Teenus ei käivita funktsiooni `lookup_lesson`; see palub sinu koodil selle käivitada |
| Millist mudelit kasutatakse | juurutus nimega `FOUNDRY_MODEL_DEPLOYMENT` | mudel (või ühendus) , mis on salvestatud agendiversiooni. Agent Framework ei saa selle viisi puhul mudeli seadet |
| Mida sinu projekti salvestatakse | vastused, mida säilitatakse vaikimisi 30 päeva | agent ja selle versioonid ning vastused |
| Mida pead koristama | mitte midagi, mille oleksid käsitsi loonud | ajutine agent. Skriptid kustutavad selle `finally` plokis |
| Mille eest maksad | mudeli tõmmiste eest | mudeli tõmmiste eest (agendi käivituse eest võetakse tasu mudelikutsungite ja kõigi tööriistade kasutamise eest; selles lisaosas teenusepoolseid tööriistu ei kasutata) |

* **Iga küsimus algab mõlemas viisis uuesti algusest** . Ühe küsimuse piires viitab tööriistakutsele järgnev päring eelmisele vastusele selle ID kaudu: mõlemad viisid saadavad `previous_response_id` selle järelpäringu jaoks. Meie reaalajas käivitus kinnitas, et päris teenus aktsepteerib seda järelpäringut skriptis 03 ja skripti 04 mõlemas viisis.
* Sinu Pythoni protsessis olev `Agent` ei ole **Foundry majutatud agent. Majutatud agendi juurutamine ja mitmest agendist koosnevate süsteemide loomine jäävad selle lisaosa teemast välja.** Skriptid ei kasuta vanemat Assistants API-t
* ega (lõimesid ja käivitusi) ega ainult eelvaateversioonis saadaolevaid funktsioone.

## Enne alustamist

Kursusel valmistab juhendaja tavaliselt ette projekti, juurutuse ja rolli. Kui töötad üksi, annab Microsofti [Foundry ressursside seadistamise kiirjuhend](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) selle kohta juhiseid.

| Mida vajad | Üksikasjad |
|---|---|
| Azure'i tellimus | enda, oma kooli või juhendaja oma. See lisaosa võib olla tasuline, seega loe kõigepealt läbi [Maksumus](#cost) teave |
| Foundry projekt | mis on loodud Foundry portaalis aadressil [ai.azure.com](https://ai.azure.com) nii, et lüliti **Uus Foundry** on sisse lülitatud. Vajad projekti lõpp-punkti |
| mudelijuurutus selles projektis | juurutus, mille mudel toetab Responses API-t ja tööriistakutseid ning asub regioonis, kus sul on kvooti. Selles lisaosas ei soovitata konkreetset mudelit: küsi juhendajalt, millist juurutust kasutada. See peaks pärast kursust vähemalt kuus kuud kättesaadav olema, seega kontrolli selle kasutuselt kõrvaldamise kuupäeva |
| Microsoft Entra sisselogimine | Azure CLI, millesse oled sisse logitud käsuga `az login` ([paigalda see](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Roll | **Foundry User** sinu projektis või Foundry ressursis (vaata altpoolt) |
| Python | 3.11 kuni 3.14. Sellest vahemikust välja jäädes katkestavad skriptid töö teatega. Meie reaalajas käivitus kasutas Windowsis Python 3.13.14. Meie võrguühenduseta testid läbisid Windowsis Python 3.11, 3.12, 3.13 ja 3.14 puhul |
| Kettaruum | Pythoni pakettide jaoks umbes 110 MB |
| Ajakulu | mõõdetud ühe korra Windowsis, seega see pole lubadus: skriptil 01 kulus umbes 10 sekundit, skriptil 03 umbes 24 sekundit (agendi loomine võttis neist umbes 11), skriptil 04 umbes 36 sekundit ja kogu skriptil 04 umbes 78 sekundit. Sisselogimine võib lisada umbes sekundi, sest sisselogimisteek proovib enne sinu `--limit 5` seansi kasutamist teisi mandaadiallikaid `az login` . Iga skripti esmakordne käivitamine võib võtta kauem, sest Python laadib suuri pakette (mõnes meie võrguühenduseta katses hõivatud Windowsi arvutis 30 kuni 60 sekundit) |

Kui sa pole veel kursuse jaoks Pythonit seadistanud, alusta juhendist [Kuidas koodi käivitada](../../0-course-setup/how-to-run.md).

### Vajalik roll: Foundry User

**Foundry User** on Microsoft Learnis soovitatud vähimate õigustega roll agentide loomiseks ja testimiseks ning juurutatud mudelite kasutamiseks. Küsi seda, mitte Owneri või Contributorit. **Me pole kontrollinud, kas Foundry Userist piisab (KONTROLLIMATA):** meie reaalajas käivituses kasutatud kontol olid ka ulatuslikumad rollid, seega ei näita see käivitus, mida saab teha ainult Foundry Useri rolliga.

* **Nimi:** Foundry Useri nimi oli varem **Azure AI User** kuni Microsoft Foundry rollid ümber nimetas. Õigused ei muutunud. Vanematel lehtedel ja mõnes portaali kohas võib nimede muutmise ajal endiselt vana nimi olla.
* **Ulatus:** Microsofti rolli lehel öeldakse, et see tuleb määrata **Foundry ressursile**, ning SDK ülevaates öeldakse, et see tuleb määrata **Foundry projektile**. Küsige seda projekti jaoks ning kui sisselogimine või päringud ikka ei õnnestu, küsige seda ressursi jaoks. Me pole kontrollinud, milline ulatus on iga selle lisa päringu jaoks piisav.
* **Mida see teha ei saa:** projekte ega kontosid luua, mudelite juurutusi hallata ega agente avaldada. See lisa ei vaja neist midagi.
* **Kirjutuskaitstud päringud:** skriptid 01 ja 04 loevad teie juurutuse üksikasju ning 2. osa loetleb juurutused ja ühendused. Need päringud toimisid meie tegelikus käivituses, kuid kontol olid laiemad rollid, seega pole me kontrollinud, kas ainult Foundry User võimaldab neid lugeda. Kui päring lükatakse tagasi, ütleb skript, et mudeli identiteet on `UNVERIFIED` ning jätkab teie nimetatud juurutusega. See ei vaheta kunagi teise juurutuse vastu.
* **Kes selle määrab:** projekti või ressursi omanik. Foundry portaalis avab omanik jaotise **Halda**, seejärel **Projekti üksikasjad**, siis **Kasutajad**, ja seejärel **Lisa kasutaja**.
* **Skriptides:** Microsoft Learn soovitab ümbernimetamise levitamise ajal kasutada rolli nime asemel rolli määratluse ID-d. See lisa ei määra koodis rolle, seega pole tal vaja kumbagi.

Skriptid ei kasuta kunagi API-võtit. Võtmed jätavad rollikontrollid vahele, seega kasutame ainult Microsoft Entra ID-d. Üksikasjad leiate [rolli lehelt](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) .

### Piirkond ja kvoot

Juurutus asub ühes Azure'i piirkonnas ning kõiki mudeleid ei pakuta igas piirkonnas. Iga juurutus kasutab osa **kvoodist**: mis määratakse tellimuse, piirkonna ja mudeli kaupa ning mida mõõdetakse tokenites minutis. Kui paljud õppijad kasutavad sama juurutust või käivitate skripti 04 mitu korda järjest, võib teenus vastata veaga **HTTP 429** (liiga palju päringuid). Seejärel ütleb skript: „Kiiruse või kvoodi limiit (HTTP 429)“. Oodake minut ja käivitage see uuesti või küsige juhendajalt suuremat kvooti. Väiksema käivituse jaoks kasutage `python 04_agent_framework.py --limit 5`. Kvoodi vaatamiseks võib vaja minna teist rolli, seega küsige juhendajalt.

Lugege lisaks Microsofti lehtedelt teavet [kvootide](https://learn.microsoft.com/azure/foundry/how-to/quota) ja [piirkondade saadavuse kohta](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Maksumus

> **Nende skriptide käivitamine pole tasuta.** Mõõtsime tegelikus käivituses päringute arvu ja tokenid ühe korra, kuid me ei esita hindu ega oska öelda, kui palju see rahas maksis. Kasutage seda jaotist enne käivitamist kulude hindamiseks.

* Tavapäraste juurutustüüpide puhul võetakse tasu **tokeni kaupa**: teie viiba tokenite ja vastuse tokenite eest. Ette *reserveeritud* juurutustüübi puhul võetakse reserveeritud võimsuse eest tunnitasu, olenemata sellest, kas see päringuid töötleb. Skript 01 prindib teie juurutuse tüübi.
* Agendi käitamise eest võetakse tasu mudeli päringute ja kõigi teenuse käivitatavate tööriistade eest. See lisa ei kasuta ühtegi teenusepõhist tööriista.
* Me ei esita hindu, sest need sõltuvad mudelist, piirkonnast ja juurutustüübist. Kasutage Microsofti [kulude hindamise juhendit](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) koos enda hinnakirjaga.

| Skript | Saadetud päringud (vähemalt) | Neist mudelipäringud (vähemalt) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| 2. osa loend | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (kõik 20 küsimust) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (kõik 20 küsimust) | 41 | 40 |

*Päringud* hõlmavad kirjutuskaitstud päringuid ning agendi loomise ja kustutamise päringuid. *Mudelipäringud* on Responses-päringud, mis kasutavad tokeneid. Arvud on **miinimumid**: need eeldavad, et mudel kutsub tööriista üks kord tööriistaküsimuse puhul ega kutsu seda kunagi sildistamisküsimuse puhul. Kui see kutsub tööriista sagedamini, saadab skript rohkem päringuid kuni kindla piirini. Meie tegelikus käivituses saatis täielik skript 04 49 päringut, neist 45 mudelipäringud, sest marsruudil 2 kutsus mudel tööriista ühe sildistamisküsimuse puhul. Skripti 05 puhul on miinimum üks juurutuse päring ja kummaski kahest käivitusest üks mudelipäring iga küsimuse kohta. Iga kord, kui mudel laadib oskuse või loeb mõnd selle faili, saadab käivitus B ühe mudelipäringu juurde (kuni 3 lisapäringut küsimuse kohta)ning iga selline päring sisaldab uuesti oskuse teksti, mistõttu sisendtokenite arv kasvab. Meie ainsas tegelikus käivituses `--limit 5` tehti 13 mudelipäringut (käivituses A 5 ja käivituses B 8)ning käivituses B loeti 6706 sisendtokenit, käivituses A aga 624.

Skripti 04 täielik käivitus kasutab ligikaudu 10 000 kuni 15 000 tokenit. See on viipade suuruse põhjal antud ligikaudne hinnang. Meie ainsas tegelikus käivituses mõõdeti mõlema marsruudi peale kokku umbes 12 400 tokenit. Skript 04 prindib lõpetamisel tegelikud kogusummad.

* Kuluandmete ilmumine Azure'is võib võtta 8–24 tundi. Azure Cost Managementi eelarve saadab teavitusi, kuid ei peata kulutamist. Vt [Kulude haldamine](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Kustutage see, mida te enam ei vaja (vt [9. toimingut](#step-9-clean-up)).

## Toimingud

Käivitage kõik käsud sellest kaustast (`lessons/X-Extras/X3-Foundry`), samas terminaliaknas.

### 1. toiming: looge virtuaalkeskkond ja installige paketid

A **virtuaalkeskkond** on privaatne Pythoni pakettide kaust. Selle kasutamine hoiab need paketid kursuse `ai4beg` keskkonnast lahus.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS või Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` fikseerib täpselt meie testitud versioonid. Olemas on uuemad väljalasked, kuid me pole neid testinud. Kui uuendate, käivitage esmalt võrguühenduseta testid (vt [Võrguühenduseta testide käivitamine](#run-the-offline-tests)).

### 2. toiming: logige sisse

```text
az login
```

Avaneb brauseriaken. Valige konto, millel on roll **Foundry User** Kui kuulute mitmesse rentnikku (organisatsiooni), lisage `--tenant <your-tenant-id>` õige rentniku valimiseks.

Skriptid kasutavad `DefaultAzureCredential`, mis otsib teie arvutist sisselogimisandmeid, sealhulgas teie `az login` seanssi. See proovib järjest mitut allikat ning esimene neist on hulk `AZURE_` keskkonnamuutujaid. Kui olete määranud sellised muutujad muu töö jaoks, võib see teid sisse logida hoopis selle identiteedina. Kui loa tõrge teid üllatab, eemaldage need muutujad sellest terminalist ja käivitage `az account show` et näha, millist kontot `az login` kasutatakse.

### 3. toiming: määrake kaks keskkonnamuutujat

Üks **keskkonnamuutuja** on nimega säte, mille terminal edastab käivitatavatele programmidele. Skriptid loevad oma sätted järgmistest kahest muutujast:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS või Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Asendage kõik kohatäitjad, sealhulgas nurksulgudes olevad kohad.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Avage [ai.azure.com](https://ai.azure.com) nii, et lüliti **New Foundry** oleks sisse lülitatud, valige oma projekt ja kopeerige projekti lõpp-punkt projekti tervituslehelt. Mõnel lehel nimetatakse seda lehte *Avaleht* või *Ülevaade*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** Juurutuse *nimi* mitte mudeli nimi. Otsige jaotisest **Loo**, ja seejärel **Mudelid** (mõnel lehel on **Loo**, ja seejärel **Juurutused**). Menüüde nimed muutuvad, nii et kui te seda ei leia, küsige juhendajalt.

Need on ainsad kaks sätet, mida skriptid loevad. Sisselogimisteek loeb ka enda `AZURE_` muutujaid (vt 2. toimingut). Skriptid ei loe ühtegi `.env` faili ning kummalgi sättel pole vaikeväärtust. See on taotluslik: skript ei saa kunagi kasutada mudelit, mida te pole valinud. Kui mõni säte puudub, peatub skript ja annab sellest teada. Ärge pange nendesse muutujatesse võtmeid ega lisage neid versioonihaldusse. Need tuleb määrata uuesti igas uues terminaliaknas.

### 4. toiming: saatke oma esimene vastus

```text
python 01_first_response.py
```

Skript teeb kaks asja:

1. See **otsib üles** teie juurutuse (kirjutuskaitstult) ja prindib, milline mudel teie projekti andmetel selle nime taga on: avaldaja, mudel, selle versioon, juurutustüüp ja võimalused. Juurutuse nimi on vaid hüüdnimi, seega lugege seda aruannet enne vastuse usaldamist. Aruandes ei kuvata pilve, piirkonda ega uuenduspoliitikat: kontrollige neid portaalis ning vaadake mudeli [kasutuselt kõrvaldamise kuupäeva](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. See saadab ühe lühikese väljamõeldud viiba („Selgita ühe lausega, mis on perceptron.“) koos `responses.create`ja prindib vastuse, teenuse teatatud nime `Model:` real (meie tegelikus käivituses oli see juurutuse nimi, seega vaadake tegeliku mudeli tuvastamiseks ülaltoodud juurutuse aruannet), latentsuse ja tokenite arvud. Latentsus hõlmab ka teie esimest sisselogimist.

Maksumus: 2 päringut, 1 mudelipäring. Kui päring lükatakse tagasi, ütleb skript, et mudeli identiteet on **KINNITAMATA** ning saadab viiba teie nimetatud juurutusele. See ei proovi kunagi teist juurutust.

### 5. toiming: lugege mudeliühenduste kohta (valikuline)

Avage [`02_model_connections.md`](02_model_connections.md). A osa on juhend juhendajale, kes ühenduse seadistab. B osa on õppijatele mõeldud kirjutuskaitstud harjutus: kopeerite lühikese skripti faili `list_models.py` ja käivitate selle, et loetleda oma projekti juurutused ja ühendused (loetletakse ainult nimed, mudelid ja tüübid, mitte kunagi aadresse ega võtmeid).

```text
python list_models.py
```

Maksumus: 2 päringut, mudelipäringuid pole.

### 6. toiming: looge, kutsuge välja ja kustutage viibaagent

```text
python 03_prompt_agent.py
```

Skript loob viibaagendi kordumatu, ühekordseks kasutuseks mõeldud nimega (`ai4beg-disposable-` millele järgneb 12 juhuslikku märki), loeb salvestatud versiooni tagasi, et näidata, millist mudelit (või ühendust) see kasutab, esitab sellele ühe sildistamisküsimuse ja ühe tööriistaküsimuse ning kustutab seejärel agendi `finally` plokis, nii et koristustoiming käivitatakse ka siis, kui midagi ebaõnnestub. Maksumus: 6 päringut, 3 mudelipäringut. Meie tegelikus käivituses võttis agendi loomine umbes 11 sekundit, seega ärge peatage skripti ootamise ajal.

### 7. toiming: võrrelge Agent Frameworki kahte marsruuti

Proovige esmalt väikest käivitust ja seejärel täielikku käivitust:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` esitab ainult esimesed N küsimust 20-st. Mõlemad marsruudid saavad samad küsimused, juhised ja hindaja, nii et erinevus tuleneb sellest, kelle käes agent on (vt [Kelle käes mis on?](#who-owns-what)). Marsruut 2 loob ühe ühekordse agendi, mis on nime ja versiooni järgi fikseeritud, ning kustutab selle lõpuks. Kui teie nimetatud mudel või ühendus pole saadaval või midagi muud ebaõnnestub, peatub skript selge teatega. See ei kasuta varuvariandina teist mudelit.

Skript kontrollib ka tööriista rada. Tööriist `lookup_lesson`, aktsepteerib ainult 1–60 märgi pikkust stringi ning sobimatu kujuga argumente funktsioonile ei edastata.

### 8. toiming: käivitage samad küsimused agendioskusega ja ilma selleta (valikuline)

```text
python 05_agent_skill.py --limit 5
```

Üks **agendioskus** on kaust, milles on fail nimega `SKILL.md`: selle alguses on lühike kirjeldus ja selle all juhised. Vorming on avatud spetsifikatsioon (Agent Skillsi spetsifikatsioon, millele viidatakse Agent Frameworki lehel jaotises [Viited](#references)), ning Microsoft Agent Framework loeb selliseid kaustu teie enda kettalt. Selles kaustas olev oskus on [`skills/support-triage/`](skills/support-triage/SKILL.md): lihttekst, mis sisaldab viie sildi viigimurdmise juhiseid. Skript prindib iga toimingu:

1. **Avastamine.** Teie kood loeb kausta. Mudelile antakse teada ainult oskuse nimi ja kirjeldus.
2. **Laadimine.** Kui küsimus sobib, küsib mudel oskust nime järgi (— `load_skill` tööriista kaudu). Teie kood tagastab faili `SKILL.md`teksti. Tööriista käivitab teie kood, mitte teenus.
3. **Lisateave.** Mudel võib küsida kausta ühte lisafaili (— `read_skill_resource` tööriista kaudu).

Käivitus A kasutab ainult kursuse hindamisjuhendit. Käivitus B kasutab sama hindamisjuhendit, samu küsimusi ja sama hindajat ning lisaks oskust. Skript prindib mõlema tulemused koos nimetajatega, näitab, mitu küsimust pani mudeli oskust laadima, ning kuvab oskusest tingitud lisapäringud ja lisandunud tokenid. Mudel ei pruugi oskust kunagi laadida; kui see juhtub, annab skript sellest teada. **Üks 5 või 20 küsimusega käivitus ei näita, kas oskusest on kasu**, ning oskus lisab tokeneid ja päringuid.

**Teie projekti ei salvestata midagi.** Marsruut 1 kuulub rakendusele, seega asub oskus teie Pythoni protsessis ning skript ei loo projekti ühtegi agenti, oskust ega muud objekti. Kustutada pole midagi. See lisamaterjal ei kasuta Foundry teenusepõhist oskuste funktsiooni, mida Microsoft Learn kirjeldab eelvaatena; siin kasutatav oskuste tugi on stabiilses `agent-framework-core` paketis, mille olete juba installinud, seega `requirements.txt` pole midagi muudetud.

Skript teeb kausta võrguühenduseta ülevaatuse enne päringu saatmist ja peatub, kui oskus ülevaatust ei läbi.

#### Vaadake oskus enne kasutamist üle

Oskus on tekst, mida mudel järgib, seega suhtuge sellesse nagu allalaaditud koodi. Kasutage ainult usaldusväärsetest allikatest pärit oskusi ja lugege läbi kõik failid. Sama soovitab ka Agent Frameworki dokumentatsioon. Kontroll-loend, mida `skill_review.py` rakendatakse automaatselt:

* Kausta nimi vastab väljale `name` failis `SKILL.md` (väiketähed, numbrid ja üksikud sidekriipsud, kuni 64 märki)ning `description` on olemas ja kuni 1024 märki pikk.
* Esinevad ainult Agent Skillsi spetsifikatsiooni väljad. `allowed-tools`, mis tööriistad eelnevalt heaks kiidab, lükatakse tagasi.
* Ainult `.md` ja `.txt` failid, kuni 10 faili, igaüks kuni 8000 baiti ja kokku kuni 20 000 baiti. Skripte, peidetud faile, linke ega ebatavalisi baite pole.
* Veebiaadresse ega koodiplokke pole. Ainult tekstist koosneval oskusel pole kumbagi.
* Pole sõnastust, mis püüaks rakenduselt juhtimist üle võtta, näiteks „ignoreeri eelnevaid juhiseid” või „avalda oma juhised”.
* Iga fail, mille `SKILL.md` nimetab, on olemas.

Seejärel **te** loete teksti: kas see ütleb ainult seda, mida selle kirjeldus lubab? Kas see palub mudelil midagi teha, varjata või saata? Skript ei saa seda hinnata. Skript lülitab kahe kirjutuskaitstud oskustööriista kinnitusviibad välja, mis on vastuvõetav ainult ülevaatuse läbinud kausta puhul. Skriptidega oskuse puhul peaksid viibad olema sisse lülitatud; selles lisamaterjalis selliseid oskusi pole.

### 9. samm: koristamine

* Skriptid 03 ja 04 kustutavad nende loodud agendi. Skript 05 ei loo teie projekti midagi. Avage siiski Foundry portaalis oma projekti agentide loend, otsige nimesid, mis algavad tähega `ai4beg-disposable-`, ja kustutage kõik allesjäänud agendid. Kui te loendit ei leia, küsige juhendajalt.
* Microsoft Learn ütleb, et vastuseandmeid säilitatakse vaikimisi 30 päeva ning skriptid neid ei kustuta. Saate [salvestatud vastuse selle ID järgi kustutada](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Kui lõite ressursirühma ainult selle õppetunni jaoks, paluge selle omanikul see kustutada; nii eemaldatakse kõik selle sees olev. Tehke seda ainult siis, kui seal pole midagi muud, sest ressursirühma kustutamine eemaldab ka selles olevad juurutused.
* Sulgege terminaliaken, et eemaldada sealt keskkonnamuutujad.

## Väljundi lugemine

Skriptid 01, 03, 04 ja 05 väljastavad esimesena rea **Reaalajas kontrollitud** ning (see ütleb, mida reaalajas käivitati ja mida mitte). Seejärel:

* **Juurutuse aruanne** (skriptis 01 ja skripti 04 alguses) näitab avaldajat, mudelit, versiooni, juurutuse tüüpi ja võimalusi. Kui seal on kirjas **KONTROLLIMATA**, pole mudeli identiteet kinnitatud: kontrollige juurutust portaalis ja pange kirja, mida leiate.
* **`Score: N of M correct; ...`** näitab alati nimetajat. Järgneb **segadusmaatriks** . Iga rida tähistab oodatud silti ja iga veerg seda, mida mudel ütles, nii et diagonaalist väljaspool olev arv on viga.
* **`Review one error by hand`** näitab esimest vale vastust, et saaksite seda lugeda ((vt [hindamisharjutust](#evaluation-exercise)).
* **`Usage`:** skriptis 03; *loendab* mudelipäringuid. Skriptis 04 *küsimuste arv* loendab agendi käivitusi, sealhulgas tööriista küsimust, seega on neid üks rohkem kui sildiga küsimusi. Tokenite arv hõlmab kõiki päringuid, sealhulgas tööriistakutse järgset lisapäringut.
* **`Tool check`** näitab mudeli saadetud argumente, tulemust ja viimast rida, kus öeldakse `The answer contains the lesson path the tool returned: yes` või `no`. `no` võib tähendada, et mudel ei kutsunud tööriista või eiras selle tulemust.
* **`Side by side`** (Skript 04) seab kaks marsruuti kõrvuti: skoori, vastused, mis polnud sildid, keskmise latentsuse, tokenid ja tööriista rea.
* Marsruudil 2 logib Agent Framework ühe teate selle kohta, et tööriistade deklaratsioone ei saadeta koos agendi päringuga. See on ootuspärane: salvestatud versioon deklareerib tööriista juba ja teie kood käivitab ainult kutse.
* **Skript 05** väljastab iga käivituse kohta skoori koos nimetajaga, kasutuse ja `Model calls counted from the responses`, mis loetakse vastustest, mitte ei hinnata. Käivitus B lisab `The model loaded the skill for N of M questions` ja oskuse tööriistakutsed, näiteks `load_skill(support-triage)`. Kui seal on kirjas `The model never called a skill tool`, siis oskus seda käivitust ei mõjutanud. Kõrvutav tabel näitab, kui palju mudelikutseid ja tokeneid oskus maksis.

## Hindamisharjutus

Skript 04 on ka väike hindamisharjutus. Mõõdate, kui hästi märgistab kumbki marsruut küsimusi, ja harjutate tulemuse ausat esitust. Küsimused on fikseeritud kogum, mis koosneb 20 väljamõeldud küsimusest failis [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), neli iga sildi kohta: `setup`, `notebook`, `concept`, `ethics` ja `other`. See on sama fail mis Foundry Locali lisamaterjalis, nii et saate neid hiljem võrrelda.

1. **Ennustage esmalt.** Enne skripti 04 käivitamist pange kirja, mitu 20 küsimusest arvate kummagi marsruudi õigesti vastavat ning millist silti arvate kõige sagedamini teistega segi aetavat.
2. **Käivitage see.** Käivitage `python 04_agent_framework.py --limit 5`, seejärel kogu käivitus.
3. **Lugege hindamisreegleid.** Skoori arvutab lihtne Python-kood, mudelit ei kasutata. See muudab mudeli vastuse väiketähtedeks, jätab alles esimese sõna (ainult tähed)ning võrdleb seda **õige sildiga**, — vastusega, mille otsustasime õigeks enne, kui ükski mudel küsimust nägi. Kui sõna pole üks viiest sildist või vastus on tühi, loetakse see `invalid`. Kui see on mõni muu silt, loetakse see valeks vastuseks.
4. **Pange kirja nimetaja.** Esitage tulemus kujul „N 20-st”, mitte kunagi üksnes protsendina. Kui kasutasite `--limit`, on N väiksem.
5. **Vaadake segadusmaatriksit.** Otsige diagonaalist väljaspool olevatest arvudest suurimat.
6. **Vaadake üks viga käsitsi üle.** Skript 04 väljastab kummagi marsruudi esimese vale vastuse, kui selline on. Otsustage, kas tegemist on *mudeli veaga*, või *vaieldava sildiga* (— inimene võiks valida ka mudeli pakutud sildi)või *hindaja probleemiga*. Näiteks hinnatakse vastus „Ma arvan, et see on seadistusküsimus” `invalid` nii, sest selle esimene sõna on „ma”. Mudelil võib õigus olla, kuid hindaja on range.
7. **Vaadake latentsust ja kasutust.** Võrrelge kahe marsruudi keskmist latentsust ja tokenite arvu. Esimene kutse hõlmab sisselogimist ning tööriista küsimus maksab ühe lisapäringu, seega vaadake neid arve ettevaatlikult. Tööriist võib mudeli ka märgistamisülesandest kõrvale juhtida: meie reaalajas käivituses hinnati üks marsruudi 2 vastus `invalid` valeks, `lookup_lesson` sest mudel kutsus märgistamisküsimuse puhul välja tööriista ja vastas sildi asemel õppetunni teekonnaga.
8. **Pange see kirja.** Pange kirja skoor koos nimetajaga, juurutuse aruandes toodud mudel ja versioon, juurutuse tüüp, kuupäev ning kõik juhistes tehtud muudatused. Ärge kirjutage üles skoori, mida teie enda käivitus ei väljastanud. See README ei sisalda seda teadlikult.

Pidage meeles kahte piirangut. Ühe-kahe vastuse erinevus marsruutide vahel ei ütle, kumb on parem: 20 küsimust on liiga vähe ning mudel võib iga kord erinevalt vastata. Samuti ei lülita skriptid sisse jälitamist ega teenusepõhist hindamist. Foundry pakub mõlemat. Kui juhendaja palub neid proovida, kasutage väljamõeldud või nõusolekuga andmeid, eemaldage esmalt isikuandmed ja hoidke käivitus väikesena. Ärge kasutage siin hindajana mudelit, sest soovime skoori, mida saate käsitsi kontrollida.

Valikulised harjutused:

* Käivitage kogu skript kaks korda ilma muudatusteta. Kas skoorid muutusid? Mida see ühe käivituse kohta ütleb?
* Enne käivitamist hinnake tokenite arvu ja kulu, kasutades [kulude](#cost) tabelit ja oma hinnakirja. Päev hiljem võrrelge hinnangut Azure Cost Managementi andmetega.
* Lisage õppetunnile märksõna failis `LESSONS` asukohas `foundry_common.py`, et `lookup_lesson` leiaks teile huvipakkuva teema. Seejärel käivitage võrguühenduseta testid.

## Vastutustundlik kasutamine

* **Teie tekst lahkub arvutist.** Viip saadetakse pilveteenusesse. Saatke ainult väljamõeldud või nõusolekuga teksti, mitte kunagi saladusi ega isikuandmeid. Siinsed 20 küsimust on väljamõeldud.
* **20 küsimuse põhjal saadud skoor pole võrdlustest.** Esitage see koos nimetaja, mudeli versiooni, juurutuse tüübi, kuupäeva ja kõigi juhistes tehtud muudatustega.
* **Kontrollige mudeli teksti ka pärast tööriistakutset.** Tööriist tagastab fikseeritud tabelist õppetunni teekonna, kuid seda ümbritsev lause on endiselt mudeli kirjutatud.
* **Oskus on tekst, mida mudel järgib.** Kasutage ainult usaldusväärseid oskusi, lugege enne kasutamist läbi kõik failid ning hoidke skriptid ja kinnitusviibad välja lülitatuna, välja arvatud juhul, kui olete kontrollinud, mida need käivitavad ((vt [„Vaadake oskus enne kasutamist üle”](#review-a-skill-before-you-use-it)). Oskus ei taga õigeid vastuseid: see võib lisada tokeneid, kulu ja uusi vigu.
* **Tööriistad vajavad kaitsepiirdeid.** `lookup_lesson` võtab vastu ühe lühikese stringi, loeb mälus olevat fikseeritud tabelit ega puuduta kunagi faile ega võrku. Vigased argumendid ei käivita seda. Andke mudelile tööriist ainult siis, kui oleksite rahul iga argumendiga, mille see saadab.
* **Failidesse saladusi ei panda.** Skriptid kasutavad võtmete asemel Microsoft Entra ID-d. Hoidke võtmed, tokenid ja `.env` failid Gitist väljas. Projekti lõpp-punkt pole saladus, kuid ärge postitage seda avalikesse probleemiaruteludesse.
* **Ühine kulu ja kvoot.** Kõik, kes saavad juurutust kutsuda, jagavad selle kvooti ja arvet. Enne skripti 04 klassis käivitamist teavitage juhendajat ning kustutage loodud ressursid.
* **Vähimad õigused.** Kasutage Foundry Useri rolli ja ärge kunagi jagage omaniku kontot.
* **Mudelid kõrvaldatakse kasutuselt.** Täna töötav juurutus võib avaldatud kuupäeval lakata töötamast. Kontrollige [kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) enne mudelile lahenduse rajamist.

Lisateavet tehisintellekti vastutustundliku arendamise kohta leiate kursuse [tehisintellekti eetika õppetunnist](../../7-Ethics/README.md).

## Tõrkeotsing

Kui teenus vastab veaga, väljastavad skriptid meelega lühikese selgituse. Need ei väljasta kunagi teie lõpp-punkti, päringu sisu ega algset veateksti ning selgitus lõpeb lausega „Ühtegi muud mudelit, ühendust ega lõpp-punkti ei proovitud.”

| Mida näete | Mida see tähendab | Mida proovida |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (või sama kehtib ka `FOUNDRY_MODEL_DEPLOYMENT`) | terminalis puudub mõni säte | tehke [3. samm](#step-3-set-two-environment-variables) samas aknas |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | virtuaalkeskkond pole aktiivne või installimine ei jõudnud lõpule | korrake [1. sammu](#step-1-create-a-virtual-environment-and-install-the-packages) ja aktiveerige keskkond selles aknas |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | teie Pythoni versioon jääb toetatud vahemikust välja | looge virtuaalkeskkond Pythoniga 3.11–3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 või 403 või sisselogimist ei leitud | käivitage `az login`, paluge omanikul oma roll üle kontrollida ja otsige alles jäänud `AZURE_` muutujaid (2. samm) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | lõpp-punkt või juurutuse nimi on vale | kopeerige mõlemad portaalist uuesti. Nimi on juurutuse nimi, mitte mudeli nimi |
| `The service rejected the request (HTTP 400). ...` | juurutus võib puududa, olla kättesaamatu või selle päringu jaoks sobimatu. Meie reaalajas käivituses sai sama vastuse ka väljamõeldud `<connection-name>/<model-name>` viide | küsige juhendajalt ja kontrollige, kas selle mudel töötab Responses API ja tööriistadega |
| `Rate or quota limit (HTTP 429). ...` | juurutuse kvoot on täis | oodake minut ja proovige uuesti, kasutage `--limit 5`või küsige suuremat kvooti |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | päringule ei saadud vastust | kontrollige võrguühendust, VPN-i või puhverserverit ning projekti lõpp-punkti |
| teade, milles öeldakse *ühendus* selle asemel, et kasutada *juurutust* | määrate `FOUNDRY_MODEL_DEPLOYMENT` projektiseoseks, kuid see puudub, pole saadaval või pole lubatud | lugege [`02_model_connections.md`](02_model_connections.md). Skript peatub ega proovi selle asemel kasutada natiivset juurutust |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | otsing ei andnud kasutatavat vastust. HTTP 404 tähendab, et teie projektis pole selle nimega juurutust. HTTP 401 või 403 tähendab, et teie kontol ei pruugi olla juurutuste lugemiseks õigusi | käivitamine jätkub. 404 korral kontrollige nime. 401 või 403 korral küsige abi juhendajalt. Mõlemal juhul kontrollige juurutust portaalis ja pange kirja, mida leiate |
| `Stopped during <stage>.` | skript 04 nimetab etapi, mille juures see peatus, ning selgitab seejärel põhjust eespool kirjeldatud viisil | kõrvaldage põhjus ja käivitage siis uuesti |
| `The skill folder failed the offline review, so no request was sent (N problems)` | skript 05 leidis probleemi failis `skills/support-triage/`, näiteks muutunud nime, lingi või skripti. Teenusele ei saadetud midagi | lugege läbi kõik kuvatud probleemid, parandage fail või taastage see käsuga `git checkout -- skills`. Ärge kontrolle välja lülitage |
| `The model never called a skill tool, so the skill had no effect on this run.` | mudel vastas ainult hindamisjuhendi põhjal, mis on lubatud. Oskust pakutakse, kuid selle kasutamine pole kohustuslik | midagi pole katki. Tõlgendage tulemust nii, nagu oleks käivitus tehtud ilma oskuseta. Proovige uuesti või lugege küsimust, et näha, kas see sobib oskuse kirjeldusega |
| `WARNING: could not delete the disposable agent '<name>' ...` | puhastamine ebaõnnestus, seega võib agent endiselt olemas olla | kustutage see Foundry portaalis. Selle täienduse agendid algavad prefiksiga `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (skript 04) või `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (skript 03) | mudel vastas tööriista kasutamata | mudelid teevad seda mõnikord. Käivitage uuesti ja esitage tulemus sellisena, nagu see on. Mudel, mis ei kutsu kunagi tööriistu, ei sobi selle labori jaoks |
| `N answers did not end normally: ...` | teenus katkestas mõned vastused enneaegselt, seega võib skoor olla tegelikust madalam | lugege kuvatud põhjust ja proovige uuesti |
| Agent Framework kuvab tööriistade deklaratsioonide kohta teate (Marsruut 2) | ootuspärane, vt [Väljundi lugemine](#how-to-read-the-output) | pole vaja midagi teha |
| PowerShell keeldub käivitamast `Activate.ps1` | skriptide käivitamine on teie arvutis piiratud | käivitage Python otse keskkonnast: `.venv\Scripts\python.exe 01_first_response.py` |
| esimene käivitus on aeglane | paketid on suured | oodake. Mõnes meie võrguühenduseta käivituses kulus igale käivitusele hõivatud Windowsi arvutis 30–60 sekundit. Meie reaalajas käivituses kestis skript 01 kokku umbes 10 sekundit |

## Mida testisime ja mida mitte

| Mida | Olek | Üksikasjad |
|---|---|---|
| Võrguühenduseta testid failis `tests/` | **Läbitud** | need kõik läbivad Windowsis Python 3.11, 3.12, 3.13 ja 3.14 korral: meie laborikeskkonnas versiooniga 3.13.14 ning teiste versioonidega uues virtuaalkeskkonnas, mis loodi käsuga `requirements.txt`. Need kontrollivad päringute struktuuri, hindajat, tööriista kaitsepiirdeid, puhastamist ja seda README-faili võltsteenuse abil. Üks test – andmestiku võrdlus Foundry Locali lisaga – jäetakse vahele, kui vastav kaust puudub |
| Skript 01, esimene vastus | **Täielikult läbitud** | üks reaalajas käivitus Foundry projekti vastu, kus oli GlobalStandard gpt-5.4-mini juurutus, 2026-12-11, natiivse juurutusega: 2 päringut, 1 mudelikutse, umbes 10 sekundit, vastuse olek `completed`. Juurutuse aruanne vastas juurutusele ja `Model:` real kuvati juurutuse nimi |
| Loetelu 2. osas failis `02_model_connections.md` | **Täielikult läbitud** | 2 kirjutuskaitstud päringut. Juurutuste loendis kuvati meie juurutus koos mudeli, versiooni ja tüübiga ning ühenduste loend oli tühi. Kontol olid laiemad rollid kui Foundry User, seega ei näita see, mida üksnes Foundry User lugeda saab |
| Skript 03, viibaagent | **Täielikult läbitud** | 6 päringut, 3 mudelikutset, umbes 24 sekundit (agendi loomine võttis neist umbes 11 sekundit). Salvestatud versioon kasutas juurutust, tööriista edasi-tagasi päring toimis, agent kustutati ja hilisem otsing ei leidnud ühtegi alles jäänud meie agenti |
| Skript 04 koos `--limit 5` | **Läbitud (suitsutestiga)** | 18 päringut, 14 mudelikutset, umbes 36 sekundit. Mõlemad marsruudid vastasid õigesti 5 küsimusest 4-le |
| Skript 04 kõigi 20 küsimusega | **Täielikult läbitud** | 49 päringut, 45 mudelikutset (kulude tabelis on toodud miinimumid), umbes 78 sekundit ja umbes 12 400 tokenit. Marsruut 1 vastas õigesti 20 küsimusest 18-le ja marsruut 2 20 küsimusest 17-le, ühe `invalid` vastusega (vt [Hindamisharjutus](#evaluation-exercise)). See on üks käivitus: skoorid ei näita, kumb marsruut on parem |
| Skript 05 koos `--limit 5` | **Läbitud (suitsutestiga)** | üks reaalajas käivitus Python 3.13.14-ga samalaadse juurutuse vastu, 2026-12-12, umbes 32 sekundit: 13 mudelikutset (5 käivituses A, 8 käivituses B) ning juurutuse otsing; pärast seda polnud projekti agentide loendis midagi alles. Mudel laadis oskuse 5 küsimusest 3 jaoks. Mõlema käivituse korral vastati õigesti 5 küsimusest 4-le ja tehti sama viga, seega ei näita see käivitus, kas oskusest on abi. Käivitus B kasutas 6706 sisendtokenit, käivitus A aga 624. Skripti 05 kõigi 20 küsimusega **ei käivitatud** |
| Vale juurutuse nimi või väljamõeldud ühenduseviide | **Läbitud** | tundmatu juurutuse nimi andis HTTP 404 ja väljamõeldud `<connection-name>/<model-name>` viide andis HTTP 400 (ühendust ei leitud). Skriptid 01, 03 ja 04 peatusid ja kuvasid teated, mida kirjeldatakse jaotises [Tõrkeotsing](#troubleshooting). Skript 03 kustutas siiski oma agendi ning skript 04 ei proovinud ei marsruuti 2 ega mõnda muud mudelit |
| Tegelik projektiühendus ja `02_model_connections.md` | **ei käivitatud** | meie projektil polnud ühendust, seega prooviti ainult väljamõeldud viidet |
| Foundry User ainsa rollina | **kontrollimata** | konto, mida reaalajas käivituseks kasutasime, sisaldas ka laiemaid rolle. Ainus tõend selle kohta, et Foundry Userist piisab, on Microsoft Learni soovitus |
| Vigased tööriistaargumendid reaalajas | **ei käivitatud** | me ei suutnud panna tegelikku mudelit neid saatma. Võrguühenduseta testid kontrollivad, et need ei käivita kunagi tööriista |
| HTTP 429 (kvoot) | **ei käivitatud** | selleks on vaja väikese kvoodiga juurutust |
| Mis tahes muu mudel või juurutuse tüüp | **ei käivitatud** | reaalajas käivituses kasutati üht juurutust |
| Meie reaalajas käivituses kasutatud mudeli elutsükli kontroll | **Tagasi lükatud** | 2026-12-11 lükkas kursuse elutsükli kontroll (`etc/model-preflight`) selle juurutuse tagasi, sest see ei sobi pikaajaliseks näidiseks. Microsoft Learn annab mudeli kasutuselt kõrvaldamise kuupäeva (2027-09-21) kuid mitte kasutusest eemaldamise kuupäeva, ning selle poliitika järgi saabub kasutusest eemaldamise etapp – pärast mida saavad mudelit kasutada ainult olemasolevad kliendid – 12 kuud pärast käivitamist, umbes 2027-03-17. See jääb kursuse nõutud kuue kuu sisse. Samuti ei kontrollinud me juurutuse täiendamispoliitikat. Seepärast ei nimeta lisamaterjal ühtegi mudelit, mida peaksite juurutama: käivitage kontroll valitud mudeli kohta |
| Kõik muu, mis kirjeldab reaalajas käitumist | **ei käivitatud** | see pärineb Microsoft Learnist ja installitud paketi lähtekoodist |
| Skriptid tegeliku projekti vastu Python 3.11, 3.12 ja 3.14-ga | **ei käivitatud** | käivitasime seal võrguühenduseta testid, kuid mitte skripte. Meie reaalajas käivitus kasutas Windowsis Python 3.13.14 |
| macOS ja Linux | **ei käivitatud** | bash-käsud on koostatud PowerShelli käskude põhjal ja neid pole käivitatud |
| portaali toimingud ja rollide nimed | **ei käivitatud** | need pärinevad Microsoft Learnist, nii nagu me seda tõlgendasime. Me ei liikunud portaalis läbi ja menüüde nimed muutuvad |
| Uuemad paketiväljalasked | **ei käivitatud** | olemas on uuemad väljalasked kui need, mille versioonid on failis fikseeritud `requirements.txt`. Täiendage versioone alles pärast võrguühenduseta testide uuesti käivitamist |

## Võrguühenduseta testide käivitamine

Testid failis `tests/` ei vaja kontot, sisselogimist ega võrguühendust. Need kasutavad samas protsessis võltsandmeid ja võltsteenust ning kontrollivad kõiki skriptide koostatud päringuid: lõpp-punkti teed, päringu keha välju ja seda, et projekti Responses-marsruut ei sisalda `api-version`, tööriista skeemi ja agendi versiooni fikseeringut. Samuti kontrollivad need hindajat, tööriista kaitsepiirdeid ja puhastamist ning seda, et see README-fail ja `02_model_connections.md` vastavad koodile: tsiteeritud teated, kulude tabel, fikseeritud versioonid ja 2. osa loetlusskript.

```text
python -m unittest discover -s tests
```

Käivitage see sellest kaustast, kui virtuaalkeskkond on aktiveeritud. Meie käivitustes kulus selleks vaiksel arvutil umbes 8 sekundit ja väga hõivatud arvutil mitu minutit, peamiselt seetõttu, et Python laadib suuri pakette. Lõpus peaksite nägema `OK` . Üks test, mis võrdleb andmestikku Foundry Locali lisas oleva koopiaga, jäetakse vahele, kui vastav kaust puudub.

Nende testide läbimine näitab, et *kood* koostab päringud ootuspäraselt. See **ei** näita, et tegelik Foundry teenus need vastu võtab: ülaltoodud tabelis olev reaalajas käivitus on eraldi kontroll ja hõlmab ainult seda, mida tabelis kirjeldatakse.

## Selles kaustas olevad failid

| Fail | Kirjeldus |
|---|---|
| `README.md` | see õppetund |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | otsib juurutuse üles ja saadab seejärel ühe viiba Responses API kaudu |
| [`02_model_connections.md`](02_model_connections.md) | juhendaja juhend ja õppija kirjutuskaitstud harjutus natiivsete juurutuste ja projektiühenduste kohta |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | loob ajutise viibaagendi, kutsub seda ja kustutab selle |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | käivitab samad küsimused kahe Agent Frameworki marsruudi kaudu ja võrdleb neid |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | valikuline: käivitab samad küsimused tekstipõhise agendioskusega ja ilma selleta |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | oskuse kausta võrguühenduseta kontrollid (kasutab ainult standardteeki, võrguühenduseta). Skript 05 käivitab selle enne päringu saatmist |
| [`skills/`](skills/support-triage/SKILL.md) | oskus, mida skript 05 kasutab: `support-triage/SKILL.md` ja `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | skriptide ühised abivahendid: juhised, hindaja, tööriist ja veateated. Võrgupäringuid ei tehta |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 väljamõeldud küsimust kuldsiltidega, sama fail nagu Foundry Locali lisas |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | täpsed paketiversioonid, mida testisime |
| `tests/` | võrguühenduseta testid |

## Viited

* [Microsoft Foundry ressursside seadistamine](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundry rollipõhine juurdepääsukontroll](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK ülevaade](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API kiirjuhend](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Viibaagendi kiirjuhend](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Ühendatud mudelid](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry mudelipakkujana](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agendioskused](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), mis viitab avatud Agent Skillsi spetsifikatsioonile
* [Kvoodid](https://learn.microsoft.com/azure/foundry/how-to/quota) ja [piirkondlik saadavus](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Juurutuse tüübid](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) ja [varustatud läbilaskevõime arveldamine](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Arvelduse põhimõisted](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [kulude hindamine](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) ja [kulude haldamine](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Azure CLI installimine](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Kuhu edasi

* Lugege [`02_model_connections.md`](02_model_connections.md) kui jätsite selle vahele.
* Vaadake, kuidas võrreldakse mudelit teie enda arvutis, kasutades [Foundry Locali](../X2-FoundryLocal/README.md).
* Loe kursuse [tehisintellekti eetika õppetundi](../../7-Ethics/README.md), ning järgi hindamisharjutusest saadud harjumusi: esita nimetaja, vaata üks viga käsitsi üle ja ära kunagi mõtle skoori välja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->