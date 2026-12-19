# Naudokite „Microsoft Foundry“ debesijoje (Papildoma neprivaloma dalis)

> **Tiesiogiai patikrinta naudojant „Foundry“ projektą su „GlobalStandard gpt-5.4-mini“ diegimu, 2026-12-11**, tik su savuoju diegimu. **Tiesiogiai nepatikrinta:** projekto ryšiai, kiti modeliai, vienintelį vaidmenį turintis „Foundry User“, HTTP 429 apribojimai, netinkamai suformuoti įrankių argumentai ir bet kuri sistema, išskyrus „Windows“ su „Python 3.13“ (žr. [Ką išbandėme ir ko neišbandėme](#what-we-tested-and-what-we-did-not)).
>
> **Šiai papildomai daliai reikia „Azure“ prenumeratos, ji gali kainuoti** (žr. [Išlaidos](#cost)). Jei prenumeratos neturite, pradėkite nuo [„Foundry Local“](../X2-FoundryLocal/README.md), kuri paleidžia modelį jūsų kompiuteryje ir nereikalauja paskyros.

Sveiki! Daugumoje kurso pamokų jūsų kodas vykdomas jūsų kompiuteryje. Šioje pasirenkamoje papildomoje dalyje parodoma, kas pasikeičia, kai modelis veikia **debesyje**, „Microsoft Foundry“ projekte, **kuris priklauso jums arba jūsų dėstytojui. Išsiųsite pirmąją užklausą, sužinosite, kaip modeliai pasiekia projektą, sukursite ir iškviesite nedidelį** raginimo agentą, **o tada tuos pačius 20 žymėjimo klausimų paleisite dviem**, „Microsoft Agent Framework“ **keliais**, ir galėsite juos palyginti pagal vieną nekintančią vertinimo rubriką.

Nuo šios pamokos nepriklauso nė viena kita pamoka, todėl galite ją praleisti ir grįžti, kada panorėję.

| Dalis | Failas | Ką atliksite |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Sužinosite, koks modelis veikia už jūsų diegimo pavadinimo, tada išsiųsite trumpą išgalvotą raginimą |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Sužinosite du būdus, kuriais modelis pasiekia projektą, ir išvardysite, ką turi jūsų projektas (tik skaitymo) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Sukursite versijuotą raginimo agentą trumpalaikiu pavadinimu, iškviesite jį ir panaikinsite |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Paleisite tuos pačius klausimus ir taikysite tą pačią vertinimo rubriką dviem „Agent Framework“ keliais, tada juos palyginsite |
| 5 (neprivaloma) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Paleisite tuos pačius klausimus su nedidele tik tekstą naudojančia funkcija ir be jos: **agento geba**, ir pamatysite, kada modelis ją įkelia |

## Ko išmoksite

* Kas yra „Foundry“ projektas, projekto galinis punktas ir modelio diegimas
* Kaip prisijungti naudojant „Microsoft Entra ID“, o ne API raktą, ir kokio vaidmens jums reikia
* Kaip siųsti užklausą „Responses API“ naudojant „Azure AI Projects SDK“ ir kaip patikrinti, kuris modelis iš tikrųjų veikia už diegimo pavadinimo
* Kuo skiriasi savasis diegimas nuo projekto ryšio su modeliu kitame ištekliuje
* Kaip sukurti, iškviesti ir panaikinti versijuotą raginimo agentą
* Kuo programos valdomas agentas skiriasi nuo paslaugos valdomo agento, naudojant tą pačią užduotį ir tą pačią vertinimo rubriką
* Kaip vertinti atsakymus pagal nekintančią vertinimo rubriką, nurodyti vardiklį ir rankiniu būdu peržiūrėti vieną klaidą
* Kas yra agento geba, kaip ji žingsnis po žingsnio pasiekia modelį ir kaip peržiūrėti gebą prieš ja pasitikint (5-oji neprivaloma dalis)
* Kiek gali kainuoti pirmoji užklausa, agento vykdymas ir visa pamoka, prieš juos paleidžiant

## Kas yra „Microsoft Foundry“?

**„Microsoft Foundry“** yra „Microsoft“ debesijos platforma dirbtinio intelekto programoms ir agentams kurti. Savo darbą tvarkote **projekte.**. Projekte saugomi jūsų **modelių diegimai,**, agentai ir ryšiai su kitais ištekliais; jis turi vieną žiniatinklio adresą – **projekto galinį punktą.**. Jūsų kodas prisijungia naudodamas **„Microsoft Entra ID“ –**, prisijungimo tarnybą, apsaugančią jūsų „Azure“ paskyrą. Tarnyba nustato, ką jūsų paskyra gali daryti, pagal **vaidmenį.**.

Keletas šioje papildomoje dalyje vartojamų terminų:

| Terminas | Ką jis čia reiškia |
|---|---|
| „Foundry“ projektas | darbo sritis jūsų „Azure“ prenumeratoje, kurioje saugomi jūsų diegimai, agentai ir ryšiai |
| projekto galinis punktas | projekto žiniatinklio adresas, kurio formatas `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Tai nėra paslaptis, bet neskelbkite jo viešai |
| modelio diegimas | pavadinimu įvardyta modelio kopija, kurią gali iškviesti jūsų projektas. Jį kuriantis asmuo pasirenka pavadinimą, todėl diegimo pavadinimas yra pravardė, o ne įrodymas, koks tai modelis |
| „Responses API“ | užklausos formatas, kurį scenarijai naudoja raginimui išsiųsti ir atsakymui gauti. Projekto galiniame punkte jis suderinamas su „OpenAI Responses API“ |
| „Microsoft Entra ID“ | „Microsoft“ prisijungimo tarnyba. Prisijungiate vieną kartą naudodami `az login`, o scenarijai pakartotinai naudoja tą prisijungimą. API raktas nenaudojamas |
| vaidmuo | „Azure“ teisių rinkinys. Mažiausių teisių vaidmuo šiai papildomai daliai yra **„Foundry User“** (žr. [Reikalingas vaidmuo](#the-role-you-need-foundry-user)) |
| atpažinimo ženklas | nedidelė teksto dalis, maždaug trumpas žodis arba žodžio dalis. Modeliai skaito ir rašo atpažinimo ženklus, o paslauga paprastai taiko mokestį už kiekvieną jų |
| raginimo agentas | modelis, instrukcijos ir pasirenkami įrankiai, išsaugoti projekte su pavadinimu ir versijos numeriu |
| įrankis | įprasta funkcija, kurią modelis gali *paprašyti* jūsų kodo paleisti. Čia tai yra tik skaitymo kurso pamokos paieška |
| „Microsoft Agent Framework“ | „Microsoft“ atvirojo kodo biblioteka agentams „Python“ ir „.NET“ kurti. Šioje papildomoje dalyje naudojamas jos „Python“ paketas |

Laikui bėgant „Foundry“ pavadinimas keitėsi. Senesniuose puslapiuose ir ekrano kopijose gali būti parašyta *„Azure AI Foundry“* arba *„Azure AI Studio“,*, taip pat buvo pervadinti vaidmenys. „Foundry“ portale yra **„New Foundry“** jungiklis. Įsitikinkite, kad jis įjungtas, nes toliau aprašomi veiksmai skirti naujajam portalui.

## „Foundry Local“ ar nuotolinis „Foundry“ projektas?

Abiem atvejais vartojamas žodis *„Foundry“,*, tačiau tai skirtingi dalykai. „Foundry Local“ paleidžia modelį jūsų kompiuteryje. Nuotolinis „Foundry“ projektas paleidžia jį debesyje.

| | „Foundry Local“ ([kita papildoma dalis](../X2-FoundryLocal/README.md)) | Nuotolinis „Foundry“ projektas (ši papildoma dalis) |
|---|---|---|
| Kur veikia modelis | jūsų kompiuteryje | debesyje, jūsų diegimo „Azure“ regione |
| Ko reikia | nereikia paskyros, rakto ar mokėjimo | „Azure“ prenumeratos, „Foundry“ projekto, modelio diegimo ir vaidmens |
| Išlaidos | už paslaugą nemokama. Naudojamas jūsų kompiuterio procesorius ir diskas | paprastai mokama už atpažinimo ženklus, todėl kiekvienas vykdymas kainuoja |
| Prisijungimas | nereikalingas | „Microsoft Entra ID“ (`az login`) |
| Kuris modelis | tas, kurį pasirinksite ir atsisiųsite | tas, kuris veikia už jūsų diegimo pavadinimo. Pavadinimas nenusako tapatybės, todėl 01 scenarijus jį nuskaito ir parodo |
| Kur keliauja jūsų tekstas | raginimai ir atsakymai apdorojami jūsų kompiuteryje | jūsų raginimai siunčiami paslaugai. Naudokite tik išgalvotus duomenis arba duomenis, kuriuos leidžiama naudoti |
| Kas užtikrina modelio prieinamumą | jūs – kaip failą savo diske | paslauga ir diegimo savininkas. Modeliai nebeteikiami pagal paskelbtą grafiką |
| Kas gali nepavykti | didelis atsisiuntimas, lėtas kompiuteris | prisijungimo ar vaidmens problemos, kvotos apribojimai (HTTP 429), trūkstamas arba nebeteikiamas diegimas, netikėta sąskaita |
| Tinka | mokytis neturint paskyros | bendram klasės projektui, agentams, kuriuos jums saugo paslauga, ir įpročiams, reikalingiems tikriems projektams, lavinti |

Jei visa tai jums nauja, pirmiausia atlikite [„Foundry Local“ papildomą dalį](../X2-FoundryLocal/README.md) . Tai pirmasis žingsnis: prenumeratos nereikia, be to, joje išmoksite vertinimo principų, kurie vėl naudojami šioje papildomoje dalyje.

Nuotolinį modelį taip pat galima iškviesti tiesiogiai per jį turinčio „Azure“ ištekliaus adresą, nenaudojant projekto. Šis būdas neturi agentų, vertinimų ar „Foundry“ platformos įrankių, todėl šioje papildomoje dalyje jo nenaudojame ir nesame išbandę.

## Kam kas priklauso?

01 scenarijus – paprasčiausias atvejis: jūsų kodas siunčia raginimą tiesiai į projekto diegimą, o išsaugomas tik atsakymas (žr. [Išlaidos](#cost)). 03 ir 04 scenarijuose naudojami *agentai,*, o žodis *agentas* gali reikšti du skirtingus dalykus. Prieš paleisdami 04 scenarijų, perskaitykite šią lentelę:

| | 1-asis būdas: programos valdomas (`Agent` + `FoundryChatClient`) | 2-asis būdas: paslaugos valdomas (`FoundryAgent`) |
|---|---|---|
| Kas tai | Python procese esantis `Agent` objektas, kuris iškviečia jūsų diegimą | klientas, skirtas projekte saugomam agentui, susietam su pavadinimu ir versijos numeriu |
| Kam priklauso instrukcijos ir vertinimo rubrika | jūsų scenarijui | išsaugotai agento versijai (04 scenarijus sukuria laikiną agentą iš to paties teksto) |
| Kas apibrėžia įrankį | jūsų scenarijus | išsaugota agento versija |
| Kas vykdo funkciją | jūsų scenarijus | jūsų scenarijus. Paslauga niekada nevykdo funkcijos `lookup_lesson`; ji paprašo jūsų kodo ją vykdyti |
| Kuris modelis | diegimas, nurodytas `FOUNDRY_MODEL_DEPLOYMENT` | modelio (arba ryšio) parametre, išsaugotame agento versijoje. Šiam būdui „Agent Framework“ modelio nustatymo nereikia |
| Kas išsaugoma jūsų projekte | atsakymai, pagal numatytuosius nustatymus saugomi 30 dienų | agentas ir jo versijos bei atsakymai |
| Ką turite išvalyti | nieko, ką būtumėte sukūrę rankiniu būdu | laikiną agentą. Scenarijai jį panaikina bloke `finally` finally |
| Už ką mokate | modelio atpažinimo ženklus | modelio atpažinimo ženklus (už agento vykdymą mokama už modelio iškvietimus ir visus įrankius; šioje papildomoje dalyje nenaudojamas joks paslaugos pusės įrankis) |

* **Kiekvienas klausimas pradedamas iš naujo** abiem būdais. Vieno klausimo metu tolesnėje užklausoje po įrankio iškvietimo nurodomas ankstesnis atsakymas pagal jo ID: abiem būdais siunčiamas `previous_response_id` šis tolesnės užklausos parametras. Tiesiogiai išbandę patvirtinome, kad tikra paslauga priima šią tolesnę užklausą 03 scenarijuje ir abiem 04 scenarijaus būdais.
* Python procese veikiantis `Agent` agentas **nėra** „Foundry“ talpinamas agentas. Ši papildoma dalis neapima nei talpinamo agento diegimo, nei kelių agentų sistemų kūrimo.
* Scenarijuose nenaudojama senesnė „Assistants API“ (gijų ir vykdymų sąsaja) taip pat nenaudojama jokia tik peržiūros versijoje esanti funkcija.

## Prieš pradedant

Per pamokas projektą, diegimą ir vaidmenį paprastai parengia dėstytojas. Jei dirbate savarankiškai, „Microsoft“ [greitosios pradžios vadove, kaip nustatyti „Foundry“ išteklius,](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) rasite nurodymus.

| Ko reikia | Išsami informacija |
|---|---|
| „Azure“ prenumeratos | savo, mokyklos arba dėstytojo. Ši papildoma dalis gali kainuoti, todėl pirmiausia perskaitykite skyrių [Išlaidos](#cost) apie išlaidas |
| „Foundry“ projekto | „Foundry“ portale adresu [ai.azure.com](https://ai.azure.com) sukurto su įjungtu **„New Foundry“** jungikliu. Jums reikės projekto galinio punkto |
| modelio diegimo tame projekte | diegimo su modeliu, palaikančiu „Responses API“ ir įrankių iškvietimą, regione, kuriame turite kvotą. Šioje papildomoje dalyje modelio nerekomenduojame: paklauskite dėstytojo, kurį diegimą naudoti. Jis turėtų likti prieinamas bent šešis mėnesius po pamokų, todėl patikrinkite jo nebeteikimo datą |
| prisijungimo naudojant „Microsoft Entra“ | prisijungusioje „Azure CLI“ naudojant `az login` ([įdiekite ją](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| vaidmens | **„Foundry User“** jūsų projekte arba „Foundry“ ištekliuje (žr. toliau) |
| „Python“ | 3.11–3.14 versijų. Už šio intervalo ribų scenarijai sustabdomi ir parodomas pranešimas. Tiesiogiai bandėme su „Python 3.13.14“ sistemoje „Windows“. Mūsų bandymai be interneto ryšio sėkmingai atlikti sistemoje „Windows“ su „Python“ 3.11, 3.12, 3.13 ir 3.14 versijomis |
| Disko vietos | apie 110 MB „Python“ paketams |
| Trukmė | vieną kartą išmatuota sistemoje „Windows“, todėl tai nėra garantija: 01 scenarijus užtruko apie 10 sekundžių, 03 scenarijus – apie 24 (iš jų agentui sukurti prireikė maždaug 11 sekundžių), 04 scenarijui su `--limit 5` – apie 36 sekundes, o visam 04 scenarijui – apie 78. Prisijungimas gali užtrukti papildomą sekundę, kol prisijungimo biblioteka išbando kitus kredencialų šaltinius ir panaudoja jūsų `az login` seansą. Pirmasis kiekvieno scenarijaus paleidimas gali užtrukti ilgiau, nes „Python“ įkelia didelius paketus (kai kuriuose mūsų bandymuose be interneto ryšio, vykdytuose užimtu „Windows“ kompiuteriu, tai užtruko nuo 30 iki 60 sekundžių) |

Jei dar neparengėte „Python“ šiam kursui, pradėkite nuo vadovo [Kaip vykdyti kodą](../../0-course-setup/how-to-run.md).

### Reikalingas vaidmuo: „Foundry User“

**„Foundry User“** yra mažiausių teisių vaidmuo, kurį „Microsoft Learn“ rekomenduoja agentus kuriantiems ir bandantiems bei įdiegtus modelius naudojantiems asmenims. Prašykite jo, o ne „Owner“ ar „Contributor“. **Nepatikrinome, ar „Foundry User“ pakanka (NEPATIKRINTA):** tiesiogiai bandymui naudota paskyra taip pat turėjo platesnes teises, todėl bandymas neparodo, ką galima atlikti turint vien „Foundry User“ vaidmenį.

* **Pavadinimas:** „Foundry User“ anksčiau vadinosi **„Azure AI User“** iki „Microsoft“ pervadinant „Foundry“ vaidmenis. Teisės nepasikeitė. Kol diegiamas naujas pavadinimas, senesniuose puslapiuose ir kai kuriose portalo vietose vis dar gali būti rodomas senasis.
* **Aprėptis:** Microsoft vaidmens puslapyje nurodoma, kad jį reikia priskirti **Foundry ištekliui**, o SDK apžvalgoje nurodoma, kad jį reikia priskirti **Foundry projektui**. Prašykite šio vaidmens projektui, o jei prisijungimas ar užklausos vis tiek nepavyksta, prašykite jo ištekliui. Nepatikrinome, kurios aprėpties pakanka kiekvienai šio papildomo modulio užklausai.
* **Ko jis negali atlikti:** kurti projektų ar paskyrų, valdyti modelių diegimų ar publikuoti agentų. Šiam papildomam moduliui nieko iš to nereikia.
* **Tik skaitymo užklausos:** 1 ir 04 scenarijai nuskaito jūsų diegimo informaciją, o 2 dalyje išvardijami diegimai ir ryšiai. Šios užklausos mūsų tiesioginio bandymo metu veikė, tačiau paskyrai buvo priskirti platesni vaidmenys, todėl nepatikrinome, ar vien Foundry User leidžia juos nuskaityti. Jei užklausa atmetama, scenarijus nurodo, kad modelio tapatybė yra `UNVERIFIED` ir tęsia darbą su jūsų nurodytu diegimu. Jis niekada nepersijungia į kitą.
* **Kas gali jį suteikti:** projekto arba ištekliaus savininkas. Foundry portale savininkas atidaro **Tvarkyti**, tada **Projekto informacija**, tada **Vartotojai**, tada **Pridėti vartotoją**.
* **Scenarijuose:** Kol diegiami pavadinimų pakeitimai, Microsoft Learn pataria vietoj vaidmens pavadinimo naudoti jo apibrėžimo ID. Šis papildomas modulis nepriskiria vaidmenų programiškai, todėl jam nereikia nei vieno, nei kito.

Scenarijuose niekada nenaudojamas API raktas. Raktai apeina vaidmenų patikras, todėl naudojame tik Microsoft Entra ID. Išsamią informaciją rasite [vaidmens puslapyje](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) .

### Regionas ir kvota

Diegimas yra viename Azure regione, o ne kiekvienas modelis siūlomas kiekviename regione. Kiekvienas diegimas naudoja **kvotą**: tai prenumeratai, regionui ir modeliui nustatyta riba, matuojama žetonais per minutę. Jei vienu diegimu naudojasi daug besimokančiųjų arba scenarijų 04 paleidžiate kelis kartus iš eilės, paslauga gali pateikti atsakymą **HTTP 429** (per daug užklausų). Tada scenarijuje pateikiamas pranešimas „Dažnio arba kvotos riba (HTTP 429)“. Palaukite minutę ir paleiskite dar kartą arba paprašykite dėstytojo didesnės kvotos. Mažesniam bandymui naudokite `python 04_agent_framework.py --limit 5`. Kvotos peržiūrai gali reikėti kito vaidmens, todėl kreipkitės į dėstytoją.

Daugiau skaitykite Microsoft puslapiuose apie [kvotas](https://learn.microsoft.com/azure/foundry/how-to/quota) ir [regionų pasiekiamumą](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Kaina

> **Šių scenarijų vykdymas nėra nemokamas.** Tiesioginio bandymo metu vieną kartą užfiksavome užklausų ir žetonų skaičių, tačiau kainų nenurodome ir negalime pasakyti, kiek tai kainavo pinigais. Šiame skyriuje paaiškinama, kaip įvertinti išlaidas prieš ką nors paleidžiant.

* Už standartinio tipo diegimus mokama **už žetoną**: tiek užklausos žetonus, tiek atsakymo žetonus. Už *parengtąjį* diegimo tipą mokama už rezervuotą pajėgumą pagal valandas, nesvarbu, ar jis apdoroja užklausas. Scenarijus 01 išspausdina jūsų diegimo tipą.
* Už agento vykdymą mokama už jo modelio iškvietimus ir visus paslaugos vykdomus įrankius. Šiame papildomame modulyje nenaudojamas joks paslaugos pusėje vykdomas įrankis.
* Kainų nenurodome, nes jos priklauso nuo modelio, regiono ir diegimo tipo. Pasinaudokite Microsoft [išlaidų įvertinimo vadovu](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) ir savo kainoraščiu.

| Scenarijus | Siunčiamos užklausos (bent) | Iš jų – modelio iškvietimai (bent) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| 2 dalies sąrašas | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (visi 20 klausimų) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (visi 20 klausimų) | 41 | 40 |

*Užklausos* apima tik skaitymo užklausas ir agento kūrimo bei naikinimo iškvietimus. *Modelio iškvietimai* yra Responses užklausos, kuriose naudojami žetonai. Pateikti skaičiai yra **mažiausi**: jie daro prielaidą, kad modelis įrankį iškviečia vieną kartą – klausimui apie įrankį – ir niekada to nedaro žymėjimo klausimui. Jei įrankį jis iškviečia dažniau, scenarijus siunčia daugiau užklausų, iki nustatytos ribos. Mūsų tiesioginio bandymo metu visas scenarijus 04 išsiuntė 49 užklausas, iš jų 45 buvo modelio iškvietimai, nes 2 maršrute modelis įrankį iškvietė vienam žymėjimo klausimui. Scenarijaus 05 atveju mažiausias skaičius yra viena diegimo paieška ir po vieną modelio iškvietimą kiekvienam klausimui abiejuose vykdymuose. Kiekvieną kartą, kai modelis įkelia įgūdį arba nuskaito vieną iš jo failų, vykdymas B siunčia dar vieną modelio iškvietimą (iki 3 papildomų vienam klausimui), o kiekvieno tokio iškvietimo metu vėl siunčiamas įgūdžio tekstas, todėl daugėja įvesties žetonų. Vieno mūsų tiesioginio bandymo metu `--limit 5` buvo atlikta 13 modelio iškvietimų (5 vykdant A ir 8 vykdant B), o vykdant B nuskaityti 6 706 įvesties žetonai, palyginti su 624 vykdant A.

Visam scenarijaus 04 vykdymui sunaudojama maždaug 10 000–15 000 žetonų. Tai apytikris įvertis pagal raginimų apimtį. Vieno mūsų tiesioginio bandymo metu abiem maršrutams iš viso sunaudota apie 12 400 žetonų. Baigęs darbą scenarijus 04 išspausdina tikruosius skaičius.

* Išlaidų duomenys Azure gali pasirodyti tik po 8–24 valandų. Azure Cost Management biudžetas siunčia įspėjimus, bet išlaidų nesustabdo. Žr. [Išlaidų valdymas](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Panaikinkite tai, ko jums nebereikia (žr. [9 veiksmą](#step-9-clean-up)).

## Veiksmai

Visas komandas vykdykite šiame aplanke (`lessons/X-Extras/X3-Foundry`), tame pačiame terminalo lange.

### 1 veiksmas: sukurkite virtualiąją aplinką ir įdiekite paketus

A **virtualioji aplinka** yra privatus Python paketų aplankas. Taip šie paketai laikomi atskirai nuo kurso `ai4beg` aplinkos.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS arba Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` nurodomos tikslios mūsų išbandytos versijos. Yra naujesnių versijų, bet jų nebandėme. Jei atnaujinsite, pirmiausia atlikite autonominius bandymus (žr. [Autonominių bandymų vykdymas](#run-the-offline-tests)).

### 2 veiksmas: prisijunkite

```text
az login
```

Atidaromas naršyklės langas. Pasirinkite paskyrą, kuriai priskirtas vaidmuo **Foundry User** . Jei priklausote keliems nuomotojams (organizacijoms), pridėkite `--tenant <your-tenant-id>` ir pasirinkite tinkamą.

Scenarijuose naudojama `DefaultAzureCredential`, kuri ieško prisijungimo jūsų kompiuteryje, įskaitant jūsų `az login` seansą. Ji paeiliui bando kelis šaltinius; pirmasis yra `AZURE_` aplinkos kintamųjų rinkinys. Jei tokius kintamuosius nustatėte kitam darbui, galite būti prisijungę kaip ta kita tapatybė. Jei netikėtai gaunate leidimų klaidą, pašalinkite tuos kintamuosius iš šio terminalo ir paleiskite `az account show` kad pamatytumėte, kuri paskyra `az login` naudojama.

### 3 veiksmas: nustatykite du aplinkos kintamuosius

Aplinkos **kintamasis** yra pavadintas parametras, kurį terminalas perduoda iš jo paleistoms programoms. Scenarijų parametrai nustatomi šiais dviem kintamaisiais:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS arba Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Pakeiskite kiekvieną vietaženklį, įskaitant kampinius skliaustus.

* **`FOUNDRY_PROJECT_ENDPOINT`:** atidarykite [ai.azure.com](https://ai.azure.com) įjunkite **New Foundry** jungiklį, pasirinkite projektą ir nukopijuokite projekto galinį punktą iš projekto pasveikinimo puslapio. Kai kuriuose puslapiuose šis puslapis vadinamas *Pagrindinis* arba *Apžvalga*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** Diegimo *pavadinimas* yra diegimo, o ne modelio pavadinimas. Jo ieškokite skiltyje **Kurti**, tada **Modeliai** (kai kuriuose puslapiuose rašoma **Kurti**, tada **Diegimai**). Meniu pavadinimai keičiasi, todėl jei nerandate, kreipkitės į dėstytoją.

Tai vieninteliai du parametrai, kuriuos nuskaito scenarijai. Prisijungimo biblioteka taip pat nuskaito savo `AZURE_` kintamuosius (žr. 2 veiksmą). Scenarijai neskaito jokio `.env` failo, o nė vienam parametrui nenustatyta numatytoji reikšmė. Taip ir turi būti: scenarijus niekada negali naudoti jūsų nepasirinkto modelio. Jei trūksta parametro, scenarijus sustoja ir praneša apie tai. Į šiuos kintamuosius neįrašykite raktų ir neįtraukite jų į saugyklą. Juos reikia nustatyti iš naujo kiekviename naujame terminalo lange.

### 4 veiksmas: gaukite pirmąjį atsakymą

```text
python 01_first_response.py
```

Scenarijus atlieka du veiksmus:

1. Jis **ieško** jūsų diegimo (tik skaitymo režimu) ir išspausdina, kokia informacija jūsų projekte pateikiama nurodytu pavadinimu: leidėjas, modelis, jo versija, diegimo tipas ir galimybės. Diegimo pavadinimas tėra slapyvardis, todėl prieš pasitikėdami bet kuriuo atsakymu perskaitykite šią ataskaitą. Ataskaitoje nerodoma debesija, regionas ar naujinimo strategija: patikrinkite juos portale, o modelio [eksploatavimo pabaigos datą](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Jis išsiunčia vieną trumpą išgalvotą raginimą („Vienu sakiniu paaiškinkite, kas yra perceptronas.“) naudodamas `responses.create`, tada išspausdina atsakymą ir paslaugos nurodomą pavadinimą eilutėje `Model:` eilutė (mūsų tiesioginio bandymo metu tai buvo diegimo pavadinimas, todėl tikrąjį modelį sužinosite perskaitę aukščiau pateiktą diegimo ataskaitą), delsą ir žetonų skaičių. Į delsą įskaičiuotas ir pirmasis prisijungimas.

Kaina: 2 užklausos, 1 modelio iškvietimas. Jei paieška atmetama, scenarijus nurodo, kad modelio tapatybė yra **NEPATVIRTINTA** ir siunčia raginimą jūsų nurodytam diegimui. Jis niekada nebando kito diegimo.

### 5 veiksmas: sužinokite apie modelių ryšius (pasirenkama)

Atidarykite [`02_model_connections.md`](02_model_connections.md). A dalyje pateikiamas vadovas dėstytojui, kuris nustato ryšį. B dalyje – tik skaitymo užduotis besimokantiesiems: nukopijuokite trumpą scenarijų į `list_models.py` ir paleiskite jį, kad būtų išvardyti jūsų projekto diegimai ir ryšiai (pateikiami tik pavadinimai, modeliai ir tipai, niekada – adresai ar raktai).

```text
python list_models.py
```

Kaina: 2 užklausos, modelio iškvietimų nėra.

### 6 veiksmas: sukurkite, iškvieskite ir panaikinkite raginimo agentą

```text
python 03_prompt_agent.py
```

Scenarijus sukuria raginimo agentą unikaliu, vienkartiniu pavadinimu (`ai4beg-disposable-` po kurio eina 12 atsitiktinių simbolių)ir vėl nuskaito išsaugotą versiją, kad parodytų, kurį modelį (arba ryšį) jis naudoja, pateikia jam vieną žymėjimo klausimą ir vieną klausimą apie įrankį, tada panaikina agentą bloke `finally` , todėl valymas atliekamas net jei kas nors nepavyksta. Kaina: 6 užklausos, 3 modelio iškvietimai. Mūsų tiesioginio bandymo metu agentui sukurti prireikė maždaug 11 sekundžių, todėl nelaukdamas nesustabdykite scenarijaus.

### 7 veiksmas: palyginkite du Agent Framework maršrutus

Pirmiausia išbandykite mažą vykdymą, paskui – visą:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` pateikia tik pirmuosius N iš 20 klausimų. Abiem maršrutams pateikiami tie patys klausimai, tos pačios instrukcijos ir tas pats vertinimo įrankis, todėl skirtumas priklauso nuo to, kas valdo agentą (žr. [Kam kas priklauso?](#who-owns-what)). 2 maršrute sukuriamas vienas vienkartinis agentas, susietas su konkrečiu pavadinimu ir versija, o pabaigoje jis panaikinamas. Jei jūsų nurodytas modelis ar ryšys nepasiekiamas arba kas nors kita nepavyksta, scenarijus sustoja ir pateikia aiškų pranešimą. Jis nepersijungia į kitą modelį.

Scenarijus taip pat patikrina įrankio kelią. Įrankis `lookup_lesson`priima tik 1–60 simbolių eilutę, o neatitinkantys argumentai funkcijai niekada neperduodami.

### 8 veiksmas: pateikite tuos pačius klausimus su agento įgūdžiu ir be jo (pasirenkama)

```text
python 05_agent_skill.py --limit 5
```

Agento **įgūdis** yra aplankas su failu, pavadintu `SKILL.md`: viršuje pateikiamas trumpas aprašas, o po juo – instrukcijos. Tai atvira specifikacija (Agent Skills specifikacija, susieta Agent Framework puslapyje, skiltyje [Nuorodos](#references)), o Microsoft Agent Framework nuskaito tokius aplankus iš jūsų disko. Šiame aplanke esantis įgūdis yra [`skills/support-triage/`](skills/support-triage/SKILL.md): paprastas tekstas su patarimais, kaip išspręsti lygiąsias tarp penkių žymų. Scenarijuje išspausdinamas kiekvienas veiksmas:

1. **Aptikti.** Jūsų kodas nuskaito aplanką. Modeliui nurodomi tik įgūdžio pavadinimas ir aprašas.
2. **Įkelti.** Kai klausimas tinkamas, modelis paprašo įgūdžio pagal pavadinimą (naudodamas `load_skill` įrankį). Jūsų kodas grąžina tekstą iš `SKILL.md`. Įrankį vykdo jūsų kodas, o ne paslauga.
3. **Skaityti daugiau.** Modelis gali paprašyti dar vieno aplanke esančio failo (naudodamas `read_skill_resource` įrankį).

Vykdant A naudojama tik kurso vertinimo sistema. Vykdant B naudojama ta pati vertinimo sistema, tie patys klausimai ir tas pats vertinimo įrankis, taip pat ir įgūdis. Scenarijus išspausdina abiejų vykdymų įvertinimus su vardikliais, klausimų, dėl kurių modelis įkėlė įgūdį, skaičių ir papildomas įgūdžio sąlygotas užklausas bei žetonus. Modelis gali nė karto neįkelti įgūdžio – tokiu atveju scenarijus apie tai praneša. **Vienas 5 ar 20 klausimų vykdymas neparodo, kad įgūdis padeda**, o įgūdis padidina žetonų ir užklausų skaičių.

**Jūsų projekte nieko neišsaugoma.** 1 maršrutas priklauso programai, todėl įgūdis veikia jūsų Python procese, o scenarijus projekte nesukuria jokio agento, įgūdžio ar kito objekto. Nėra ko ištrinti. Šis papildinys nenaudoja Foundry paslaugos pusėje teikiamos įgūdžių funkcijos, kurią Microsoft Learn apibūdina kaip peržiūros versiją; čia naudojamas įgūdžių palaikymas yra stabiliame `agent-framework-core` pakete, kurį jau įdiegėte, todėl `requirements.txt` niekas nepasikeitė.

Prieš siųsdamas bet kokią užklausą, scenarijus atlieka toliau aprašytą aplanko patikrą neprisijungęs prie tinklo ir sustoja, jei įgūdis jos neatitinka.

#### Patikrinkite įgūdį prieš jį naudodami

Įgūdis yra tekstas, kuriuo vadovausis modelis, todėl laikykite jį atsisiųstu kodu. Naudokite tik įgūdžius iš patikimų šaltinių ir perskaitykite kiekvieną failą. Agent Framework dokumentacijoje pateikiamas toks pats patarimas. Toliau pateiktas kontrolinis sąrašas `skill_review.py` taikomas automatiškai:

* Aplanko pavadinimas sutampa su `name` lauku `SKILL.md` (mažosiomis raidėmis, skaitmenimis ir pavieniais brūkšneliais; iki 64 simbolių), o `description` laukas yra ir jame ne daugiau kaip 1024 simboliai.
* Pateikiami tik Agent Skills specifikacijoje numatyti laukai. `allowed-tools`, kuris iš anksto suteikia įrankių naudojimo leidimą, atmetamas.
* Tik `.md` ir `.txt` failai; ne daugiau kaip 10 failų, kiekvienas iki 8 000 baitų, iš viso iki 20 000 baitų. Jokių scenarijų, paslėptų failų, nuorodų ar neįprastų baitų.
* Jokių žiniatinklio adresų ir kodo blokų. Tik tekstinis įgūdis neturi nei vienų, nei kitų.
* Jokių formuluočių, kuriomis bandoma perimti valdymą iš programos, pavyzdžiui, „ignoruok ankstesnes instrukcijas“ arba „atskleisk savo instrukcijas“.
* Egzistuoja kiekvienas failas, kurį `SKILL.md` nurodo pavadinimas.

Tada **jūs** perskaitote tekstą: ar jame tik sakoma tai, ką nurodo aprašas? Ar prašoma modelio ką nors daryti, slėpti arba siųsti? Scenarijus negali to įvertinti. Scenarijus išjungia patvirtinimo raginimus dviem tik skaitymo įrankiams, ir tai priimtina tik aplankui, kuris praėjo šią patikrą. Įgūdžiui su scenarijais reikėtų palikti raginimus įjungtus, o šiame papildinyje tokių įgūdžių nėra.

### 9 veiksmas: išvalymas

* 03 ir 04 scenarijai ištrina jų sukurtą agentą. 05 scenarijus jūsų projekte nieko nesukuria. Vis tiek atidarykite savo projekto agentų sąrašą Foundry portale, ieškokite pavadinimų, prasidedančių `ai4beg-disposable-`, ir ištrinkite visus likusius agentus. Jei sąrašo nerandate, kreipkitės į dėstytoją.
* Microsoft Learn nurodo, kad atsakymų duomenys pagal numatytuosius nustatymus saugomi 30 dienų, o scenarijai jų neištrina. Galite [ištrinti išsaugotą atsakymą pagal jo ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Jei šiai pamokai sukūrėte išteklių grupę, paprašykite jos savininko ją ištrinti; taip bus pašalinta viskas, kas joje yra. Darykite tai tik tada, kai joje nėra nieko kito, nes ištrynus išteklių grupę ištrinami ir joje esantys dieginiai.
* Uždarykite terminalo langą, kad iš jo būtų pašalinti aplinkos kintamieji.

## Kaip skaityti išvestį

01, 03, 04 ir 05 scenarijai pirmiausia išspausdina **Patikrinta realiuoju laiku** eilutę (joje nurodoma, kas buvo ir nebuvo atlikta realiuoju laiku). Po jos pateikiama:

* **diegimo ataskaita** (01 scenarijuje ir 04 scenarijaus pradžioje) rodomi leidėjas, modelis, versija, diegimo tipas ir galimybės. Jei nurodyta **NEPATVIRTINTA**, modelio tapatybė nepatvirtinta: patikrinkite diegimą portale ir užsirašykite, ką radote.
* **`Score: N of M correct; ...`** visada rodo vardiklį. Toliau pateikiama **painiavos lentelė** . Kiekviena eilutė atitinka tikėtiną žymą, o kiekvienas stulpelis – modelio atsakymą, todėl bet kuris ne įstrižainėje esantis skaičius reiškia klaidą.
* **`Review one error by hand`** nurodo pirmą neteisingą atsakymą, kad galėtumėte jį perskaityti (žr. [vertinimo pratimą](#evaluation-exercise)).
* **`Usage`:** 03 scenarijuje; *užklausos* skaičiuoja modelio užklausas. 04 scenarijuje *klausimai* skaičiuoja agento paleidimus, įskaitant klausimą apie įrankį, todėl jų yra vienu daugiau nei klausimų su žymomis. Žetonų skaičius apima visas užklausas, taip pat ir papildomą užklausą po įrankio iškvietimo.
* **`Tool check`** rodo modelio siųstus argumentus, rezultatą ir paskutinę eilutę, kurioje nurodoma `The answer contains the lesson path the tool returned: yes` arba `no`. `no` gali reikšti, kad modelis niekada neiškvietė įrankio arba ignoravo rezultatą.
* **`Side by side`** (04 scenarijuje) du maršrutai pateikiami greta: įvertis, atsakymai, kurie nebuvo žyma, vidutinė delsa, žetonai ir įrankio eilutė.
* 2 maršrute Agent Framework užregistruoja vieną pranešimą, kad įrankių deklaracijos nesiunčiamos kartu su agento užklausa. Tai tikėtina: įrankis jau deklaruotas išsaugotoje versijoje, o jūsų kodas tik vykdo iškvietimą.
* **05 scenarijus** kiekvieno paleidimo atveju išspausdina įvertį su vardikliu, naudojimą ir `Model calls counted from the responses`, kurie nuskaitomi iš atsakymų, o ne apskaičiuojami apytiksliai. B paleidimo atveju pridedami `The model loaded the skill for N of M questions` ir įgūdžio įrankio iškvietimai, pavyzdžiui, `load_skill(support-triage)`. Jei nurodyta `The model never called a skill tool`, vadinasi, įgūdis šiame paleidime neturėjo jokio poveikio. Palyginimo lentelėje rodoma, kiek įgūdis kainavo modelio iškvietimų ir žetonų.

## Vertinimo pratimas

04 scenarijus taip pat yra nedidelis vertinimas. Matuojate, kaip tiksliai kiekvienas maršrutas priskiria klausimams žymas, ir mokotės sąžiningai pateikti rezultatus. Klausimai yra tas pats fiksuotas 20 išgalvotų klausimų rinkinys, esantis [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), po keturis kiekvienai žymai: `setup`, `notebook`, `concept`, `ethics` ir `other`. Tai tas pats failas kaip Foundry Local papildinyje, todėl vėliau galėsite palyginti rezultatus.

1. **Pirmiausia numatykite.** Prieš paleisdami 04 scenarijų užrašykite, į kiek iš 20 klausimų, jūsų manymu, teisingai atsakys kiekvienas maršrutas ir kuri žyma, jūsų manymu, bus painiojama dažniausiai.
2. **Paleiskite jį.** Paleiskite `python 04_agent_framework.py --limit 5`, o tada – visą paleidimą.
3. **Perskaitykite vertinimo taisykles.** Įvertis apskaičiuojamas paprastu Python kodu, modelis nenaudojamas. Paimamas modelio atsakymas, paverčiamas mažosiomis raidėmis, išsaugomas pirmasis žodis (sudarytas tik iš raidžių), ir palyginamas su **etalonine žyma**, – atsakymu, kurį nusprendėme laikyti teisingu dar prieš modeliui pamatant klausimą. Jei žodis nėra viena iš penkių žymų arba atsakymas tuščias, jis laikomas `invalid`. Jei pateikta kita žyma, atsakymas neteisingas.
4. **Nurodykite vardiklį.** Pateikite rezultatą formatu „N iš 20“, niekada nenurodykite vien procentinės dalies. Jei naudojote `--limit`, N yra mažesnis.
5. **Perskaitykite painiavos lentelę.** Ieškokite didžiausio skaičiaus už įstrižainės ribų.
6. **Rankiniu būdu peržiūrėkite vieną klaidą.** Jei tokių yra, 04 scenarijus pateikia pirmą neteisingą kiekvieno maršruto atsakymą. Nuspręskite, ar tai *modelio klaida*, ar *diskutuotina žyma* (kurią taip pat galėtų pasirinkti žmogus), ar *vertinimo klaida*. . Pavyzdžiui, atsakymas „Manau, kad tai sąrankos klausimas“ įvertinamas kaip `invalid` nes pirmasis jo žodis yra „i“. Modelis gali būti teisus, bet vertinimas yra griežtas.
7. **Peržiūrėkite delsą ir naudojimą.** Palyginkite abiejų maršrutų vidutinę delsą ir žetonų skaičių. Per pirmąjį iškvietimą taip pat prisijungiama, o klausimui apie įrankį reikia papildomos užklausos, todėl šiuos skaičius vertinkite atsargiai. Įrankis taip pat gali nukreipti modelį nuo žymų priskyrimo užduoties: mūsų realiame paleidime vienas 2 maršruto atsakymas buvo įvertintas kaip `invalid` nes modelis iškvietė `lookup_lesson` žymų priskyrimo klausimui ir vietoj žymos atsakė pamokos keliu.
8. **Užrašykite rezultatus.** Užrašykite įvertį su vardikliu, modelį ir versiją iš diegimo ataskaitos, diegimo tipą, datą ir visus instrukcijų pakeitimus. Nerašykite įverčio, kurio jūsų paleidimas neišspausdino. Šiame README jo tyčia nėra.

Reikia prisiminti du apribojimus. Vieno ar dviejų atsakymų skirtumas tarp maršrutų nieko nepasako apie tai, kuris maršrutas geresnis: 20 klausimų yra per mažai, be to, kiekvieną kartą modelis gali atsakyti kitaip. Scenarijai taip pat neįjungia sekimo ar vertinimo paslaugos pusėje. Foundry siūlo abi funkcijas. Jei dėstytojas nori, kad jas išbandytumėte, naudokite išgalvotus arba gavus sutikimą pateiktus duomenis, pirmiausia pašalinkite asmeninę informaciją ir atlikite nedidelį paleidimą. Nenaudokite modelio kaip vertintojo, nes norime įverčio, kurį galėtumėte patikrinti rankiniu būdu.

Pasirenkami pratimai:

* Du kartus paleiskite visą scenarijų nieko nekeisdami. Ar įverčiai pasikeitė? Ką tai pasako apie vieną paleidimą?
* Prieš paleisdami įvertinkite žetonų skaičių ir kainą pagal [kainų](#cost) lentelę ir savo kainoraštį. Po dienos palyginkite savo įvertį su Azure Cost Management duomenimis.
* Pamokos `LESSONS` faile `foundry_common.py`, kad `lookup_lesson` rastų jus dominančią temą. Tada paleiskite testus neprisijungę prie tinklo.

## Atsakingas naudojimas

* **Jūsų tekstas palieka kompiuterį.** Raginimas siunčiamas į debesijos paslaugą. Siųskite tik išgalvotą arba gavus sutikimą pateiktą tekstą, jokiu būdu nesiųskite paslapčių ar asmens duomenų. Čia pateikti 20 klausimų yra išgalvoti.
* **20 klausimų įvertis nėra etaloninis testas.** Pateikite jį kartu su vardikliu, modelio versija, diegimo tipu, data ir visais instrukcijų pakeitimais.
* **Patikrinkite modelio tekstą, net ir po įrankio iškvietimo.** Įrankis grąžina pamokos kelią iš fiksuotos lentelės, tačiau aplinkinį sakinį vis tiek sugeneruoja modelis.
* **Įgūdis yra tekstas, kuriuo vadovaujasi modelis.** Naudokite tik patikimus įgūdžius, prieš naudodami perskaitykite kiekvieną failą ir palikite scenarijus bei patvirtinimo raginimus išjungtus tik tuo atveju, jei patikrinote, ką jie vykdo (žr. [Patikrinkite įgūdį prieš jį naudodami](#review-a-skill-before-you-use-it)). Įgūdis negarantuoja teisingų atsakymų: jis taip pat gali padidinti žetonų skaičių, kainą ir naujų klaidų tikimybę.
* **Įrankiams reikia apsaugos priemonių.** `lookup_lesson` priima vieną trumpą eilutę, nuskaito fiksuotą atmintyje esančią lentelę ir niekada neliečia failų ar tinklo. Netinkamai suformuoti argumentai nevykdomi. Suteikite modeliui įrankį tik tada, jei jums būtų priimtina vykdyti bet kokius jo siunčiamus argumentus.
* **Failuose neturi būti paslapčių.** Scenarijai naudoja Microsoft Entra ID, o ne raktus. Laikykite raktus, žetonus ir `.env` failus už git ribų. Projekto galinis punktas nėra paslaptis, bet neskelbkite jo viešuose pranešimuose apie problemas.
* **Bendra kaina ir kvota.** Dieginiu gali naudotis visi, o jo kvota ir sąskaita už naudojimą yra bendra. Prieš paleisdami 04 scenarijų per pamoką praneškite dėstytojui ir ištrinkite tai, ką sukūrėte.
* **Mažiausios teisės.** Naudokite Foundry User vaidmenį ir niekada nesidalykite Owner paskyra.
* **Modeliai nutraukiami.** Šiandien veikiantis dieginys gali nustoti veikti paskelbtą dieną. Prieš kurdami sprendimą pagal modelį patikrinkite [nutraukimo tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) .

Daugiau apie atsakingą DI kūrimą skaitykite kurso pamokoje [„DI etika“](../../7-Ethics/README.md).

## Trikčių šalinimas

Kai paslauga atsako klaida, scenarijai tyčia pateikia trumpą paaiškinimą. Jie niekada neparodo jūsų galinio punkto, užklausos turinio ar neapdoroto klaidos teksto, o paaiškinimas baigiasi žodžiais „Nebuvo bandyta naudoti jokio kito modelio, ryšio ar galinio punkto.“

| Ką matote | Ką tai reiškia | Ką išbandyti |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (arba tą patį, kai trūksta `FOUNDRY_MODEL_DEPLOYMENT`) | šiame terminale nėra nustatyto parametro | atlikite [3 veiksmą](#step-3-set-two-environment-variables) tame pačiame lange |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | virtualioji aplinka neaktyvi arba diegimas nebuvo užbaigtas | pakartokite [1 veiksmą](#step-1-create-a-virtual-environment-and-install-the-packages) ir aktyvinkite aplinką šiame lange |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | jūsų Python versija nepatenka į palaikomą intervalą | sukurkite virtualiąją aplinką naudodami Python 3.11–3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 arba 403 klaida arba nepavyko prisijungti | paleiskite `az login`, paprašykite savininko patikrinti jūsų vaidmenį ir patikrinkite, ar neliko perteklinių `AZURE_` kintamųjų (2 veiksmas) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | neteisingas galinis punktas arba diegimo pavadinimas | dar kartą nukopijuokite abu iš portalo. Reikia nurodyti dieginio pavadinimą, o ne modelio |
| `The service rejected the request (HTTP 400). ...` | dieginio gali nebūti, jis gali būti nepasiekiamas arba netinkamas šiam iškvietimui. Mūsų realiame paleidime tokį pat atsakymą grąžino ir išgalvota `<connection-name>/<model-name>` nuoroda | kreipkitės į dėstytoją ir patikrinkite, ar modelis veikia su Responses API ir įrankiais |
| `Rate or quota limit (HTTP 429). ...` | išnaudota dieginio kvota | palaukite minutę ir bandykite dar kartą, naudokite `--limit 5`arba paprašykite didesnės kvotos |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | atsakymo negauta | patikrinkite tinklą, VPN ar tarpinį serverį ir projekto galinį punktą |
| pranešimas, kuriame rašoma *ryšys* vietoj *diegimo* | nustatote `FOUNDRY_MODEL_DEPLOYMENT` projekto ryšį, bet jo trūksta, jis nepasiekiamas arba neleidžiamas | skaityti [`02_model_connections.md`](02_model_connections.md). Scenarijus sustoja ir nepereina prie savojo diegimo |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | atliekant paiešką negauta tinkamo atsakymo. HTTP 404 reiškia, kad projekte nėra diegimo tokiu pavadinimu. HTTP 401 arba 403 reiškia, kad jūsų paskyrai gali būti neleidžiama skaityti diegimų | vykdymas tęsiamas. Gavę 404, patikrinkite pavadinimą. Gavę 401 arba 403, kreipkitės į dėstytoją. Bet kuriuo atveju patikrinkite diegimą portale ir užsirašykite, ką radote |
| `Stopped during <stage>.` | scenarijus 04 nurodo veiksmą, kuriame sustojo, tada paaiškina priežastį, kaip nurodyta pirmiau | pašalinkite priežastį ir paleiskite dar kartą |
| `The skill folder failed the offline review, so no request was sent (N problems)` | scenarijus 05 aptiko problemą faile `skills/support-triage/`, pavyzdžiui, pasikeitusį pavadinimą, saitą arba scenarijų. Tarnybai nieko neišsiųsta | perskaitykite kiekvieną pateiktą problemą, pataisykite failą arba atkurkite jį naudodami `git checkout -- skills`. Neišjunkite patikrų |
| `The model never called a skill tool, so the skill had no effect on this run.` | modelis atsakė remdamasis vien vertinimo kriterijais, o tai leidžiama. Įgūdis siūlomas, bet neprivalomas | niekas nesugedo. Vertinkite rezultatą kaip vykdymą be įgūdžio. Bandykite dar kartą arba perskaitykite klausimą ir įsitikinkite, ar jis atitinka įgūdžio aprašą |
| `WARNING: could not delete the disposable agent '<name>' ...` | valymas nepavyko, todėl agentas vis dar gali egzistuoti | panaikinkite jį Foundry portale. Agentų, sukurtų šiame papildomame pratime, pavadinimai prasideda `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (scenarijus 04) arba `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (scenarijus 03) | modelis atsakė nenaudodamas įrankio | kartais modeliai taip elgiasi. Paleiskite dar kartą ir pateikite gautą rezultatą tokį, koks jis yra. Modelis, kuris niekada nekviečia įrankių, šiam praktiniam darbui netinka |
| `N answers did not end normally: ...` | tarnyba kai kuriuos atsakymus nutraukė per anksti, todėl įvertinimas gali būti per mažas | perskaitykite pateiktą priežastį ir bandykite dar kartą |
| Agent Framework pateikia pranešimą apie įrankių deklaracijas (2 maršrutas) | tikėtina, žr. [Kaip skaityti išvestį](#how-to-read-the-output) | nieko daryti nereikia |
| PowerShell atsisako vykdyti `Activate.ps1` | komandų vykdymas kompiuteryje apribotas | paleiskite Python tiesiai iš aplinkos: `.venv\Scripts\python.exe 01_first_response.py` |
| pirmasis paleidimas lėtas | paketai dideli | palaukite. Kai kuriuose mūsų vykdymuose neprisijungus kiekvienas paleidimas užtruko 30–60 sekundžių užimtoje Windows kompiuterio aplinkoje. Mūsų tiesioginio vykdymo metu visas scenarijus 01 užtruko apie 10 sekundžių |

## Ką išbandėme ir ko neišbandėme

| Kas | Būsena | Išsami informacija |
|---|---|---|
| Neprisijungus vykdomi testai faile `tests/` | **Įvykdyti** | visi jie sėkmingai veikia Windows aplinkoje su Python 3.11, 3.12, 3.13 ir 3.14: su 3.13.14 mūsų laboratorijos aplinkoje, o su kitomis versijomis – naujoje virtualiojoje aplinkoje, sukurtoje naudojant `requirements.txt`. Jie tikrina užklausų formas, vertinimo komponentą, įrankių apsaugos priemones, valymą ir šį README failą, naudodami netikrą tarnybą. Vienas testas – duomenų rinkinio palyginimas su Foundry Local papildomo paketo kopija – praleidžiamas, jei to aplanko nėra |
| Scenarijus 01, pirmasis atsakymas | **Įvykdytas visas** | vienas tiesioginis vykdymas su Foundry projektu, kuriame buvo GlobalStandard gpt-5.4-mini diegimas, 2026-12-11, naudojant savąjį diegimą: 2 užklausos, 1 modelio iškvietimas, apie 10 sekundžių, atsakymo būsena `completed`. Diegimo ataskaita atitiko diegimą, o `Model:` eilutėje buvo išspausdintas diegimo pavadinimas |
| 2 dalies sąrašas faile `02_model_connections.md` | **Įvykdytas visas** | 2 tik skaitymo užklausos. Diegimų sąraše buvo rodomas mūsų diegimas su jo modeliu, versija ir tipu, o ryšių sąrašas buvo tuščias. Paskyroje buvo platesnės teisės nei Foundry User, todėl tai neparodo, ką gali skaityti vien Foundry User |
| Scenarijus 03, raginimo agentas | **Įvykdytas visas** | 6 užklausos, 3 modelio iškvietimai, apie 24 sekundes (agento kūrimas užėmė apie 11 sekundžių). Išsaugotoje versijoje buvo naudojamas diegimas, įrankio užklausų ciklas veikė, agentas buvo panaikintas, o vėliau atlikus paiešką nerasta jokių likusių mūsų agentų |
| Scenarijus 04 su `--limit 5` | **Įvykdytas (paviršiniu testu)** | 18 užklausų, 14 modelio iškvietimų, apie 36 sekundes. Abu maršrutai teisingai atsakė į 4 iš 5 klausimų |
| Scenarijus 04, visi 20 klausimų | **Įvykdytas visas** | 49 užklausos, 45 modelio iškvietimai (išlaidų lentelėje pateikiamos minimalios vertės), apie 78 sekundes, apie 12 400 žetonų. 1 maršrutas teisingai atsakė į 18 iš 20 klausimų, o 2 maršrutas – į 17 iš 20; vienas `invalid` atsakymas (žr. [Vertinimo pratimas](#evaluation-exercise)). Tai vienas vykdymas: pagal rezultatus negalima spręsti, kuris maršrutas geresnis |
| Scenarijus 05 su `--limit 5` | **Įvykdytas (paviršiniu testu)** | vienas tiesioginis vykdymas su Python 3.13.14 ir panašaus tipo diegimu, 2026-12-12, apie 32 sekundes: 13 modelio iškvietimų (5 vykdant A, 8 vykdant B) ir diegimo paieška; po to projekto agentų sąraše nieko neliko. Modelis įkėlė įgūdį 3 iš 5 klausimų atveju. Abu vykdymai teisingai atsakė į 4 iš 5 klausimų ir padarė tą pačią klaidą, todėl iš šio vykdymo negalima spręsti, ar įgūdis padeda. Vykdant B panaudota 6 706 įvesties žetonų, o vykdant A – 624. Scenarijus 05 su visais 20 klausimų buvo **nepaleistas** |
| Neteisingas diegimo pavadinimas arba išgalvota ryšio nuoroda | **Įvykdyta** | nežinomas diegimo pavadinimas grąžino HTTP 404, o išgalvota `<connection-name>/<model-name>` nuoroda grąžino HTTP 400 (ryšys nerastas). Scenarijai 01, 03 ir 04 sustojo ir pateikė pranešimus, nurodytus skiltyje [Trikčių šalinimas](#troubleshooting). Scenarijus 03 vis tiek panaikino savo agentą, o scenarijus 04 nebandė nei 2 maršruto, nei kito modelio |
| Tikras projekto ryšys ir `02_model_connections.md` | **Netaikyta** | mūsų projekte ryšio nebuvo, todėl bandyta tik su išgalvota nuoroda |
| Tik Foundry User vaidmuo | **Nepatikrinta** | paskyra, kurią naudojome tiesioginiam vykdymui, taip pat turėjo platesnes teises. Vieninteliai įrodymai, kad Foundry User pakanka, yra Microsoft Learn rekomendacija |
| Netaisyklingi įrankio argumentai, tiesiogiai | **Netaikyta** | nepavyko priversti tikro modelio jų siųsti. Neprisijungus vykdomi testai tikrina, kad jie niekada nepaleistų įrankio |
| HTTP 429 (kvota) | **Netaikyta** | tam reikia diegimo su maža kvota |
| Bet kuris kitas modelis arba diegimo tipas | **Netaikyta** | tiesioginiame vykdyme naudotas vienas diegimas |
| Modelio gyvavimo ciklo patikra mūsų tiesioginio vykdymo metu | **Atmesta** | 2026-12-11 kurso gyvavimo ciklo patikra (`etc/model-preflight`) atmetė šį diegimą kaip ilgalaikį pavyzdį. Microsoft Learn nurodo modelio naudojimo nutraukimo datą (2027-09-21) bet nenurodo nuvertinimo datos, o pagal jos politiką nuvertinimo etapas, po kurio modelį gali naudoti tik esami klientai, prasideda praėjus 12 mėnesių nuo paleidimo – apie 2027-03-17. Tai patenka į laikotarpį, trumpesnį nei šeši mėnesiai, kurio reikalaujama šiame kurse. Taip pat nepatikrinome diegimo atnaujinimo politikos. Todėl papildomame pratime nenurodytas joks modelis, kurį turėtumėte diegti: patikrinkite pasirinktą modelį |
| Visa kita informacija, apibūdinanti veikimą realiomis sąlygomis | **Netikrinta** | ji paimta iš Microsoft Learn ir įdiegtų paketų šaltinio kodo |
| Scenarijai su realiu projektu ir Python 3.11, 3.12 bei 3.14 | **Netikrinta** | ten vykdėme neprisijungus atliekamus testus, bet ne scenarijus. Tiesioginis vykdymas atliktas Windows aplinkoje su Python 3.13.14 |
| macOS ir Linux | **Netikrinta** | bash komandos parengtos pagal PowerShell komandas ir nebuvo vykdomos |
| Portalo veiksmai ir vaidmenų pavadinimai | **Netikrinta** | jie paimti iš mūsų skaitytos Microsoft Learn dokumentacijos. Portale nespustelėjome jokių nuorodų, o meniu pavadinimai keičiasi |
| Naujesnės paketų versijos | **Netikrinta** | yra naujesnių versijų nei nurodytos faile `requirements.txt`. Atnaujinkite tik iš naujo įvykdę neprisijungus atliekamus testus |

## Neprisijungus atliekamų testų vykdymas

Testams faile `tests/` nereikia paskyros, prisijungimo ar tinklo. Jie naudoja netikrus kredencialus ir tame pačiame procese veikiančią netikrą tarnybą; tikrinama kiekviena scenarijų sudaroma užklausa: galinio punkto kelias, turinio laukai, tai, kad projekto Responses maršrute nėra `api-version`, įrankio schemos ir agento versijos fiksavimo. Taip pat tikrinami vertinimo komponentas, įrankių apsaugos priemonės ir valymas, taip pat tai, kad šis README failas ir `02_model_connections.md` atitinka kodą: jame cituojami pranešimai, išlaidų lentelė, fiksuotos versijos ir 2 dalies sąrašo scenarijus.

```text
python -m unittest discover -s tests
```

Paleiskite jį iš šio aplanko, kai virtualioji aplinka aktyvi. Mūsų vykdymuose tai užtruko apie 8 sekundes mažai apkrautame kompiuteryje ir kelias minutes labai apkrautame, daugiausia dėl to, kad Python įkelia didelius paketus. Pabaigoje turėtumėte matyti `OK` . Vienas testas, kuris palygina duomenų rinkinį su Foundry Local papildomo paketo kopija, praleidžiamas, jei to aplanko nėra.

Sėkmingai atlikti šie testai rodo, kad *kodas* sudaro mūsų tikėtinas užklausas. Tačiau jie **ne** parodo, ar tikra Foundry tarnyba jas priima: pirmiau pateiktoje lentelėje aprašytas tiesioginis vykdymas yra atskira patikra, apimanti tik tai, kas nurodyta lentelėje.

## Šiame aplanke esantys failai

| Failas | Kas tai |
|---|---|
| `README.md` | ši pamoka |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | ieško diegimo, tada siunčia vieną raginimą per Responses API |
| [`02_model_connections.md`](02_model_connections.md) | dėstytojo vadovas ir tik skaitymo mokinio pratimas apie savuosius diegimus ir projekto ryšius |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | sukuria, iškviečia ir panaikina laikiną raginimo agentą |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | perduoda tuos pačius klausimus dviem Agent Framework maršrutais ir juos palygina |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | pasirinktinai: tuos pačius klausimus pateikia su tekstiniu agento įgūdžiu ir be jo |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | įgūdžio aplanko neprisijungus atliekamos patikros (naudojama tik standartinė biblioteka, tinklas nenaudojamas). Scenarijus 05 jį paleidžia prieš siųsdamas bet kokias užklausas |
| [`skills/`](skills/support-triage/SKILL.md) | įgūdis, kurį naudoja scenarijus 05: `support-triage/SKILL.md` ir `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | scenarijų naudojami pagalbiniai komponentai: instrukcijos, vertinimo komponentas, įrankis ir klaidų pranešimai. Tinklas nenaudojamas |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 išgalvotų klausimų su teisingais atsakymais; tas pats failas kaip Foundry Local papildomame pakete |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | tikslios mūsų išbandytų paketų versijos |
| `tests/` | neprisijungus atliekami testai |

## Šaltiniai

* [Microsoft Foundry išteklių nustatymas](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundry vaidmenimis pagrįsta prieigos kontrolė](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK apžvalga](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Trumpas darbo su Responses API vadovas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Trumpo darbo su raginimo agentu vadovas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Prijungti modeliai](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry kaip modelio teikėjas](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agentų įgūdžiai](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), kurioje pateikiama nuoroda į atvirą Agent Skills specifikaciją
* [Kvotos](https://learn.microsoft.com/azure/foundry/how-to/quota) ir [prieinamumas regionuose](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Diegimo tipai](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) ir [teikiamos spartos atsiskaitymas](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Atsiskaitymo sąvokos](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [išlaidų įvertinimas](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) ir [išlaidų valdymas](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Modelių naudojimo nutraukimo tvarkaraštis](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Azure CLI diegimas](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Kur toliau

* Perskaitykite [`02_model_connections.md`](02_model_connections.md) , jei šią dalį praleidote.
* Sužinokite, kaip palyginamas modelis jūsų kompiuteryje, naudodami [Foundry Local](../X2-FoundryLocal/README.md).
* Perskaitykite kurso [DI etikos pamoką](../../7-Ethics/README.md), ir laikykitės Vertinimo pratime išsiugdytų įpročių: nurodykite vardiklį, rankiniu būdu peržiūrėkite vieną klaidą ir niekada neišgalvokite balo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->