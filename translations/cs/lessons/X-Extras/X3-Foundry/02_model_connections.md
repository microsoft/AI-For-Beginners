# Propojení modelů: nativní nasazení, nebo připojení k jinému modelu?

> **Ověřeno za běhu oproti projektu Foundry s nasazením GlobalStandard gpt-5.4-mini, 2026-12-11**, pouze pro část B: skript pro výpis se jednou skutečně spustil. **Nebylo ověřeno za běhu:** Část A (příručka pro instruktora a postup v portálu), skutečné připojení k projektu a pouze role Foundry User. Viz [README.md](README.md) kvůli celému doplňkovému cvičení a konec této příručky kvůli tomu, co zůstává neověřené.

Vítejte! Každá laboratorní úloha v této složce odesílá text do **modelu** běžícího v cloudu. Váš kód nikdy neříká „použij tento soubor modelu“. Uvádí název něčeho, co existuje ve vašem projektu Foundry, a projekt zařídí zbytek. Tato příručka vysvětluje dva druhy názvů, které můžete použít, a pomůže vám rozhodnout, který z nich je pro výuku bezpečný.

Má dvě části:

* **Část A** je určena *instruktorovi*: osobě, která připravuje projekt Foundry a rozhoduje, které modely může třída používat.
* **Část B** je určena *studentovi*: krátké **cvičení pouze pro čtení** . Uvádí, co váš projekt obsahuje, abyste dokázali rozlišit dva druhy názvů. Nic nemění.

Část B si můžete přečíst, aniž byste prošli část A, a nemusíte spouštět žádný skript, abyste se z této stránky něco dozvěděli.

## Dva způsoby, jak se model dostane k vašemu kódu

Několik pojmů, které tato příručka používá:

| Pojem | Co zde znamená |
|---|---|
| **nasazení** | pojmenovaná kopie modelu připravená k použití v prostředku Foundry vašeho projektu. Váš kód používá *název*, nasazení, který někdo zvolil, nikoli vlastní název modelu |
| **připojení** | odkaz uložený ve vašem projektu na něco mimo něj, například na model, který je již nasazen v jiném prostředku Foundry, v prostředku Azure OpenAI nebo za bránou. Projekt uchovává adresu a přihlašovací údaje, takže váš kód nemusí znát |
| **rozsah** | kdo může připojení používat: pouze jeden projekt (*rozsah projektu*)nebo každý projekt ve stejném prostředku (*rozsah prostředku*) |
| **backend** | služba, která ve skutečnosti provozuje model dostupný pod určitým názvem |
| **brána** | služba před jedním nebo více backendy, která jim poskytuje jedinou adresu. Jedním z příkladů je Azure API Management |
| **alias** | název, který brána přiřadí modelu, ke kterému směruje požadavky. Brána rozhoduje, který backend za aliasem odpoví |
| **spravovaná identita** | identita, kterou Azure přidělí vašemu projektu, aby mohl volat jiné služby Azure bez hesla nebo klíče |
| **pouze pro čtení** | načítá informace a nic nemění |

Toto doplňkové cvičení představuje dvě cesty vedle sebe:

