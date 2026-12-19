# Pripojenia modelov: natívne nasadenie alebo pripojenie k inému modelu?

> **Živo overené v projekte Foundry s nasadením GlobalStandard gpt-5.4-mini, 2026-12-11**, iba pre časť B: skript na výpis sa raz skutočne spustil. **Nebolo živo overené:** Časť A (príručka pre inštruktora a postup v portáli), skutočné pripojenie k projektu a rola Foundry User ako jediná rola. Pozrite si [README.md](README.md) k celému doplnku a na koniec tejto príručky, kde nájdete informácie o tom, čo zostáva neoverené.

Vitajte! Každé cvičenie v tomto priečinku odosiela text do **modelu** spusteného v cloude. Váš kód nikdy nehovorí „použi tento súbor modelu“. Uvádza názov niečoho, čo existuje vo vašom projekte Foundry, a projekt sa postará o zvyšok. Táto príručka vysvetľuje dva druhy názvov, ktoré môžete použiť, a pomôže vám rozhodnúť sa, ktorý je bezpečný pre vyučovanie.

Má dve časti:

* **Časť A** je určená *inštruktorovi*: osobe, ktorá pripraví projekt Foundry a rozhodne, ktoré modely môže trieda používať.
* **Časť B** je určená *študentovi*: ako krátke **cvičenie iba na čítanie** . Uvádza, čo sa nachádza vo vašom projekte, aby ste dokázali rozlíšiť dva druhy názvov. Nič nemení.

Časť B si môžete prečítať aj bez vykonania časti A a na to, aby ste sa z tejto stránky niečo naučili, nemusíte spúšťať žiadny skript.

## Dva spôsoby, ako sa model dostane do vášho kódu

Niekoľko výrazov používaných v tejto príručke:

| Pojem | Čo tu znamená |
|---|---|
| **nasadenie** | pomenovaná kópia modelu pripravená na použitie v prostriedku Foundry vášho projektu. Váš kód používa *názov*, , ktorý niekto vybral, a nie vlastný názov modelu |
| **pripojenie** | odkaz uložený vo vašom projekte na niečo mimo neho, napríklad model, ktorý už je nasadený v inom prostriedku Foundry, v prostriedku Azure OpenAI alebo za bránou. Projekt uchováva adresu a prihlasovacie údaje, takže váš kód nemusí |
| **rozsah** | kto môže používať pripojenie: iba jeden projekt (*rozsah projektu*)alebo každý projekt v tom istom prostriedku (*rozsah prostriedku*) |
| **backend** | služba, ktorá v skutočnosti spúšťa model pod daným názvom |
| **brána** | služba pred jedným alebo viacerými backendmi, ktorá im poskytuje jednu adresu. Jedným z príkladov je Azure API Management |
| **alias** | názov, ktorý brána priradí modelu, na ktorý smeruje požiadavky. Brána rozhoduje, ktorý backend odpovie za alias |
| **spravovaná identita** | identita, ktorú Azure pridelí vášmu projektu, aby mohol volať iné služby Azure bez hesla alebo kľúča |
| **iba na čítanie** | číta informácie a nič nemení |

Tento doplnok predstavuje dve cesty vedľa seba:

