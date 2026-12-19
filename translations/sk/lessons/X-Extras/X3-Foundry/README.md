# Používanie Microsoft Foundry v cloude (Voliteľný doplnok)

> **Overené naživo v projekte Foundry s nasadením GlobalStandard gpt-5.4-mini, 11. 12. 2026**, iba s natívnym nasadením. **Neoverené naživo:** pripojenia k projektom, iné modely, rola Foundry User ako jediná rola, limity HTTP 429, nesprávne naformátované argumenty nástrojov a akýkoľvek systém okrem Windows s Pythonom 3.13 (pozrite [Čo sme testovali a čo nie](#what-we-tested-and-what-we-did-not)).
>
> **Tento doplnok vyžaduje predplatné Azure a môže byť spoplatnený** (pozrite [Náklady](#cost)). Ak nemáte predplatné, začnite s [Foundry Local](../X2-FoundryLocal/README.md), ktorý spúšťa model vo vašom počítači bez konta.

Vitajte! Vo väčšine kurzu sa váš kód spúšťa vo vašom počítači. Tento voliteľný doplnok ukazuje, čo sa zmení, keď model beží v **cloude**, v rámci **projektu Microsoft Foundry** , ktorý vlastníte vy alebo váš vyučujúci. Pošlete prvú požiadavku, zistíte, ako sa modely pripájajú k projektu, vytvoríte a zavoláte malého **agenta s promptom**, a potom spustíte tých istých 20 otázok na označovanie dvoma spôsobmi pomocou **Microsoft Agent Framework**, , aby ste mohli tieto spôsoby porovnať podľa jednej pevnej hodnotiacej rubriky.

Žiadna z ostatných lekcií od tejto nezávisí, takže ju môžete teraz preskočiť a vrátiť sa k nej, kedykoľvek budete chcieť.

| Časť | Súbor | Čo urobíte |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Zistite, ktorý model je za názvom vášho nasadenia, a potom odošlite krátky vymyslený prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Naučte sa dva spôsoby, ako sa model pripája k projektu, a zistite, čo obsahuje váš projekt (iba na čítanie) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Vytvorte agenta s promptom a verziou pod dočasným názvom, zavolajte ho a odstráňte |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Spustite rovnaké otázky a použite rovnakú rubriku v dvoch spôsoboch práce s Agent Framework a porovnajte ich |
| 5 (voliteľné) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Spustite rovnaké otázky s malou textovou **zručnosťou agenta**, a zistite, kedy ju model načíta |

## Čo sa naučíte

* Čo je projekt Foundry, koncový bod projektu a nasadenie modelu
* Ako sa prihlásiť pomocou Microsoft Entra ID namiesto kľúča API a akú rolu potrebujete
* Ako odoslať požiadavku do Responses API pomocou súpravy SDK Azure AI Projects a ako overiť, ktorý model sa v skutočnosti skrýva za názvom nasadenia
* Rozdiel medzi natívnym nasadením a pripojením projektu k modelu v inom prostriedku
* Ako vytvoriť, zavolať a odstrániť agenta s promptom a verziou
* Ako sa agent vlastnený aplikáciou líši od agenta spravovaného službou pri rovnakej úlohe a rovnakej rubrike
* Ako hodnotiť odpovede pomocou pevnej rubriky, uviesť menovateľ a ručne skontrolovať jednu chybu
* Čo je zručnosť agenta, ako sa krok za krokom dostane k modelu a ako ju skontrolovať, kým jej začnete dôverovať (voliteľná časť 5)
* Koľko môže stáť prvá požiadavka, spustenie agenta a celá lekcia, ešte predtým, ako ich spustíte

## Čo je Microsoft Foundry?

**Microsoft Foundry** je cloudová platforma spoločnosti Microsoft na vytváranie aplikácií a agentov umelej inteligencie. Prácu organizujete v **projekte**. Projekt obsahuje vaše **nasadenia modelov**, agentov a pripojenia k ďalším prostriedkom a má jednu webovú adresu, **koncový bod projektu**. Váš kód sa prihlasuje pomocou **Microsoft Entra ID**, , prihlasovacej služby, ktorá chráni vaše konto Azure. Služba určuje, čo smie vaše konto robiť, prostredníctvom **roly**.

Niekoľko výrazov, ktoré sa používajú v tomto doplnku:

| Výraz | Čo tu znamená |
|---|---|
| Projekt Foundry | pracovný priestor v predplatnom Azure, ktorý obsahuje vaše nasadenia, agentov a pripojenia |
| koncový bod projektu | webová adresa vášho projektu v tvare `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Nie je tajná, ale nezverejňujte ju |
| nasadenie modelu | pomenovaná kópia modelu, ktorú môže váš projekt zavolať. Jej názov vyberá osoba, ktorá ju vytvorí, takže názov nasadenia je prezývka, nie dôkaz toho, o aký model ide |
| Responses API | formát požiadavky, ktorý skripty používajú na odoslanie promptu a získanie odpovede. Na koncovom bode projektu je kompatibilný s OpenAI Responses API |
| Microsoft Entra ID | prihlasovacia služba spoločnosti Microsoft. Prihlásite sa raz pomocou `az login`a skripty toto prihlásenie znova použijú. Kľúč API sa nepoužíva |
| rola | súbor povolení v Azure. Rola s najnižšími oprávneniami pre tento doplnok je **Foundry User** (pozrite [Potrebná rola](#the-role-you-need-foundry-user)) |
| token | malý kúsok textu, približne krátke slovo alebo časť slova. Modely čítajú a vytvárajú tokeny a služba zvyčajne účtuje poplatky za token |
| agent s promptom | model, pokyny a voliteľné nástroje uložené vo vašom projekte pod názvom a číslom verzie |
| nástroj | bežná funkcia, ktorú model môže *požiadať* váš kód spustiť. V tomto prípade ide o vyhľadávanie v lekciách kurzu iba na čítanie |
| Microsoft Agent Framework | knižnica s otvoreným zdrojovým kódom od spoločnosti Microsoft na vytváranie agentov v Pythone a .NET. Tento doplnok používa jej balík pre Python |

Názov Foundry sa postupne menil. Na starších stránkach a snímkach obrazovky môže byť uvedené *Azure AI Foundry* alebo *Azure AI Studio*, a premenovali sa aj názvy rolí. Portál Foundry obsahuje prepínač **New Foundry** . Uistite sa, že je zapnutý, pretože nasledujúce kroky sa týkajú nového portálu.

## Foundry Local alebo hostovaný projekt Foundry?

Oba spôsoby používajú slovo *Foundry*, , ale ide o dve rôzne veci. Foundry Local spúšťa model vo vašom počítači. Hostovaný projekt Foundry ho spúšťa v cloude.

| | Foundry Local ([druhý doplnok](../X2-FoundryLocal/README.md)) | Hostovaný projekt Foundry (tento doplnok) |
|---|---|---|
| Kde model beží | vo vašom počítači | v cloude, v oblasti Azure, kde je nasadený |
| Čo potrebujete | žiadne konto, kľúč ani platbu | predplatné Azure, projekt Foundry, nasadenie modelu a rolu |
| Náklady | za službu žiadne. Využíva procesor a disk vášho počítača | zvyčajne sa účtuje podľa počtu tokenov, takže každé spustenie niečo stojí |
| Prihlásenie | žiadne | Microsoft Entra ID (`az login`) |
| Ktorý model | ten, ktorý si vyberiete a stiahnete | ten, ktorý sa skrýva za názvom vášho nasadenia. Názov nepreukazuje totožnosť, preto ho skript 01 načíta a zobrazí |
| Kam smeruje váš text | prompty a odpovede sa spracúvajú vo vašom počítači | vaše prompty sa odosielajú službe. Používajte iba vymyslené údaje alebo údaje, na ktorých použitie máte súhlas |
| Kto zabezpečuje dostupnosť modelu | vy, ako súbor na svojom disku | služba a vlastník nasadenia. Modely sa vyraďujú podľa zverejneného harmonogramu |
| Čo sa môže pokaziť | veľké sťahovanie, pomalý počítač | problémy s prihlásením alebo rolou, limity kvót (HTTP 429), chýbajúce alebo vyradené nasadenie, neočakávaný účet |
| Vhodné na | učenie bez konta | spoločný triedny projekt, agentov, ktorých za vás ukladá služba, a precvičovanie návykov potrebných v skutočných projektoch |

Ak je to pre vás všetko nové, najprv si prejdite doplnok [Foundry Local](../X2-FoundryLocal/README.md) . Je to prvý krok: nevyžaduje predplatné a naučí vás princípy hodnotenia, ktoré sa používajú aj v tomto doplnku.

Hostovaný model možno zavolať aj priamo cez adresu prostriedku Azure, v ktorom sa nachádza, bez použitia projektu. Tento spôsob nemá agentov, hodnotenia ani nástroje platformy Foundry, preto sa v tomto doplnku nepoužíva a netestovali sme ho.

## Kto čo vlastní?

Skript 01 predstavuje najjednoduchší prípad: váš kód odošle prompt priamo do nasadenia v projekte a neuloží sa nič okrem odpovede (pozrite [Náklady](#cost)). Skripty 03 a 04 pridávajú *agentov*, a slovo *agent* môže označovať dve rôzne veci. Pred spustením skriptu 04 si prečítajte túto tabuľku:

| | Spôsob 1: agent vlastnený aplikáciou (`Agent` + `FoundryChatClient`) | Spôsob 2: agent spravovaný službou (`FoundryAgent`) |
|---|---|---|
| Čo to je | je to `Agent` objekt, ktorý sa nachádza v procese Pythonu a volá vaše nasadenie | klient agenta uloženého vo vašom projekte, priradeného k názvu a číslu verzie |
| Kto vlastní pokyny a rubriku | váš skript | uložená verzia agenta (skript 04 vytvára dočasného agenta z rovnakého textu) |
| Kto deklaruje nástroj | váš skript | uložená verzia agenta |
| Kto spúšťa funkciu | váš skript | váš skript. Služba nikdy nespúšťa `lookup_lesson`; požiada váš kód, aby ju spustil |
| Ktorý model | nasadenie pomenované v `FOUNDRY_MODEL_DEPLOYMENT` | model (alebo pripojenie) uložené vo verzii agenta. Agent Framework pre tento spôsob neprijíma nastavenie modelu |
| Čo sa ukladá vo vašom projekte | odpovede, ktoré sa predvolene uchovávajú 30 dní | agent a jeho verzie, ako aj odpovede |
| Čo musíte odstrániť | nič, čo ste vytvorili ručne | dočasného agenta. Skripty ho odstránia v bloku `finally` finally |
| Za čo platíte | tokeny modelu | tokeny modelu (spustenie agenta sa účtuje podľa volaní modelu a prípadných nástrojov; tento doplnok nepoužíva nástroje na strane služby) |

* **Každá otázka sa začína odznova** v oboch spôsoboch. V rámci jednej otázky následná požiadavka po zavolaní nástroja odkazuje na predchádzajúcu odpoveď pomocou jej ID: oba spôsoby posielajú `previous_response_id` pre túto následnú požiadavku. Naše živé testovanie potvrdilo, že skutočná služba prijíma toto pokračovanie v skripte 03 aj v oboch spôsoboch v skripte 04.
* Agent `Agent` vo vašom procese Pythonu je **nie** agent hostovaný v Foundry. Nasadenie hostovaného agenta a vytváranie systémov zložených z viacerých agentov presahujú rozsah tohto doplnku.
* Skripty nepoužívajú staršie rozhranie Assistants API (vlákna a spustenia) ani funkcie dostupné iba vo verzii Preview.

## Skôr než začnete

V rámci kurzu zvyčajne projekt, nasadenie a rolu pripraví váš vyučujúci. Ak pracujete samostatne, návod spoločnosti Microsoft [na rýchle nastavenie prostriedkov Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) vám ukáže, ako na to.

| Čo potrebujete | Podrobnosti |
|---|---|
| Predplatné Azure | vaše vlastné, školské alebo predplatné vášho vyučujúceho. Tento doplnok môže byť spoplatnený, preto si najprv prečítajte [Náklady](#cost) najprv |
| Projekt Foundry | vytvorený na portáli Foundry na adrese [ai.azure.com](https://ai.azure.com) so zapnutým prepínačom **New Foundry** . Potrebujete koncový bod projektu |
| Nasadenie modelu v tomto projekte | nasadenie modelu, ktorý podporuje Responses API a volanie nástrojov, v oblasti, kde máte kvótu. Tento doplnok neodporúča konkrétny model: spýtajte sa vyučujúceho, ktoré nasadenie máte použiť. Malo by zostať dostupné aspoň šesť mesiacov po skončení kurzu, preto si overte dátum jeho vyradenia |
| Prihlásenie pomocou Microsoft Entra | Azure CLI, prihlásené pomocou `az login` ([nainštalujte ho](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Rola | **Foundry User** vo vašom projekte alebo jeho prostriedku Foundry (pozrite nižšie) |
| Python | verzie 3.11 až 3.14. Mimo tohto rozsahu skripty skončia so správou. Pri našom živom testovaní sme použili Python 3.13.14 v systéme Windows. Naše offline testy prešli v systéme Windows s Pythonom 3.11, 3.12, 3.13 a 3.14 |
| Miesto na disku | približne 110 MB pre balíky Pythonu |
| Čas | raz zmerané v systéme Windows, preto nejde o záruku: skript 01 trval približne 10 sekúnd a skript 03 približne 24 (z nich vytvorenie agenta trvalo približne 11), skript 04 s `--limit 5` približne 36 a celý skript 04 približne 78. Prihlasovanie môže pridať asi sekundu, kým sa prihlasovacia knižnica pokúsi použiť iné zdroje poverení a napokon použije vašu `az login` reláciu. Prvé spustenie každého skriptu môže trvať dlhšie, pretože Python načítava veľké balíky (v niektorých našich offline testoch na vyťaženom počítači so systémom Windows to trvalo 30 až 60 sekúnd) |

Ak ste si ešte nenastavili Python pre kurz, začnite s návodom [Ako spustiť kód](../../0-course-setup/how-to-run.md).

### Potrebná rola: Foundry User

**Foundry User** je rola s najnižšími oprávneniami, ktorú Microsoft Learn odporúča ľuďom, ktorí vytvárajú a testujú agentov a používajú nasadené modely. Požiadajte o ňu, nie o rolu Owner ani Contributor. **Neoverili sme, či rola Foundry User postačuje (NEOVERENÉ):** konto, ktoré sme použili pri živom testovaní, malo aj širšie roly, takže test neukazuje, čo možno robiť iba s rolou Foundry User.

* **Názov:** Foundry User sa nazývala **Azure AI User** až do premenovania rolí Foundry spoločnosťou Microsoft. Oprávnenia sa nezmenili. Na starších stránkach a na niektorých miestach portálu sa počas postupného zavádzania zmeny môže stále zobrazovať starý názov.
* **Rozsah:** stránka rolí spoločnosti Microsoft uvádza, že ju treba priradiť k **prostriedku Foundry**, a prehľad súpravy SDK uvádza, že k **projektu Foundry**. Požiadajte o ňu pre projekt, a ak prihlásenie alebo volania stále zlyhávajú, požiadajte o ňu pre prostriedok. Neoverili sme, ktorý rozsah postačuje pre každé volanie v tomto doplnku.
* **Čo nedokáže:** vytvárať projekty ani účty, spravovať nasadenia modelov ani publikovať agentov. Tento doplnok nič z toho nepotrebuje.
* **Vyhľadávania iba na čítanie:** skripty 01 a 04 načítavajú podrobnosti o vašom nasadení a časť 2 uvádza nasadenia a pripojenia. Tieto vyhľadávania fungovali pri našom živom spustení, ale účet mal širšie roly, takže sme neoverili, či samotná rola Foundry User umožňuje ich čítanie. Ak sa vyhľadávanie zamietne, skript oznámi, že identita modelu je `UNVERIFIED` a pokračuje s nasadením, ktoré ste zadali. Nikdy neprepne na iné.
* **Kto ju udeľuje:** vlastník projektu alebo prostriedku. Na portáli Foundry vlastník otvorí **Spravovať**, potom **Podrobnosti o projekte**, potom **Používatelia**, potom **Pridať používateľa**.
* **V skriptoch:** Microsoft Learn odporúča počas zavádzania premenovania používať ID definície roly namiesto jej názvu. Tento doplnok nepriraďuje žiadne roly v kóde, takže nepotrebuje ani jedno.

Skripty nikdy nepoužívajú kľúč API. Kľúče obchádzajú kontroly rolí, preto používame iba Microsoft Entra ID. Stránka [rolí](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) obsahuje podrobnosti.

### Oblasť a kvóta

Nasadenie sa nachádza v jednej oblasti Azure a nie každý model je dostupný v každej oblasti. Každé nasadenie čerpá z **kvóty**: limitu nastaveného pre každé predplatné, oblasť a model a meraného v tokenoch za minútu. Ak jedno nasadenie zdieľa veľa účastníkov kurzu alebo spustíte skript 04 niekoľkokrát za sebou, služba môže odpovedať chybou **HTTP 429** (priveľa požiadaviek). Skript potom vypíše „Obmedzenie rýchlosti alebo kvóty (HTTP 429)“. Počkajte minútu a spustite ho znova alebo požiadajte svojho lektora o vyššiu kvótu. Na menšie spustenie použite `python 04_agent_framework.py --limit 5`. Zobrazenie kvóty môže vyžadovať inú rolu, preto sa obráťte na svojho lektora.

Ďalšie informácie nájdete na stránkach spoločnosti Microsoft o [kvótach](https://learn.microsoft.com/azure/foundry/how-to/quota) a [dostupnosti v jednotlivých oblastiach](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Náklady

> **Spustenie týchto skriptov nie je zadarmo.** Počet požiadaviek a tokenov sme zmerali raz pri živom spustení, ale neuvádzame ceny a nevieme povedať, koľko to stálo. Pomocou tejto časti si náklady odhadnite ešte pred spustením.

* Štandardné typy nasadenia sa účtujú **za token**: za tokeny vo vašej výzve aj za tokeny v odpovedi. Typ nasadenia *so zaručenou kapacitou* sa účtuje za rezervovanú kapacitu po hodinách bez ohľadu na to, či spracúva požiadavky. Skript 01 vypíše typ vášho nasadenia.
* Spustenie agenta sa účtuje podľa jeho volaní modelu a tiež podľa všetkých nástrojov spúšťaných službou. Tento doplnok nepoužíva žiadny nástroj na strane služby.
* Ceny neuvádzame, pretože závisia od modelu, oblasti a typu nasadenia. Použite príručku spoločnosti Microsoft na [odhad nákladov](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) a dosaďte svoje vlastné ceny.

| Skript | Odoslané požiadavky (minimálne) | Z toho volania modelu (minimálne) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| zoznam v časti 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (všetkých 20 otázok) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (všetkých 20 otázok) | 41 | 40 |

*Požiadavky* zahŕňajú vyhľadávania iba na čítanie a volania na vytvorenie a odstránenie agenta. *Volania modelu* sú požiadavky Responses, ktoré používajú tokeny. Uvedené počty sú **minimálne**: predpokladajú, že model zavolá nástroj raz, pri otázke pre nástroj, a nikdy pri otázke na označenie. Ak nástroj zavolá častejšie, skript odošle viac požiadaviek, a to až do pevne stanoveného limitu. Pri našom živom spustení odoslal úplný skript 04 49 požiadaviek, z toho 45 volaní modelu, pretože v 2. variante model zavolal nástroj pri jednej otázke na označenie. Pri skripte 05 je minimum jedno vyhľadanie nasadenia plus jedno volanie modelu na každú otázku v každom z dvoch spustení. Zakaždým, keď model načíta zručnosť alebo prečíta niektorý z jej súborov, spustenie B odošle jedno ďalšie volanie modelu (až o 3 ďalšie na otázku)a každé z týchto volaní opakuje text zručnosti, takže počet vstupných tokenov rastie. Pri našom jedinom živom spustení `--limit 5` uskutočnilo 13 volaní modelu (5 v spustení A a 8 v spustení B)a spustenie B načítalo 6 706 vstupných tokenov oproti 624 v spustení A.

Úplné spustenie skriptu 04 spotrebuje približne 10 000 až 15 000 tokenov. Ide o hrubý odhad podľa veľkosti výziev. Pri našom jedinom živom spustení sme namerali približne 12 400 tokenov za oba varianty spolu. Skript 04 po dokončení vypíše skutočné súčty.

* Údaje o nákladoch sa môžu v Azure zobraziť až po 8 až 24 hodinách. Rozpočet v Azure Cost Management odosiela upozornenia, ale nezastaví míňanie. Pozrite si [Spravovanie nákladov](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Odstráňte všetko, čo už nepotrebujete (pozrite si [krok 9](#step-9-clean-up)).

## Kroky

Všetky príkazy spúšťajte z tohto priečinka (`lessons/X-Extras/X3-Foundry`), v tom istom okne terminálu.

### Krok 1: Vytvorenie virtuálneho prostredia a inštalácia balíkov

A **virtuálne prostredie** je samostatný priečinok s balíkmi Pythonu. Jeho používaním zostanú tieto balíky oddelené od `ai4beg` prostredia kurzu.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS alebo Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` zafixuje presné verzie, ktoré sme otestovali. Existujú aj novšie vydania, ale tie sme netestovali. Ak vykonáte aktualizáciu, najprv spustite offline testy (pozrite si [Spustenie offline testov](#run-the-offline-tests)).

### Krok 2: Prihlásenie

```text
az login
```

Otvorí sa okno prehliadača. Vyberte účet, ktorý má rolu **Foundry User** . Ak patríte do viacerých tenantov (organizácií), pridajte `--tenant <your-tenant-id>` a vyberte ten správny.

Skripty používajú `DefaultAzureCredential`, ktorá vyhľadáva prihlásenie vo vašom počítači vrátane vašej `az login` relácie. Skúša niekoľko zdrojov v poradí; prvým z nich je sada `AZURE_` premenných prostredia. Ak ste takéto premenné nastavili pre inú prácu, môže sa namiesto toho prihlásiť pod touto identitou. Ak vás prekvapí chyba oprávnení, odstráňte tieto premenné z tohto terminálu a spustite `az account show` aby ste zistili, ktorý účet `az login` sa používa.

### Krok 3: Nastavenie dvoch premenných prostredia

Premenná **prostredia** je pomenované nastavenie, ktoré terminál odovzdá programom spusteným z neho. Skripty načítavajú svoje nastavenia z týchto dvoch premenných:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS alebo Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Nahraďte každý zástupný symbol vrátane uhlových zátvoriek.

* **`FOUNDRY_PROJECT_ENDPOINT`:** otvorte [ai.azure.com](https://ai.azure.com) so zapnutým prepínačom **Nové Foundry** , vyberte svoj projekt a skopírujte koncový bod projektu zo uvítacej stránky projektu. Niektoré stránky túto stránku nazývajú *Domov* alebo *Prehľad*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** názov *nasadenia* , nie názov modelu. Hľadajte ho v časti **Vytvoriť**, a potom **Modely** (na niektorých stránkach sa uvádza **Vytvoriť**, a potom **Nasadenia**). Názvy ponúk sa menia, takže ak ho neviete nájsť, obráťte sa na svojho lektora.

Sú to jediné dve nastavenia, ktoré skripty načítavajú. Knižnica na prihlasovanie načítava aj svoje vlastné `AZURE_` premenné (pozrite si krok 2). Skripty nenačítavajú žiadny súbor `.env` a ani jedno nastavenie nemá predvolenú hodnotu. Je to zámer: skript nikdy nemôže použiť model, ktorý ste si nevybrali. Ak niektoré nastavenie chýba, skript sa zastaví a upozorní vás. Do týchto premenných nevkladajte kľúče a nezahrňte ich do odovzdania do systému správy verzií. V každom novom okne terminálu ich musíte nastaviť znova.

### Krok 4: Odoslanie prvej odpovede

```text
python 01_first_response.py
```

Skript vykoná dve veci:

1. Vyhľadá **vaše nasadenie** iba na čítanie (a vypíše, aký model sa podľa projektu skrýva pod daným názvom: vydavateľa, model, jeho verziu, typ nasadenia a možnosti. Názov nasadenia je iba prezývka, preto si túto správu prečítajte skôr, než akejkoľvek odpovedi dôverujete. Správa neuvádza cloud, oblasť ani pravidlá aktualizácie: overte si ich na portáli a skontrolujte) dátum vyradenia modelu [Odosiela jednu krátku, vymyslenú výzvu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. „Jednou vetou vysvetli, čo je perceptrón.“ (s) a vypíše odpoveď, názov, ktorý služba uvádza v `responses.create`riadku `Model:` pri našom živom spustení to bol názov nasadenia, preto si v správe vyššie pozrite, aký je skutočný model (, latenciu a počty tokenov. Latencia zahŕňa aj vaše prvé prihlásenie.)Náklady: 2 požiadavky, 1 volanie modelu. Ak sa vyhľadávanie zamietne, skript oznámi, že identita modelu je

NEOVERENÁ **a odošle výzvu do nasadenia, ktoré ste zadali. Nikdy neskúsi iné nasadenie.** Krok 5: Informácie o pripojeniach modelov

### voliteľné (Otvorte)

. Časť A je príručka pre lektora, ktorý nastavuje pripojenie. Časť B je cvičenie iba na čítanie pre účastníkov kurzu: skopírujete krátky skript do [`02_model_connections.md`](02_model_connections.md)a spustíte ho, aby vypísal nasadenia a pripojenia vášho projektu `list_models.py` iba názvy, modely a typy, nikdy nie adresy ani kľúče (Náklady: 2 požiadavky, bez volaní modelu.).

```text
python list_models.py
```

Krok 6: Vytvorenie, použitie a odstránenie agenta výziev

### Skript vytvorí agenta výziev s jedinečným, dočasným názvom

```text
python 03_prompt_agent.py
```

za ktorým nasleduje 12 náhodných znakov (`ai4beg-disposable-` , prečíta späť uloženú verziu, aby ukázal, ktorý model)alebo pripojenie (používa, položí mu jednu otázku na označenie a jednu otázku pre nástroj a potom agenta odstráni v bloku) , takže vyčistenie sa vykoná aj v prípade zlyhania. Náklady: 6 požiadaviek, 3 volania modelu. Pri našom živom spustení vytvorenie agenta trvalo približne 11 sekúnd, preto skript počas čakania nezastavujte. `finally` Krok 7: Porovnanie dvoch postupov Agent Framework

### Najprv skúste malé spustenie a potom úplné:

spracuje iba prvých N z 20 otázok. Oba postupy dostanú rovnaké otázky, pokyny a hodnotiaci nástroj, takže rozdiel závisí od toho, kto vlastní agenta

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` pozrite si (Kto čo vlastní? [. Variant 2 vytvorí jedného dočasného agenta, určeného názvom a verziou, a na konci ho odstráni. Ak nie je dostupný vami zadaný model alebo pripojenie, prípadne dôjde k inej chybe, skript sa zastaví a zobrazí jasné hlásenie. Neprejde na iný model.](#who-owns-what))Skript tiež kontroluje cestu k nástroju. Nástroj

, prijíma iba reťazec s dĺžkou 1 až 60 znakov a argumenty, ktoré nevyhovujú, sa funkcii nikdy neodovzdajú. `lookup_lesson`Krok 8: Spustenie rovnakých otázok s agentovou zručnosťou aj bez nej

### voliteľné (Agentová)

```text
python 05_agent_skill.py --limit 5
```

zručnosť **je priečinok so súborom s názvom** : hore obsahuje krátky opis a pod ním pokyny. Formát je otvorená špecifikácia `SKILL.md`špecifikácia Agent Skills, na ktorú odkazuje stránka Agent Framework v časti (Zdroje [, a Microsoft Agent Framework načítava takéto priečinky z vášho vlastného disku. Zručnosť v tomto priečinku je súbor](#references)): obyčajný text s radami na rozhodovanie pri zhode medzi piatimi označeniami. Skript vypisuje každý krok: [`skills/support-triage/`](skills/support-triage/SKILL.md)Zistenie

1. **Váš kód prečíta priečinok. Modelu sa oznámi iba názov a opis zručnosti..** Načítanie
2. **Keď otázka zodpovedá zručnosti, model si ju vyžiada podľa názvu.** nástroj (. Váš kód vráti text súboru `load_skill` . Nástroj spúšťa váš kód, nie služba.)Ďalšie čítanie `SKILL.md`Model si môže vyžiadať jeden ďalší súbor z priečinka
3. **nástroj.** . Spustenie A používa iba hodnotiace kritériá kurzu. Spustenie B používa rovnaké kritériá, otázky a hodnotiaci nástroj, navyše však aj zručnosť. Skript vypíše skóre oboch spustení aj s menovateľmi, počet otázok, pri ktorých model načítal zručnosť, a dodatočné požiadavky a tokeny, ktoré zručnosť stála. Model zručnosť nemusí načítať; ak sa tak stane, skript to oznámi. (Jedno spustenie s 5 alebo 20 otázkami nedokáže ukázať, či zručnosť pomáha `read_skill_resource` a zručnosť zvyšuje počet tokenov aj požiadaviek.).

Jedno spustenie s 5 alebo 20 otázkami nedokáže ukázať, či zručnosť pomáha **Jedno spustenie s 5 alebo 20 otázkami nedokáže ukázať, či zručnosť pomáha**, a zručnosť zvyšuje počet tokenov aj požiadaviek.

**V projekte sa nič neukladá.** Trasa 1 patrí aplikácii, takže zručnosť je súčasťou vášho procesu Pythonu a skript v projekte nevytvára agenta, zručnosť ani žiadny iný objekt. Nie je čo odstraňovať. Tento doplnok nepoužíva funkciu zručností na strane služby Foundry, ktorú Microsoft Learn označuje ako ukážkovú verziu; podpora zručností použitá v tomto návode je v stabilnom `agent-framework-core` balíku, ktorý ste už nainštalovali, takže sa `requirements.txt` nič nezmenilo.

Skript pred odoslaním akejkoľvek požiadavky spustí na priečinku nižšie uvedenú offline kontrolu a zastaví sa, ak zručnosť kontrolou neprejde.

#### Skontrolujte zručnosť pred použitím

Zručnosť je text, ktorým sa bude model riadiť, preto s ňou zaobchádzajte ako s kódom, ktorý ste si stiahli. Používajte iba zručnosti z dôveryhodných zdrojov a prečítajte si každý súbor. Rovnaké odporúčanie uvádza aj dokumentácia Agent Framework. Kontrolný zoznam, ktorý `skill_review.py` sa použije automaticky:

* Názov priečinka sa zhoduje s `name` v `SKILL.md` (malými písmenami, číslicami a jednoduchými pomlčkami, najviac 64 znakov)a `description` existuje a má najviac 1024 znakov.
* Používajú sa iba polia zo špecifikácie Agent Skills. `allowed-tools`, ktoré vopred schvaľuje nástroje, sa odmieta.
* Sú povolené iba súbory `.md` a `.txt` , najviac 10 súborov, každý s veľkosťou do 8 000 bajtov a spolu do 20 000 bajtov. Žiadne skripty, skryté súbory, odkazy ani nezvyčajné bajty.
* Žiadne webové adresy ani bloky kódu. Čisto textová zručnosť neobsahuje ani jedno, ani druhé.
* Žiadne formulácie, ktoré sa pokúšajú prevziať kontrolu od aplikácie, napríklad „ignoruj predchádzajúce pokyny“ alebo „prezraď svoje pokyny“.
* Existuje každý súbor, ktorý `SKILL.md` uvádza.

Potom si **vy** prečítate text: hovorí iba to, čo uvádza jeho opis? Žiada model, aby niečo urobil, skryl alebo odoslal? Skript to nedokáže posúdiť. Skript vypína výzvy na potvrdenie pre dva nástroje na čítanie zručností, čo je prijateľné iba pri priečinku, ktorý touto kontrolou prešiel. Pri zručnosti so skriptmi by výzvy mali byť zapnuté a tento doplnok žiadne také skripty neobsahuje.

### Krok 9: Upratanie

* Skripty 03 a 04 odstránia agenta, ktorého vytvoria. Skript 05 v projekte nič nevytvára. Aj tak v portáli Foundry otvorte zoznam agentov projektu, vyhľadajte názvy začínajúce na `ai4beg-disposable-`a odstráňte všetky zvyšné. Ak zoznam neviete nájsť, požiadajte svojho vyučujúceho.
* Microsoft Learn uvádza, že údaje odpovedí sa predvolene uchovávajú 30 dní a skripty ich neodstraňujú. Môžete [odstrániť uloženú odpoveď pomocou jej ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Ak ste vytvorili skupinu prostriedkov iba pre túto lekciu, požiadajte jej vlastníka, aby ju odstránil. Tým sa odstráni všetko, čo obsahuje. Urobte to iba vtedy, keď tam nie je nič iné, pretože odstránením skupiny prostriedkov sa odstránia aj nasadenia v nej.
* Zatvorením okna terminálu z neho odstránite premenné prostredia.

## Ako čítať výstup

Skripty 01, 03, 04 a 05 najprv vypíšu riadok **Overené naživo** až potom (uvádza, čo sa spustilo a nespustilo naživo). Potom nasleduje:

* **Správa o nasadení** (skript 01 a začiatok skriptu 04) uvádza vydavateľa, model, verziu, typ nasadenia a možnosti. Ak sa zobrazí **NEOVERENÉ**, identita modelu nie je potvrdená: skontrolujte nasadenie na portáli a zaznamenajte, čo ste zistili.
* **`Score: N of M correct; ...`** vždy uvádza aj menovateľ. Nasleduje **matica zámen** . Každý riadok predstavuje očakávané označenie a každý stĺpec to, čo uviedol model, takže číslo mimo uhlopriečky znamená chybu.
* **`Review one error by hand`** uvádza prvú nesprávnu odpoveď, aby ste si ju mohli prečítať v časti (pozrite si [Cvičenie na vyhodnotenie](#evaluation-exercise)).
* **`Usage`:** v skripte 03, *hovor označuje* počet požiadaviek na model. V skripte 04 *otázky označujú* počet spustení agenta vrátane otázky pre nástroj, takže ich je o jedno viac než označených otázok. Počet tokenov zahŕňa každú požiadavku vrátane dodatočnej požiadavky po volaní nástroja.
* **`Tool check`** zobrazuje argumenty odoslané modelom, výsledok a posledný riadok s informáciou `The answer contains the lesson path the tool returned: yes` alebo `no`. Výsledok `no` môže znamenať, že model nástroj nikdy nezavolal alebo že ignoroval výsledok.
* **`Side by side`** (skript 04) kladie obe trasy vedľa seba: skóre, odpovede, ktoré neboli označeniami, priemernú latenciu, počet tokenov a riadok o nástroji.
* V trase 2 Agent Framework zaznamená jedno upozornenie, že deklarácie nástrojov sa neposielajú spolu s požiadavkou agenta. Je to očakávané: uložená verzia už nástroj deklaruje a váš kód iba vykoná volanie.
* **Skript 05** pri každom spustení vypíše skóre s menovateľom, využitie a `Model calls counted from the responses`, ktoré sa načítava z odpovedí, nie odhaduje. Spustenie B pridáva `The model loaded the skill for N of M questions` a volania nástroja zručnosti, napríklad `load_skill(support-triage)`. Ak sa zobrazí `The model never called a skill tool`, zručnosť pri danom spustení nemala žiadny účinok. Tabuľka vedľa seba ukazuje, koľko volaní modelu a tokenov zručnosť stála.

## Cvičenie na vyhodnotenie

Skript 04 je zároveň malé vyhodnotenie. Zmeriate, ako dobre jednotlivé trasy označujú otázky, a precvičíte si poctivé uvádzanie výsledkov. Otázky tvoria pevná množina 20 vymyslených otázok v súbore [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), po štyroch pre každé označenie: `setup`, `notebook`, `concept`, `ethics` a `other`. Je to ten istý súbor ako v doplnku Foundry Local, takže ich neskôr môžete porovnať.

1. **Najprv si urobte odhad.** Pred spustením skriptu 04 si zapíšte, koľko z 20 otázok podľa vás každá trasa zodpovie správne a ktoré označenie sa podľa vás bude najčastejšie zamieňať.
2. **Spustite ho.** Spustite `python 04_agent_framework.py --limit 5`a potom úplné spustenie.
3. **Prečítajte si pravidlá hodnotenia.** Skóre vypočítava čistý Python bez účasti modelu. Vezme odpoveď modelu, prevedie ju na malé písmená, ponechá iba prvé slovo (iba písmená)a porovná ho so **správnym označením**, , teda s odpoveďou, ktorú sme určili ako správnu ešte predtým, než model uvidel otázku. Ak slovo nie je jedným z piatich označení alebo je odpoveď prázdna, započíta sa ako `invalid`. Ak ide o iné označenie, odpoveď sa považuje za nesprávnu.
4. **Uveďte menovateľ.** Uvádzajte „N z 20“, nikdy iba percento. Ak ste použili `--limit`, N je menšie.
5. **Prečítajte si maticu zámen.** Vyhľadajte najväčšie číslo mimo uhlopriečky.
6. **Ručne skontrolujte jednu chybu.** Skript 04 vypíše prvú nesprávnu odpoveď pre každú trasu, ak nejaká existuje. Rozhodnite, či ide o *chybu modelu*, o *sporné označenie* (človek by tiež mohol zvoliť označenie modelu)alebo o *problém hodnotenia*. Napríklad odpoveď „Myslím si, že toto je otázka o nastavení“ sa vyhodnotí ako `invalid` , pretože jej prvé slovo je „i“. Model môže mať pravdu, ale hodnotenie je prísne.
7. **Pozrite si latenciu a využitie.** Porovnajte priemernú latenciu a počet tokenov oboch trás. Prvé volanie zahŕňa vaše prihlásenie a otázka pre nástroj stojí jednu požiadavku navyše, preto tieto čísla interpretujte opatrne. Nástroj môže model odviesť od úlohy označovania: pri našom živom spustení bola jedna odpoveď trasy 2 vyhodnotená ako `invalid` pretože model zavolal `lookup_lesson` pri otázke na označenie a namiesto označenia odpovedal cestou k lekcii.
8. **Zapíšte si výsledky.** Zaznamenajte skóre s menovateľom, model a verziu zo správy o nasadení, typ nasadenia, dátum a všetky zmeny pokynov, ktoré ste urobili. Neuvádzajte skóre, ktoré vaše vlastné spustenie nevypísalo. Tento súbor README zámerne neobsahuje žiadne skóre.

Pamätajte na dve obmedzenia. Rozdiel jednej alebo dvoch správnych odpovedí medzi trasami nič nehovorí o tom, ktorá trasa je lepšia: 20 otázok je príliš málo a model môže pri každom spustení odpovedať inak. Skripty tiež nezapínajú trasovanie ani vyhodnocovanie na strane služby. Foundry ponúka oboje. Ak vás vyučujúci požiada, aby ste si ich vyskúšali, použite vymyslené údaje alebo údaje, na použitie ktorých máte súhlas, najprv odstráňte osobné údaje a rozsah spustenia udržte malý. Nepoužívajte tu model ako hodnotiteľa, pretože chceme skóre, ktoré môžete skontrolovať ručne.

Voliteľné cvičenia:

* Spustite celý skript dvakrát bez zmien. Zmenilo sa skóre? Čo vám to hovorí o jednom spustení?
* Pred spustením odhadnite počet tokenov a náklady podľa [tabuľky nákladov](#cost) a svojho cenníka. O deň neskôr porovnajte odhad s Azure Cost Management.
* Pridajte kľúčové slovo k lekcii v súbore `LESSONS` v `foundry_common.py`, aby `lookup_lesson` našiel tému, ktorá vás zaujíma. Potom spustite offline testy.

## Zodpovedné používanie

* **Text opúšťa váš počítač.** Výzva sa odosiela cloudovej službe. Odosielajte iba vymyslený text alebo text, na ktorého použitie máte súhlas, a nikdy neposielajte tajomstvá ani osobné údaje. Všetkých 20 otázok je vymyslených.
* **Skóre z 20 otázok nie je referenčným testom.** Uvádzajte ho spolu s menovateľom, verziou modelu, typom nasadenia, dátumom a všetkými zmenami pokynov, ktoré ste urobili.
* **Skontrolujte text modelu aj po volaní nástroja.** Nástroj vráti cestu k lekcii z pevnej tabuľky, ale vetu, ktorá ju obklopuje, stále vytvára model.
* **Zručnosť je text, ktorým sa model riadi.** Používajte iba zručnosti, ktorým dôverujete, pred použitím si prečítajte každý súbor a nechajte skripty a výzvy na schválenie vypnuté, pokiaľ ste neskontrolovali, čo spúšťajú (pozrite si [Skontrolujte zručnosť pred použitím](#review-a-skill-before-you-use-it)). Zručnosť nezaručuje správnosť odpovedí: môže zvýšiť počet tokenov a náklady a priniesť nové chyby.
* **Nástroje potrebujú ochranné zábrany.** `lookup_lesson` prijíma jeden krátky reťazec, číta pevnú tabuľku v pamäti a nikdy nesiaha na súbory ani sieť. Chybné argumenty nespustia jeho vykonanie. Modelu poskytnite nástroj iba vtedy, ak by ste bez obáv spustili ľubovoľné argumenty, ktoré odošle.
* **V súboroch neuchovávajte tajomstvá.** Skripty používajú Microsoft Entra ID, nie kľúče. Kľúče, tokeny a súbory `.env` nedávajte do gitu. Koncový bod projektu nie je tajný, ale nezverejňujte ho vo verejných hláseniach problémov.
* **Zdieľané náklady a kvóta.** Kvótu a náklady zdieľajú všetci, ktorí môžu volať nasadenie. Pred spustením skriptu 04 v triede to povedzte vyučujúcemu a odstráňte vytvorené prostriedky.
* **Najnižšie potrebné oprávnenia.** Používajte rolu Foundry User a nikdy nezdieľajte konto vlastníka.
* **Modely sa vyraďujú.** Nasadenie, ktoré funguje dnes, môže prestať fungovať v oznámený dátum. Skontrolujte [harmonogram vyraďovania](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) predtým, než začnete model používať ako základ svojho riešenia.

Ďalšie informácie o zodpovednom vývoji AI nájdete v lekcii kurzu [Etika AI](../../7-Ethics/README.md).

## Riešenie problémov

Keď služba odpovie chybou, skripty zámerne vypíšu krátke vysvetlenie. Nikdy nevypíšu váš koncový bod, telo požiadavky ani nespracovaný text chyby a vysvetlenie sa končí slovami „Neskúšal sa žiadny iný model, pripojenie ani koncový bod.“

| Čo sa zobrazuje | Čo to znamená | Čo skúsiť |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (alebo to isté pre `FOUNDRY_MODEL_DEPLOYMENT`) | v tomto termináli chýba nastavenie | vykonajte [krok 3](#step-3-set-two-environment-variables) v tom istom okne |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | virtuálne prostredie nie je aktívne alebo sa inštalácia nedokončila | zopakujte [krok 1](#step-1-create-a-virtual-environment-and-install-the-packages) a aktivujte prostredie v tomto okne |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | vaša verzia Pythonu je mimo podporovaného rozsahu | vytvorte virtuálne prostredie pomocou Pythonu 3.11 až 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 alebo 403, prípadne sa nenašlo prihlásenie | spustite `az login`, požiadajte vlastníka o kontrolu vašej roly a skontrolujte, či nezostali nežiaduce `AZURE_` premenné (krok 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | koncový bod alebo názov nasadenia je nesprávny | skopírujte oba údaje znova z portálu. Názov označuje nasadenie, nie model |
| `The service rejected the request (HTTP 400). ...` | nasadenie môže chýbať, byť nedostupné alebo nepoužiteľné pre toto volanie. Pri našom živom spustení sa rovnaká odpoveď zobrazila aj pri vymyslenom `<connection-name>/<model-name>` odkaze | požiadajte vyučujúceho a skontrolujte, či model funguje s rozhraním Responses API a nástrojmi |
| `Rate or quota limit (HTTP 429). ...` | kvóta nasadenia je vyčerpaná | počkajte minútu a spustite znova, použite `--limit 5`alebo požiadajte o väčšiu kvótu |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | požiadavka nedostala odpoveď | skontrolujte sieť, prípadnú VPN alebo proxy a koncový bod projektu |
| správa, v ktorej sa píše *pripojenie* namiesto *nasadenia* | nastavíte `FOUNDRY_MODEL_DEPLOYMENT` k pripojeniu projektu a to chýba, nie je dostupné alebo naň nemáte povolenie | prečítať [`02_model_connections.md`](02_model_connections.md). Skript sa zastaví a nepoužije natívne nasadenie ako náhradné riešenie |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | vyhľadávanie neposkytlo použiteľnú odpoveď. HTTP 404 znamená, že váš projekt nemá nasadenie s daným názvom. HTTP 401 alebo 403 znamená, že váš účet nemusí mať povolenie na čítanie nasadení | pokračuje. Pri chybe 404 skontrolujte názov. Pri chybe 401 alebo 403 sa obráťte na školiteľa. V každom prípade skontrolujte nasadenie na portáli a zapíšte si, čo zistíte |
| `Stopped during <stage>.` | skript 04 uvedie krok, pri ktorom sa zastavil, a potom vysvetlí príčinu, ako je uvedené vyššie | odstráňte príčinu a potom spustite znova |
| `The skill folder failed the offline review, so no request was sent (N problems)` | skript 05 našiel problém v `skills/support-triage/`, napríklad zmenený názov, odkaz alebo skript. Službe sa nič neodoslalo | prečítajte si každý vypísaný problém, opravte súbor alebo ho obnovte pomocou `git checkout -- skills`. Nevypínajte kontroly |
| `The model never called a skill tool, so the skill had no effect on this run.` | model odpovedal iba na základe rubriky, čo je povolené. Zručnosť sa ponúka, ale nie je vynútená | nič nie je pokazené. Hodnoťte výsledok ako spustenie bez zručnosti. Skúste to znova alebo si prečítajte otázku a zistite, či zodpovedá opisu zručnosti |
| `WARNING: could not delete the disposable agent '<name>' ...` | čistenie zlyhalo, takže agent môže stále existovať | odstráňte ho na portáli Foundry. Agenti vytvorení týmto doplnkom začínajú na `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (skript 04) alebo `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (skript 03) | model odpovedal bez nástroja | modely to občas robia. Spustite znova a nahláste výsledok tak, ako je. Model, ktorý nikdy nevolá nástroje, nie je vhodný pre toto cvičenie |
| `N answers did not end normally: ...` | služba predčasne ukončila niektoré odpovede, takže skóre môže byť nižšie, než by malo | prečítajte si vypísaný dôvod a skúste znova |
| Agent Framework zaznamená upozornenie o deklaráciách nástrojov (Trasa 2) | podľa očakávania, pozri [Ako čítať výstup](#how-to-read-the-output) | netreba nič robiť |
| PowerShell odmieta spustiť `Activate.ps1` | vykonávanie skriptov je v počítači obmedzené | spustite Python priamo z prostredia: `.venv\Scripts\python.exe 01_first_response.py` |
| pomalé prvé spustenie | balíky sú veľké | počkajte. V niektorých našich offline spusteniach trvalo každé spustenie 30 až 60 sekúnd na vyťaženom počítači so systémom Windows. Pri našom živom spustení skript 01 trval celkovo asi 10 sekúnd |

## Čo sme testovali a čo nie

| Čo | Stav | Podrobnosti |
|---|---|---|
| Offline testy v `tests/` | **Vykonané** | všetky prešli v systéme Windows s Pythonom 3.11, 3.12, 3.13 a 3.14: s verziou 3.13.14 v našom laboratórnom prostredí a s ostatnými v novom virtuálnom prostredí vytvorenom z `requirements.txt`. Overujú tvary požiadaviek, hodnotiteľ, ochranné mechanizmy nástrojov, čistenie a tento README voči falošnej službe. Jeden test, porovnanie množiny údajov s doplnkom Foundry Local, sa preskočí, ak tento priečinok chýba |
| Skript 01, prvá odpoveď | **Vykonané úplne** | jedno živé spustenie voči projektu Foundry s nasadením GlobalStandard gpt-5.4-mini, 2026-12-11, s natívnym nasadením: 2 požiadavky, 1 volanie modelu, približne 10 sekúnd, stav odpovede `completed`. Správa o nasadení zodpovedala nasadeniu a `Model:` riadok vypísal názov nasadenia |
| Zoznam uvedený v časti 2 dokumentu `02_model_connections.md` | **Vykonané úplne** | 2 požiadavky iba na čítanie. Zoznam nasadení zobrazil naše nasadenie s jeho modelom, verziou a typom a zoznam pripojení bol prázdny. Účet mal širšie roly než Foundry User, takže to neukazuje, čo môže čítať samotná rola Foundry User |
| Skript 03, agent s promptom | **Vykonané úplne** | 6 požiadaviek, 3 volania modelu, približne 24 sekúnd (vytvorenie agenta zabralo približne 11 sekúnd). Uložená verzia používala nasadenie, obojsmerná komunikácia s nástrojom fungovala, agent bol odstránený a neskoršie vyhľadanie nenašlo žiadneho nášho zostávajúceho agenta |
| Skript 04 s `--limit 5` | **Vykonané (smoke)** | 18 požiadaviek, 14 volaní modelu, približne 36 sekúnd. Obe trasy dosiahli 4 správne odpovede z 5 |
| Skript 04, všetkých 20 otázok | **Vykonané úplne** | 49 požiadaviek, 45 volaní modelu (tabuľka nákladov uvádza minimálne hodnoty), približne 78 sekúnd, približne 12 400 tokenov. Trasa 1 dosiahla 18 správnych odpovedí z 20 a Trasa 2 dosiahla 17 z 20, pričom jedna `invalid` odpoveď (pozri [Cvičenie na vyhodnotenie](#evaluation-exercise)). Toto je jedno spustenie: skóre neukazujú, ktorá trasa je lepšia |
| Skript 05 s `--limit 5` | **Vykonané (smoke)** | jedno živé spustenie v Pythone 3.13.14 voči podobnému nasadeniu, 2026-12-12, približne 32 sekúnd: 13 volaní modelu (5 v spustení A, 8 v spustení B) plus vyhľadanie nasadenia a potom v zozname agentov projektu nič nezostalo. Model načítal zručnosť pri 3 z 5 otázok. Obe spustenia dosiahli 4 správne odpovede z 5 a urobili rovnakú chybu, takže toto spustenie neukazuje, či zručnosť pomáha. Spustenie B použilo 6 706 vstupných tokenov oproti 624 v spustení A. Skript 05 so všetkými 20 otázkami sa **nespustil** |
| Nesprávny názov nasadenia alebo vymyslený odkaz na pripojenie | **Vykonané** | neznámy názov nasadenia vrátil HTTP 404 a vymyslený `<connection-name>/<model-name>` odkaz vrátil HTTP 400 (pripojenie sa nenašlo). Skripty 01, 03 a 04 sa zastavili a zobrazili hlásenia z časti [Riešenie problémov](#troubleshooting). Skript 03 napriek tomu odstránil svojho agenta a skript 04 neskúsil ani trasu 2, ani iný model |
| Skutočné pripojenie projektu a časť A dokumentu `02_model_connections.md` | **Nespustené** | náš projekt nemal žiadne pripojenie, takže sme vyskúšali iba vymyslený odkaz |
| Foundry User ako jediná rola | **Neoverené** | účet, ktorý sme použili pri živom spustení, mal aj širšie roly. Jediným dôkazom, že rola Foundry User stačí, je odporúčanie v Microsoft Learn |
| Nesprávne formátované argumenty nástroja, živé | **Nespustené** | nepodarilo sa prinútiť skutočný model, aby ich odoslal. Offline testy overujú, že nikdy nespustia nástroj |
| HTTP 429 (kvóta) | **Nespustené** | vyžaduje nasadenie s nízkou kvótou |
| Akýkoľvek iný model alebo typ nasadenia | **Nespustené** | živé spustenie použilo jedno nasadenie |
| Kontrola životného cyklu modelu v našom živom spustení | **Zamietnuté** | 2026-12-11 kontrola životného cyklu v kurze (`etc/model-preflight`) zamietla toto nasadenie ako dlhodobo použiteľnú vzorku. Microsoft Learn uvádza dátum vyradenia modelu (2027-09-21) ale nie dátum ukončenia podpory a jeho politika stanovuje fázu ukončenia podpory, po ktorej model môžu používať iba existujúci zákazníci, na 12 mesiacov po uvedení na trh, približne 2027-03-17. To je v rámci šiestich mesiacov, ktoré tento kurz vyžaduje. Taktiež sme neprečítali politiku aktualizácie nasadenia. Preto doplnok neuvádza žiadny model, ktorý by ste mohli nasadiť: spustite kontrolu pre model, ktorý si vyberiete |
| Všetko ostatné, čo opisuje živé správanie | **Nespustené** | pochádza z Microsoft Learn a zdrojového kódu nainštalovaného balíka |
| Skripty voči skutočnému projektu v Pythone 3.11, 3.12 a 3.14 | **Nespustené** | spustili sme tam offline testy, ale nie skripty. Naše živé spustenie použilo Python 3.13.14 v systéme Windows |
| macOS a Linux | **Nespustené** | príkazy bash sú odvodené od príkazov PowerShell a neboli spustené |
| Kroky na portáli a názvy rolí | **Nespustené** | vychádzajú z toho, ako sme čítali Microsoft Learn. Na portáli sme neprechádzali jednotlivé kroky a názvy ponúk sa menia |
| Novšie vydania balíka | **Nespustené** | existujú novšie vydania než tie, ktoré sú pripnuté v `requirements.txt`. Aktualizujte iba po opätovnom spustení offline testov |

## Spustenie offline testov

Testy v `tests/` nevyžadujú účet, prihlásenie ani sieť. Používajú falošné poverenia a falošnú službu v tom istom procese a kontrolujú každú požiadavku, ktorú skripty vytvoria: cestu koncového bodu, polia tela, že trasa Responses projektu neobsahuje `api-version`, schému nástroja a pripnutie verzie agenta. Kontrolujú tiež hodnotiteľ, ochranné mechanizmy nástrojov a čistenie, a že tento README a `02_model_connections.md` zodpovedajú kódu: citované hlásenia, tabuľku nákladov, pripnuté verzie a skript na výpis v časti 2.

```text
python -m unittest discover -s tests
```

Spustite ho z tohto priečinka s aktívnym virtuálnym prostredím. Pri našich spusteniach to trvalo približne 8 sekúnd na nevyťaženom počítači a niekoľko minút na veľmi vyťaženom, najmä preto, že Python načítava veľké balíky. Na konci by ste mali vidieť `OK` . Jeden test, ktorý porovnáva množinu údajov s kópiou v doplnku Foundry Local, sa preskočí, ak tento priečinok chýba.

Úspešné absolvovanie týchto testov dokazuje, že *kód* vytvára očakávané požiadavky. Nedokazuje **to** , že ich skutočná služba Foundry prijíma: živé spustenie v tabuľke vyššie je samostatná kontrola a pokrýva iba to, čo je uvedené v tabuľke.

## Súbory v tomto priečinku

| Súbor | Čo obsahuje |
|---|---|
| `README.md` | táto lekcia |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | vyhľadá nasadenie a potom odošle jeden prompt cez Responses API |
| [`02_model_connections.md`](02_model_connections.md) | príručka pre školiteľa a cvičenie pre študentov iba na čítanie o natívnych nasadeniach a pripojeniach projektov |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | vytvorí, zavolá a odstráni jednorazového agenta s promptom |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | spustí rovnaké otázky cez dve trasy Agent Framework a porovná ich |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | voliteľné: spustí rovnaké otázky so zručnosťou textového agenta aj bez nej |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | offline kontroly priečinka zručnosti (iba štandardná knižnica, bez siete). Skript 05 ho spustí pred každou požiadavkou |
| [`skills/`](skills/support-triage/SKILL.md) | zručnosť, ktorú používa skript 05: `support-triage/SKILL.md` a `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | pomocné súbory zdieľané skriptmi: pokyny, hodnotiteľ, nástroj a chybové hlásenia. Nevykonáva žiadne sieťové volania |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 vymyslených otázok so správnymi štítkami, rovnaký súbor ako v doplnku Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | presné verzie balíkov, ktoré sme testovali |
| `tests/` | offline testy |

## Referencie

* [Nastavenie zdrojov Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Riadenie prístupu na základe rolí pre Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Prehľad Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Rýchly úvod do Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Rýchly úvod do agenta s promptom](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Pripojené modely](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry ako poskytovateľ modelu](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: zručnosti agentov](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), ktorá odkazuje na otvorenú špecifikáciu Agent Skills
* [Kvóty](https://learn.microsoft.com/azure/foundry/how-to/quota) a [dostupnosť v regiónoch](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Typy nasadenia](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) a [fakturácia vyhradenej priepustnosti](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Pojmy týkajúce sa fakturácie](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [odhad nákladov](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) a [správa nákladov](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Plán vyradenia modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Inštalácia Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Kam ďalej

* Prečítajte si [`02_model_connections.md`](02_model_connections.md) , ak ste ho preskočili.
* Pozrite si porovnanie s modelom vo vlastnom počítači pomocou [Foundry Local](../X2-FoundryLocal/README.md).
* Prečítajte si kurzovú [lekciu o etike AI](../../7-Ethics/README.md), a zachovajte si návyky z cvičenia Hodnotenie: uveďte menovateľ, ručne skontrolujte jednu chybu a nikdy si nevymýšľajte skóre.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->