| | Nativní nasazení | Připojení k projektu |
|---|---|---|
| Co to je | model nasazený v prostředku Foundry vašeho projektu | odkaz na model, který je již nasazen někde jinde |
| Co nastavíte v `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. U brány je `<model-name>` alias vybraný pro připojení |
| `01_first_response.py` | vyhledá nasazení (pouze pro čtení), vypíše jeho model, verzi a typ nasazení a potom položí jednu otázku | vypíše poznámku, přeskočí vyhledání a přesto položí otázku. Pokud ji služba odmítne, skript se zastaví a zobrazí tuto odpověď |
| `03_prompt_agent.py` a `04_agent_framework.py` | uloží název do agenta a přečte jej zpět: „používá nasazení modelu ‚...‘“ | uloží odkaz a přečte jej zpět: „používá připojení k projektu ‚...‘“ (model ‚...‘)" |
| Kdo odpovídá za celý životní cyklus modelu | vlastník vašeho prostředku Foundry | vlastník cílového umístění, kterým může být jiná osoba nebo tým |
| Co se může změnit, aniž byste cokoli udělali | kvóta a datum ukončení podpory modelu | tyto dvě věci a také změněný klíč, odebrané oprávnění, odstraněné nasazení nebo alias, který nyní odkazuje na jiný model |

Learn označuje druhou cestu jako *připojený model* (dříve se používalo označení *model připojený správcem*). Existují i jiné druhy připojení, například připojení k vyhledávací službě, která s touto příručkou nijak nesouvisí.

## Část A: Příručka pro instruktora

Než třídě řeknete, aby použila připojení, přečtěte si tuto část. Pokud chcete použít pouze nativní cestu, přejděte k části B.

### A1. Začněte nativním nasazením

Pokud k tomu nemáte důvod, použijte nativní nasazení. Připojení stojí za práci navíc, když je model, který potřebujete, *již* nasazen jinde, například v prostředku Azure OpenAI, který vaše organizace již provozuje, nebo za bránou, kterou vaše organizace spravuje. Nativní nasazení je jednodušší a máte kontrolu nad celým jeho životním cyklem.

### A2. Vytvoření připojení (Pouze pro instruktory)

**Studentský skript nikdy nesmí vytvořit ani změnit připojení**, a školní poznámkový blok nikdy nesmí konfigurovat sdílenou infrastrukturu. Za připojení odpovídají lidé spravující projekt a cílové umístění. Vytvořte jej na portálu Foundry (názvy nabídek se mění, proto pokud se ty vaše liší, postupujte podle stránky Learn v části Reference):

1. Přihlaste se na <https://ai.azure.com> a ujistěte se, že je zapnutý přepínač **New Foundry** .
2. Otevřete projekt a vyberte **Connections**. (**Models > Connections** zobrazí připojení k modelům.)
3. Vyberte **Add connection**, a potom **Model**.
4. Vyberte zdroj. Pro výuku tato příručka pokrývá zdroje **Microsoft Foundry**, **Azure OpenAI** a **AI Gateway** . Zdroj **OpenAI** – (adresa kompatibilní s OpenAI a klíč) – a zdroj **Serverless Model (ve verzi preview)** zde nejsou výchozí volbou.
5. Vyberte **nejmenší potřebný rozsah**. Použijte *rozsah projektu*, , aby připojení mohl používat pouze projekt dané třídy. Připojení s *rozsahem prostředku* je dostupné všem projektům v daném prostředku, což může zahrnovat i jiné třídy.
6. Vyberte **pouze modely nebo aliasy, které třída potřebuje.** Learn požaduje „alespoň jeden model nebo alias, který podporuje protokol a nástroje vašeho agenta“. Pro toto doplňkové cvičení to znamená protokol Responses a volání nástroje (funkce) .
7. Udělte spravované identitě svého projektu přístup k cílovému umístění. Požádejte vlastníka cílového umístění o **roli s minimálními oprávněními, která povoluje pouze volání modelu**, nikdy ne roli Owner ani Contributor. Stránka Learn pro tento krok neuvádí název role, proto jej neuvádí ani tato příručka.

Pokud máte na výběr, upřednostněte Microsoft Entra ID (spravovanou identitu projektu) před klíčem. Klíč obchází kontroly rolí a je to další tajný údaj, který je třeba chránit. Pokud připojení obsahuje klíč, ponechte jej tam: nekopírujte ho do skriptu, poznámkového bloku, `.env` souboru ani tohoto úložiště.

### A3. Rozhodněte, zda připojení přijmout

Zkontrolujte každý řádek. Pokud některá kontrola neprojde, **připojení odmítněte**.

| Kontrola | Odmítněte ho, když | Jak to zjistíte |
|---|---|---|
| Rozsah | je širší než pro danou třídu (jde o připojení s rozsahem prostředku, které mohou používat jiné projekty v tomto prostředku)nebo se nachází v jiném projektu, než je projekt studentů | portál zobrazuje rozsah. Otevřete připojení z projektu studentů |
| Cíl | projekt nemůže dosáhnout cílového umístění nebo jeho vlastník neudělil spravované identitě přístup | testovací výzva v části A4 selže s hlášením o přihlášení, oprávnění nebo nenalezeném prostředku. Nesnažte se problém „opravit“ klíčem, který vám nebyl předán |
| Protokol | vybraný model nebo alias nepodporuje protokol **Responses** používaný laboratorními úlohami nebo nepodporuje volání nástrojů | Vlastní kontrola v Learn: odešlete základní výzvu a potom otestujte volání nástroje (A4). U brány končí základní adresa URL na `/openai/v1`, v cestě není název nasazení a není zde ani `api-version` |
| Backend | nedokážete určit skutečný model, verzi a oblast, které za ním stojí, nebo jeho vlastník nezaručí, že bude dostupný alespoň šest měsíců po skončení výuky | požádejte vlastníka cílového umístění o písemné potvrzení. Alias nebo změněný klíč může změnit odpověď, aniž by se ve vašem projektu cokoli změnilo |
| Směrování | brána za vás vybírá backend (neprůhledné směrování) nebo při selhání jednoho modelu přejde na jiný | požádejte o pravidla směrování. Pokud může být použit backend, jehož použití nedokážete vyloučit, připojení odmítněte |
| Hodnocení | hodnoticí **modelový hodnoticí nástroj** (model, který hodnotí odpovědi jiného modelu) používaný v tomto doplňkovém cvičení je sám dostupný prostřednictvím připojení, které těmito kontrolami neprojde | vlastní bodování tohoto doplňkového cvičení je napsané v běžném Pythonu (přesná shoda) a nevyžaduje hodnoticí model. Pokud nějaký přidáte, musí zůstat dostupný po stejných šest měsíců jako hodnocený model |
| Funkce | laboratorní krok vyžaduje paměť agenta, ochranná opatření, Foundry IQ, optimalizaci agentů, generování syntetických dat, zvuk v reálném čase nebo model pro rozhodování na základě obrazu | Learn uvádí, že tyto funkce připojené modely nepodporují. Do výuky je nezařazujte |

> **Samotné úspěšné připojení neznamená schválení modelu.** Připojení ukazuje, že váš projekt může k něčemu přistupovat. Neříká vám, který model odpovídá, zda bude tento model existovat i za šest měsíců, kdo za něj platí ani která kvóta se uplatní. Tato příručka neověřovala, jak se účtuje připojený model, proto se zeptejte vlastníka cílového umístění.

### A4. Otestujte samostatně jednu výzvu a potom nástroj

Nastavte dvě proměnné prostředí podle pokynů v [README.md](README.md), krok 3, ale jako model použijte referenci na připojení:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Podívejte se na výstup ve dvou samostatných částech:

1. **Jedna výzva.** Řádek `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` ukazuje, že agent uložil vaši referenci a projekt ji vrátil zpět. Následující řádky zobrazují označenou otázku, například `The agent answered 'setup', which counts as: setup`. To je jedna výzva zodpovězená prostřednictvím připojení.
2. **Kontrakt nástroje.** Řádky `Tool call: lookup_lesson(...)` a `The answer contains the lesson path the tool returned: yes` ukazují, že model požádal o funkci, váš kód zkontroloval argumenty a spustil ji a model použil výsledek. Model může odpovědět na běžnou výzvu, a přesto selhat při volání nástrojů, proto jde o samostatnou kontrolu.

Pokud selže kterákoli část, připojení není pro výuku připravené. Skript odešle přibližně tři požadavky na model. Learn pro stejné dvě kontroly doporučuje také Agent Playground na portálu.

### A5. Pokud něco selže, zastavte se

Skripty vypíší jednu krátkou zprávu a zastaví se. Zpráva končí větou „Nebyl zkoušen žádný jiný model, připojení ani koncový bod.“ Postupujte stejně: opravte připojení nebo zvolte jinou schválenou cestu a informujte studenty. Nikdy:

* nenastavujte skript na adresu samotného backendu, protože tím obejdete bránu a vše, co vynucuje;
* nekopírujte klíč z cílového umístění do skriptu, poznámkového bloku ani proměnné prostředí;
* nepředávejte připojenému modelu ani bráně přihlašovací token studenta (Learn před tím varuje u nástrojů, které jednají jménem uživatele; žádný ze zde uvedených skriptů to nedělá);
* nedovolte kódu, aby při selhání tiše zkusil jiný model.

Není ověřeno, co skutečná služba vrací pro odstraněné nebo nedostupné připojení. Skripty zobrazují pro odpovědi 400, 401, 403, 404 a 429 konkrétní nápovědu a pro jakýkoli jiný stav HTTP zprávu „Služba odpověděla stavem HTTP ...“ zakončenou stejnou závěrečnou větou.

### A6. Brány a vlastní modely: pouze rozšíření pro instruktory

Brána nebo **použití vlastního modelu** (tedy modelu hostovaného někým jiným)nepatří do studentské části. Pokud ji rozšíříte:

* **Ověřte každý backend** který může brána použít: jeho model, verzi a oblast, zda podporuje protokol Responses a zda umožňuje volání nástrojů. Odmítněte neprůhledné směrování, automatické přepnutí na jiný model a každý alias, který nedokážete přiřadit ke konkrétnímu backendu.
* Odesílejte úplnou běhovou adresu brány, nikdy ne adresu backendu. Pro Responses Learn uvádí, že se má použít základní adresa URL končící na `/openai/v1`, bez názvu nasazení v cestě a bez `api-version`.
* Nezařazujte **Serverless Model** připojení, která jsou ve verzi preview, do výuky, pokud se váš tým s tímto rizikem výslovně nesmířil.
* Nestavte laboratorní kroky na funkci, kterou připojené modely nepodporují (viz poslední řádek části A3).

### A7. Co zaznamenat

Veďte stručný záznam **mimo úložiště**: data, názvu projektu (nikoli jeho koncového bodu), názvu, zdroje a rozsahu připojení, vlastníka cílového umístění, modelu, verze a oblasti backendu *podle sdělení vlastníka*, data ukončení podpory, otestovaného protokolu, výstupu `03_prompt_agent.py`a toho, co jste neověřili. Nikdy nezaznamenávejte klíče, tokeny, koncové body, ID tenanta nebo předplatného ani skutečné zprávy studentů.

## Část B: Cvičení pro studenty (Pouze pro čtení)

V tomto cvičení vypíšete, co váš projekt obsahuje, a zjistíte, které modely jsou *nativní* a které jsou dostupné prostřednictvím *připojení*. Potřebujete nastavení z [README.md](README.md), kroky 1 až 3 (balíčky, přihlášení a proměnné prostředí). Tento skript pouze čte `FOUNDRY_PROJECT_ENDPOINT`, takže funguje ještě před výběrem nasazení.

### B1. Uložení skriptu

Uložte jako `list_models.py` do této složky vedle `foundry_common.py`:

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

Co skript dělá, slovně: přihlásí se pomocí `DefaultAzureCredential` (vaší `az login` relace), otevře váš projekt a provede dva **čtecí** požadavky, jeden na nasazení a jeden na připojení. Každý seznam je uložen ve vlastním `try`, takže pokud není povoleno číst jeden seznam, stále uvidíte ten druhý. Vypíše názvy a typy připojení a *nic dalšího o nich*: adresa, přihlašovací údaje a metadata připojení mohou obsahovat tajné údaje a skript si od služby nikdy nevyžádá přihlašovací údaje.

Tento skript jsme jednou spustili v reálném projektu. Odeslal dva `GET` požadavky a vypsal oba seznamy. Offline testy ho také spouštějí proti falešné službě a ověřují, že odesílá pouze `GET` požadavky a nikdy nevypíše žádný tajný údaj.

### B2. Spuštění

```powershell
python list_models.py
```

Níže uvedený výstup pochází z offline simulace v `tests/`. Názvy jsou pro účely testu vymyšlené a nepocházejí z reálného projektu. Při našem živém testu měl skutečný seznam stejné sloupce: jedno nativní nasazení s modelem, verzí a `GlobalStandard` typem a prázdný seznam připojení.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Čtení výstupu

* **název** je to, co váš kód zadá do `FOUNDRY_MODEL_DEPLOYMENT` u nativního nasazení.
* **model** a **verze** označují, co se podle vašeho projektu skrývá za tímto názvem. `not reported` znamená, že to projekt neuvedl, což není totéž jako „nic“.
* **typ nasazení** říká, jak je nasazení hostováno a účtováno. `Standard` a `GlobalStandard` jsou příklady.
* **připojení** je `none (native)` u nativního nasazení. Název znamená, že nasazení je dostupné prostřednictvím tohoto připojení.
* **Připojení** zobrazují pouze název a typ. Seznam neukazuje, které modely dané připojení zpřístupňuje. Zeptejte se svého vyučujícího nebo otevřete **Modely > Připojení** na portálu.

Dva výsledky jsou platné a nejde o chyby:

* `could not list: Sign-in or permission problem ...` znamená, že vaše role nemusí mít oprávnění tento seznam číst. Do tabulky níže napište „bez oprávnění“ a pokračujte dál. (V našem živém testu fungovaly oba seznamy, ale účet měl širší role než Foundry User, takže NENÍ OVĚŘENO, které role mohou zobrazovat seznamy nasazení nebo připojení.)
* Prázdný seznam připojení znamená, že váš projekt nemá žádná připojení.

Každá chyba služby, kterou tyto skripty vysvětlují, končí větou `No other model, connection or endpoint was tried.` Některé z těchto zpráv zmiňují `FOUNDRY_MODEL_DEPLOYMENT`, které tento skript nepoužívá. Tuto část zde ignorujte.

### B4. Vyplňte tabulku a odpovězte

Zkopírujte tuto tabulku a vyplňte jeden řádek pro každé nasazení, které jste viděli:

| Název | Nativní, nebo připojené? | Co bych zadal(a) do `FOUNDRY_MODEL_DEPLOYMENT` | Kdo vlastní model? |
|---|---|---|---|
| | | | |

Pak odpovězte vlastními slovy:

1. Která nasazení jsou nativní a jak to poznáte?
2. Odkazuje název některého nasazení na připojení? Co vám to říká o tom, kde model běží?
3. Jaký přesný řetězec byste nastavili pro každou z těchto dvou cest v `FOUNDRY_MODEL_DEPLOYMENT`, a kde byste získali jednotlivé části?
4. Kdo vlastní model, který je za připojením? Uveďte dvě věci, které by tento vlastník mohl udělat, aniž byste si toho na své straně všimli.

### B5. Předvídejte, nespouštějte

Nastavíte `FOUNDRY_MODEL_DEPLOYMENT` na odkaz na připojení a poté spustíte `01_first_response.py`. Co skript vypíše *před* odesláním výzvy? Který požadavek **ne** odešle? Co se stane, pokud služba odkaz odmítne? Zapište si svou předpověď a pak ji porovnejte s klíčem odpovědí.

### Klíč odpovědí pro vyučující

| Otázka | Odpověď |
|---|---|
| B4.1 | Řádky, ve kterých je ve sloupci Připojení uvedeno `none (native)` |
| B4.2 | Pojmenované připojení znamená, že nasazení je dostupné prostřednictvím tohoto připojení, takže model běží v cílovém prostředí, nikoli ve vašem prostředku. Prázdný výsledek nic nedokazuje: neověřili jsme, zda služba tímto způsobem uvádí připojené modely |
| B4.3 | Nativní: `<your-deployment-name>`. Připojení: `<connection-name>/<model-name>`. Název modelu nebo alias brány získáte od vyučujícího nebo z části **Modely > Připojení** na portálu, protože výpis tuto informaci neuvádí |
| B4.4 | Vlastník cílového prostředí. Mohl by nasazení odstranit, změnit klíč, odebrat projektu přístup, přesměrovat alias na jiný model nebo model vyřadit. Odmítnutý požadavek se projeví jako chyba, ale pokud alias bez upozornění začne odkazovat na jiný model, nepoznáte to. Proto A3 požaduje písemné potvrzení backendu |
| B5 | Vypíše poznámku „`FOUNDRY_MODEL_DEPLOYMENT` vypadá jako připojení projektu ('<connection-name>/<model-name>')“, nikoli název nasazení, takže ho tento skript nevyhledá ...“. Odešle **žádné** vyhledání nasazení. Poté odešle výzvu s tímto odkazem jako modelem. Pokud jej služba odmítne, skript vypíše vysvětlenou chybu, skončí a uvede, že nebyl vyzkoušen žádný jiný model, připojení ani koncový bod. Při našem živém testu byl vymyšlený odkaz odmítnut s kódem HTTP 400 (connection not found), což ukazuje, že služba čte část před lomítkem jako název připojení. Skutečné připojení jsme netestovali |

## Co tento průvodce neověřil

| Neověřeno | Proč na tom záleží |
|---|---|
| To, zda trasa Responses na koncovém bodě projektu přijímá skutečný `<connection-name>/<model-name>` při přímém volání (`01_first_response.py`) | náš projekt neměl žádné připojení. Vymyšlený odkaz byl rozpoznán jako název připojení a odmítnut (HTTP 400), a to jak při použití této přímé trasy, tak při vyvolání agenta (`03_prompt_agent.py`). `03_prompt_agent.py` a `04_agent_framework.py` uložit odkaz do agenta, což je dokumentovaný způsob použití |
| To, zda nasazení dostupné prostřednictvím připojení uvádí v seznamu název svého připojení | SDK má pole `connection_name` , ale ve skutečném seznamu, který jsme viděli, nebylo žádné připojené nasazení |
| Skutečný stavový kód pro odstraněné nebo nedostupné připojení | vymyšlené připojení vrátilo HTTP 400. Pokud bylo skutečné připojení odstraněno nebo je nedostupné, skripty tuto situaci bezpečně ošetří, ale přesné upozornění se může lišit |
| Které role mohou zobrazovat seznamy nasazení a připojení | Část B může zobrazit `could not list` |
| Jak se účtuje využití připojeného modelu a která kvóta se uplatňuje | zeptejte se vlastníka cílového prostředí |
| Kterou roli musí cílové prostředí udělit spravované identitě projektu | stránka Learn žádnou neuvádí |

## Odkazy

* [Připojené modely pro agenty (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Řízení přístupu na základě rolí pro Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Plán vyřazování modelů (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Kterou sadu SDK a koncový bod použít (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Zpět do souboru README doplňku](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->