| | Natívne nasadenie | Pripojenie projektu |
|---|---|---|
| Čo to je | model nasadený v prostriedku Foundry vášho projektu | odkaz na model, ktorý už je nasadený niekde inde |
| Čo nastavíte v `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. V prípade brány je `<model-name>` alias vybratý pre pripojenie |
| `01_first_response.py` | vyhľadá nasadenie (iba na čítanie), vypíše jeho model, verziu a typ nasadenia a potom položí jednu otázku | vypíše poznámku, preskočí vyhľadanie a napriek tomu položí otázku. Ak to služba odmietne, skript sa zastaví a zobrazí túto odpoveď |
| `03_prompt_agent.py` a `04_agent_framework.py` | uloží názov do agenta a načíta ho späť: „používa nasadenie modelu ‚...‘“ | uloží odkaz a načíta ho späť: „používa pripojenie projektu ‚...‘“ (model „...“)" |
| Kto zodpovedá za celý životný cyklus modelu | vlastník vášho prostriedku Foundry | vlastník cieľového umiestnenia, ktorým môže byť iná osoba alebo tím |
| Čo sa môže zmeniť bez toho, aby ste čokoľvek urobili | kvóta a dátum vyradenia modelu | tieto dve veci a navyše zmenený kľúč, odobraté povolenie, odstránené nasadenie alebo alias, ktorý teraz odkazuje na iný model |

Learn nazýva druhú cestu *pripojený model* (predtým sa používal názov *model pripojený správcom*). Existujú aj iné typy pripojení, napríklad pripojenie k vyhľadávacej službe, ale s touto príručkou nesúvisia.

## Časť A: Príručka pre inštruktora

Túto časť si prečítajte predtým, ako triede poviete, aby použila pripojenie. Ak chcete použiť iba natívnu cestu, prejdite na časť B.

### A1. Začnite natívnym nasadením

Používajte natívne nasadenie, pokiaľ na to nemáte dôvod. Pripojenie stojí za dodatočnú námahu, keď je model, ktorý potrebujete, *už* nasadený niekde inde, napríklad v prostriedku Azure OpenAI, ktorý vaša organizácia už prevádzkuje, alebo za bránou, ktorú vaša organizácia spravuje. Natívne nasadenie je jednoduchšie a máte pod kontrolou celý jeho životný cyklus.

### A2. Vytvorte pripojenie (Iba pre inštruktorov)

**Študentský skript nikdy nesmie vytvárať ani meniť pripojenie**, a poznámkový blok používaný v triede nikdy nesmie konfigurovať zdieľanú infraštruktúru. Pripojenia vytvárajú ľudia, ktorí spravujú projekt a cieľové umiestnenie. Vytvorte ho na portáli Foundry (názvy ponúk sa menia, preto ak sa tie vaše líšia, riaďte sa stránkou Learn v časti Referencie):

1. Prihláste sa na <https://ai.azure.com> a skontrolujte, či je zapnutý prepínač **New Foundry** .
2. Otvorte projekt a vyberte **Connections**. (**Models > Connections** zobrazuje pripojenia modelov.)
3. Vyberte **Add connection**, a potom **Model**.
4. Vyberte zdroj. Pre triedu **Microsoft Foundry**, **Azure OpenAI** a **AI Gateway** sú zdroje, ktorými sa zaoberá táto príručka. Zdroj **OpenAI** — (adresa kompatibilná s OpenAI a kľúč) — a zdroj **Serverless Model (vo verzii Preview)** tu nie sú predvolenými možnosťami.
5. Vyberte **najmenší potrebný rozsah**. Použite *rozsah projektu*, , aby pripojenie mohol používať iba projekt triedy. Pripojenie s *rozsahom prostriedku* je dostupné pre každý projekt v danom prostriedku, ktorý môže zahŕňať aj iné triedy.
6. Vyberte **iba modely alebo aliasy, ktoré trieda potrebuje.** Learn požaduje „aspoň jeden model alebo alias, ktorý podporuje protokol a nástroje vášho agenta“. V tomto doplnku to znamená protokol Responses a volanie nástroja (funkcie) .
7. Udeľte spravovanej identite svojho projektu prístup k cieľovému umiestneniu. Požiadajte vlastníka cieľového umiestnenia o **rolu s najmenšími oprávneniami, ktorá povoľuje iba volanie modelu**, nikdy nie Owner ani Contributor. Stránka Learn pre tento krok neuvádza názov roly, preto ho neuvádza ani táto príručka.

Ak máte na výber, uprednostnite Microsoft Entra ID (spravovanú identitu projektu) pred kľúčom. Kľúč obchádza kontroly rolí a predstavuje ďalšie tajomstvo, ktoré treba chrániť. Ak pripojenie obsahuje kľúč, nechajte ho tam: nekopírujte ho do skriptu, poznámkového bloku, `.env` súboru ani do tohto úložiska.

### A3. Rozhodnite sa, či pripojenie schváliť

Skontrolujte každý riadok. Ak niektorá kontrola zlyhá, **pripojenie odmietnite**.

| Kontrola | Odmietnite ho, keď | Ako to zistíte |
|---|---|---|
| Rozsah | je širší než pre potreby triedy (ide o pripojenie s rozsahom prostriedku, ktoré môžu používať aj iné projekty v danom prostriedku)alebo sa nachádza v inom projekte, než je projekt študentov | portál zobrazuje rozsah. Otvorte pripojenie z projektu študentov |
| Cieľ | projekt sa nedokáže spojiť s cieľovým umiestnením alebo vlastník cieľového umiestnenia neudelil spravovanej identite prístup | testovacia výzva v časti A4 zlyhá s odpoveďou o prihlásení, povolení alebo nenájdenej položke. Nesnažte sa to „opraviť“ kľúčom, ktorý vám nebol poskytnutý |
| Protokol | vybratý model alebo alias nepodporuje protokol **Responses** používaný v laboratórnych cvičeniach alebo nepodporuje volanie nástrojov | Vlastná kontrola Learn: odošlite jednoduchú výzvu a potom otestujte volanie nástroja (A4). V prípade brány sa základná adresa URL končí na `/openai/v1`, v ceste neobsahuje názov nasadenia a neobsahuje `api-version` |
| Backend | neviete uviesť skutočný model, verziu a oblasť, ktoré sa za ním nachádzajú, alebo jeho vlastník nezaručí jeho dostupnosť aspoň šesť mesiacov po skončení kurzu | písomne sa obráťte na vlastníka cieľového umiestnenia. Alias alebo rotácia kľúča môžu zmeniť model, ktorý odpovedá, bez akejkoľvek zmeny vo vašom projekte |
| Smerovanie | brána vyberá backend za vás (neprehľadné smerovanie) alebo pri jeho zlyhaní prejde na iný model | vyžiadajte si pravidlá smerovania. Ak je možný backend, ktorého použitie nedokážete overiť, pripojenie odmietnite |
| Hodnotiteľ | akýkoľvek **hodnotiteľ založený na modeli** (model, ktorý hodnotí odpovede iného modelu) pridaný do hodnotiaceho cvičenia je sám dostupný cez pripojenie, ktoré neprejde týmito kontrolami | vlastné hodnotenie v tomto doplnku používa obyčajný Python (presnú zhodu) a nepotrebuje hodnotiteľa. Ak nejakého pridáte, musí zostať dostupný počas tých istých šiestich mesiacov ako hodnotený model |
| Funkcie | laboratórny krok vyžaduje pamäť agenta, ochranné mechanizmy, Foundry IQ, optimalizáciu agenta, generovanie syntetických údajov, zvuk v reálnom čase alebo model na rozhodovanie na základe obrazu | Learn uvádza, že tieto funkcie nie sú podporované pripojenými modelmi. Do kurzu ich nezaraďujte |

> **Samotné úspešné pripojenie neznamená schválenie modelu.** Pripojenie ukazuje, že váš projekt dokáže dosiahnuť určitú službu. Nehovorí vám, ktorý model odpovedá, či bude tento model existovať aj o šesť mesiacov, kto zaň platí ani ktorá kvóta sa uplatňuje. Táto príručka neoverovala spôsob účtovania pripojeného modelu, preto sa obráťte na vlastníka cieľového umiestnenia.

### A4. Otestujte samostatne jednu výzvu a potom nástroj

Nastavte dve premenné prostredia podľa pokynov v [README.md](README.md), krok 3, ale ako model použite referenciu pripojenia:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Pozrite sa na výstup v dvoch samostatných častiach:

1. **Jedna výzva.** Riadok `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` potvrdzuje, že agent uložil vašu referenciu a projekt ju vrátil. Nasledujúce riadky zobrazujú označenú otázku, napríklad `The agent answered 'setup', which counts as: setup`. Ide o jednu otázku, na ktorú sa odpovedalo cez pripojenie.
2. **Zmluva nástroja.** Riadky `Tool call: lookup_lesson(...)` a `The answer contains the lesson path the tool returned: yes` ukazujú, že model požiadal o funkciu, váš kód skontroloval argumenty a spustil ju a model použil výsledok. Model môže odpovedať na jednoduchú výzvu, ale napriek tomu zlyhať pri volaní nástrojov, preto ide o samostatnú kontrolu.

Ak zlyhá ktorákoľvek časť, pripojenie nie je pripravené na použitie v triede. Skript odošle približne tri požiadavky modelu. Learn tiež odporúča vykonať tie isté dve kontroly v Agent Playground na portáli.

### A5. Ak niečo zlyhá, zastavte sa

Skripty vypíšu jednu krátku správu a zastavia sa. Správa sa končí textom „Nebol skúšaný žiadny iný model, pripojenie ani koncový bod.“ Postupujte rovnako: opravte pripojenie alebo vyberte inú schválenú cestu a informujte študentov. Nikdy:

* nenastavujte skript na adresu samotného backendu, pretože tým obídete bránu a všetko, čo vynucuje;
* nekopírujte kľúč z cieľového umiestnenia do skriptu, poznámkového bloku ani premennej prostredia;
* nepreposielajte vlastný prihlasovací token študenta pripojenému modelu ani bráne (Learn na to upozorňuje v prípade nástrojov konajúcich v mene používateľa a žiadny zo skriptov v tejto príručke to nerobí);
* nedovoľte kódu potichu skúšať iný model, keď jeden zlyhá.

Nebolo overené, čo skutočná služba vráti pri odstránenom alebo nedostupnom pripojení. Skripty reagujú na kódy 400, 401, 403, 404 a 429 konkrétnym tipom a pri akomkoľvek inom stave HTTP zobrazia text „Služba odpovedala stavom HTTP ...“ a rovnakú záverečnú vetu.

### A6. Brány a vlastné modely: iba rozšírenia pre inštruktorov

Brána alebo možnosť **priniesť si vlastný model** (používanie modelu, ktorý hostuje niekto iný)nie sú súčasťou cesty študenta. Ak ich pridáte:

* **Overte každý backend** ktorý môže brána použiť: jeho model, verziu a oblasť, či podporuje protokol Responses a či umožňuje volanie nástrojov. Odmietnite neprehľadné smerovanie, automatické prepnutie na záložný model a každý alias, ktorý nedokážete priradiť k pomenovanému backendu.
* Odosielajte úplnú adresu brány používanú za behu, nikdy nie adresu backendu. Pre Responses Learn odporúča použiť základnú adresu URL končiacu na `/openai/v1`, bez názvu nasadenia v ceste a bez `api-version`.
* Nezaraďujte **pripojenia Serverless Model** , ktoré je vo verzii Preview, do kurzu, pokiaľ váš tím toto riziko neschválil.
* Nestavajte laboratórne kroky na funkcii, ktorú pripojené modely nepodporujú (pozrite si posledný riadok v časti A3).

### A7. Čo si zaznamenať

Veďte stručný záznam **mimo úložiska**: dátum, názov projektu (nie jeho koncový bod), názov a zdroj pripojenia, jeho rozsah, vlastníka cieľového umiestnenia, model backendu, verziu a oblasť *podľa údajov vlastníka*, dátum vyradenia, otestovaný protokol, výstup z `03_prompt_agent.py`a to, čo ste neoverili. Nikdy nezaznamenávajte kľúče, tokeny, koncové body, identifikátory nájomníka ani predplatného, ani skutočné správy študentov.

## Časť B: Cvičenie pre študentov (Iba na čítanie)

V tomto cvičení vypíšete obsah svojho projektu a zistíte, ktoré modely sú *natívne* a ktoré sú dostupné cez *pripojenie*. Potrebujete nastavenie podľa pokynov v [README.md](README.md), kroky 1 až 3 (balíky, prihlásenie a premenné prostredia). Tento skript iba číta `FOUNDRY_PROJECT_ENDPOINT`, takže funguje ešte pred výberom nasadenia.

### B1. Uložte skript

Uložte to ako `list_models.py` v tomto priečinku vedľa `foundry_common.py`:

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

Čo skript robí, slovami: prihlási sa pomocou `DefaultAzureCredential` (vašej `az login` relácie), otvorí váš projekt a vykoná dve **čítacie** požiadavky, jednu pre nasadenia a jednu pre pripojenia. Každý zoznam sa nachádza vo vlastnom `try`, takže ak jeden zoznam nie je povolený, stále uvidíte druhý. Vypíše názvy a typy pripojení a *nič iné o nich*: adresa, prihlasovacie údaje a metadáta pripojenia môžu obsahovať tajomstvá a skript od služby nikdy nežiada prihlasovacie údaje.

Tento skript sme raz spustili oproti skutočnému projektu. Odoslal dve `GET` požiadavky a vypísal oba zoznamy. Offline testy ho spúšťajú aj oproti falošnej službe a kontrolujú, že odosiela iba `GET` požiadavky a nikdy nevypíše žiadne tajomstvo.

### B2. Spustenie

```powershell
python list_models.py
```

Nižšie uvedený výstup pochádza z offline simulácie v `tests/`. Názvy sú vymyslené pre test a nepochádzajú zo skutočného projektu. Pri našom živom spustení mal skutočný zoznam rovnaké stĺpce: jedno natívne nasadenie s modelom, verziou a `GlobalStandard` typom a prázdny zoznam pripojení.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Čítanie výstupu

* **názov** je to, čo váš kód vloží do `FOUNDRY_MODEL_DEPLOYMENT` pri natívnom nasadení.
* **model** a **verzia** sú údaje, ktoré váš projekt uvádza ako podklad tohto názvu. `not reported` znamená, že projekt údaj neuviedol, čo nie je to isté ako „nič“.
* **typ nasadenia** uvádza spôsob hostovania a účtovania nasadenia. `Standard` a `GlobalStandard` sú príklady.
* **pripojenie** je `none (native)` pri natívnom nasadení. Názov znamená, že nasadenie pochádza cez toto pripojenie.
* **Pripojenia** zobrazujú iba názov a typ. Zoznam neuvádza, ktoré modely pripojenie sprístupňuje. Opýtajte sa svojho inštruktora alebo otvorte **Modely > Pripojenia** na portáli.

Dva výsledky sú platné, nejde o chyby:

* `could not list: Sign-in or permission problem ...` znamená, že vaša rola nemusí mať povolené čítanie tohto zoznamu. Do tabuľky nižšie napíšte „bez povolenia“ a pokračujte. (Oba zoznamy fungovali pri našom živom spustení, ale účet mal širšie roly než Foundry User, takže to, ktoré roly môžu vypisovať nasadenia alebo pripojenia, NIE JE OVERENÉ.)
* Prázdny zoznam pripojení znamená, že váš projekt nemá žiadne pripojenia.

Každá chyba služby, ktorú tieto skripty vysvetľujú, končí vetou `No other model, connection or endpoint was tried.` Niektoré z týchto správ spomínajú `FOUNDRY_MODEL_DEPLOYMENT`, čo tento skript nepoužíva. Túto časť tu ignorujte.

### B4. Vyplňte tabuľku a odpovedzte

Skopírujte túto tabuľku a vyplňte jeden riadok pre každé nasadenie, ktoré ste videli:

| Názov | Natívne alebo pripojené? | Čo by som vložil do `FOUNDRY_MODEL_DEPLOYMENT` | Kto vlastní model? |
|---|---|---|---|
| | | | |

Potom odpovedzte vlastnými slovami:

1. Ktoré nasadenia sú natívne a ako to zistíte?
2. Uvádza niektoré nasadenie názov pripojenia? Čo vám to hovorí o tom, kde beží jeho model?
3. Pre každú z týchto dvoch ciest, aký presný reťazec by ste nastavili v `FOUNDRY_MODEL_DEPLOYMENT`, a odkiaľ by ste získali jednotlivé časti?
4. Kto vlastní model, ktorý je za pripojením? Uveďte dve veci, ktoré by tento vlastník mohol urobiť a ktoré by ste zo svojej strany nespozorovali.

### B5. Predpovedzte, nespúšťajte

Nastavíte `FOUNDRY_MODEL_DEPLOYMENT` na odkaz na pripojenie a potom spustíte `01_first_response.py`. Čo skript vypíše *predtým,* ako odošle výzvu? Ktorú požiadavku **ne** odošle? Čo sa stane, ak služba tento odkaz odmietne? Zapíšte si svoju predpoveď a potom ju porovnajte s kľúčom odpovedí.

### Kľúč odpovedí pre inštruktorov

| Otázka | Odpoveď |
|---|---|
| B4.1 | Riadky, v ktorých stĺpec pripojenia uvádza `none (native)` |
| B4.2 | Pomenované pripojenie znamená, že nasadenie pochádza cez toto pripojenie, takže model beží v cieľovom umiestnení, nie vo vašom prostriedku. Prázdny výsledok nič nedokazuje: neoverili sme, že služba uvádza pripojené modely týmto spôsobom |
| B4.3 | Natívne: `<your-deployment-name>`. Pripojenie: `<connection-name>/<model-name>`. Názov modelu alebo alias brány získate od inštruktora alebo z **Modely > Pripojenia** na portáli, pretože výpis ho neuvádza |
| B4.4 | Vlastník cieľového umiestnenia. Mohol by odstrániť nasadenie, zmeniť kľúč, odobrať projektu prístup, presmerovať alias na iný model alebo vyradiť model. Odmietnutá požiadavka sa zobrazí ako chyba, ale tiché presmerovanie aliasu na iný model nie, preto A3 žiada o písomné potvrdenie backendu |
| B5 | Vypíše poznámku „`FOUNDRY_MODEL_DEPLOYMENT` vyzerá ako pripojenie projektu ('<connection-name>/<model-name>')“, nie názov nasadenia, takže ho tento skript nevyhľadá ...“. Odošle **žiadne** vyhľadanie nasadenia. Potom odošle výzvu s odkazom ako modelom. Ak ho služba odmietne, skript vypíše vysvetlenú chybu a skončí; uvedie, že sa nepokúsil o žiadny iný model, pripojenie ani koncový bod. Pri našom živom spustení bol vymyslený odkaz odmietnutý s HTTP 400 (pripojenie sa nenašlo), čo ukazuje, že služba číta časť pred lomkou ako názov pripojenia. Skutočné pripojenie sme netestovali |

## Čo táto príručka neoverila

| Neoverené | Prečo je to dôležité |
|---|---|
| To, že trasa Responses na koncovom bode projektu prijíma skutočné `<connection-name>/<model-name>` pri priamom volaní (`01_first_response.py`) | náš projekt nemal žiadne pripojenie. Vymyslený odkaz bol interpretovaný ako názov pripojenia a odmietnutý (HTTP 400), a to pri tejto priamej trase aj pri vyvolaní agenta (`03_prompt_agent.py`). `03_prompt_agent.py` a `04_agent_framework.py` ukladajú odkaz v agentovi, čo je zdokumentovaný spôsob použitia |
| To, že nasadenie pochádzajúce cez pripojenie uvádza v zozname názov pripojenia | súprava SDK má pole `connection_name` , ale skutočný zoznam, ktorý sme videli, neobsahoval žiadne pripojené nasadenie |
| Skutočný stavový kód pre odstránené alebo nedostupné pripojenie | vymyslené pripojenie vyvolalo HTTP 400. Skripty bezpečne spracujú skutočné pripojenie, ktoré bolo odstránené alebo je nedostupné, presná nápoveda sa však môže líšiť |
| Ktoré roly môžu vypisovať nasadenia a pripojenia | Časť B môže zobrazovať `could not list` |
| Ako sa účtuje používanie pripojeného modelu a ktorá kvóta sa uplatňuje | opýtajte sa vlastníka cieľového umiestnenia |
| Ktorú rolu musí cieľové umiestnenie udeliť spravovanej identite projektu | stránka Learn ju neuvádza |

## Referencie

* [Pripojené modely pre agentov (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Riadenie prístupu na základe rolí pre Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Harmonogram vyraďovania modelov (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Ktorú súpravu SDK a koncový bod použiť (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Späť do súboru README doplnku](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->