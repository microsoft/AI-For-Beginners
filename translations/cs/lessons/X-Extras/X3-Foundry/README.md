# Používání Microsoft Foundry v cloudu (Volitelný doplněk)

> **Ověřeno živě v projektu Foundry s nasazením GlobalStandard gpt-5.4-mini, 11. 12. 2026**, pouze s nativním nasazením. **Neověřeno živě:** připojení k projektům, jiné modely, role Foundry User jako jediná role, limity HTTP 429, chybně vytvořené argumenty nástrojů a jakýkoli systém kromě Windows s Pythonem 3.13 (viz [Co jsme testovali a co ne](#what-we-tested-and-what-we-did-not)).
>
> **Tento doplněk vyžaduje předplatné Azure a může být zpoplatněn** (viz [Náklady](#cost)). Pokud předplatné nemáte, začněte s [Foundry Local](../X2-FoundryLocal/README.md), které spouští model na vašem počítači bez nutnosti účtu.

Vítejte! Ve většině kurzu běží váš kód na vašem počítači. Tento volitelný doplněk ukazuje, co se změní, když model běží v **cloudu**, v rámci **projektu Microsoft Foundry** ve vašem vlastnictví nebo ve vlastnictví vašeho vyučujícího. Odešlete první požadavek, zjistíte, jak se modely připojují k projektu, vytvoříte a zavoláte jednoduchého **agenta s promptem**, a potom spustíte stejných 20 otázek k označování dvěma způsoby pomocí **Microsoft Agent Framework**, abyste mohli tyto způsoby porovnat podle jednotných kritérií.

Žádná z ostatních lekcí na této nezávisí, takže ji můžete přeskočit a vrátit se k ní, kdykoli budete chtít.

| Část | Soubor | Co uděláte |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Zjistíte, který model se skrývá za názvem vašeho nasazení, a odešlete jeden krátký, smyšlený prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Seznámíte se se dvěma způsoby, jak se model připojuje k projektu, a zjistíte, co váš projekt obsahuje (pouze pro čtení) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Vytvoříte verzovaného agenta s promptem pod dočasným názvem, zavoláte ho a odstraníte |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Spustíte stejné otázky podle stejných kritérií dvěma způsoby pomocí Agent Framework a porovnáte je |
| 5 (volitelné) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Spustíte stejné otázky s malou textovou **schopností agenta**, i bez ní a zjistíte, kdy ji model načte |

## Co se naučíte

* Co je projekt Foundry, koncový bod projektu a nasazení modelu
* Jak se přihlásit pomocí Microsoft Entra ID místo klíče API a jakou roli potřebujete
* Jak odeslat požadavek rozhraní Responses API pomocí sady Azure AI Projects SDK a jak ověřit, který model se skutečně skrývá za názvem nasazení
* Rozdíl mezi nativním nasazením a připojením projektu k modelu v jiném prostředku
* Jak vytvořit, zavolat a odstranit verzovaného agenta s promptem
* Jak se agent vlastněný aplikací liší od agenta spravovaného službou, při použití stejného úkolu a stejných kritérií
* Jak hodnotit odpovědi podle jednotných kritérií, uvádět jmenovatel a ručně zkontrolovat jednu chybu
* Co je schopnost agenta, jak se krok za krokem dostane k modelu a jak ji zkontrolovat, než jí začnete důvěřovat (volitelná část 5)
* Kolik může stát první požadavek, spuštění agenta a celá lekce, ještě než je spustíte

## Co je Microsoft Foundry?

**Microsoft Foundry** je cloudová platforma Microsoftu pro vytváření aplikací a agentů s umělou inteligencí. Práci organizujete v **projektu**. Projekt obsahuje vaše **nasazení modelů**, agenty a připojení k dalším prostředkům a má jednu webovou adresu, **koncový bod projektu**. Váš kód se přihlašuje pomocí **Microsoft Entra ID**, přihlašovací služby, která chrání váš účet Azure; služba určuje, co smí váš účet dělat, prostřednictvím **role**.

Několik pojmů, které tento doplněk používá:

| Pojem | Co zde znamená |
|---|---|
| Projekt Foundry | pracovní prostor v předplatném Azure, který obsahuje vaše nasazení, agenty a připojení |
| koncový bod projektu | webová adresa vašeho projektu ve tvaru `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Není tajná, ale nezveřejňujte ji |
| nasazení modelu | pojmenovaná kopie modelu, kterou může váš projekt volat. Její název vybírá ten, kdo ji vytvoří, takže název nasazení je přezdívka, nikoli důkaz toho, o jaký model jde |
| Responses API | formát požadavku, který skripty používají k odeslání promptu a získání odpovědi. Na koncovém bodě projektu je kompatibilní s OpenAI Responses API |
| Microsoft Entra ID | přihlašovací služba Microsoftu. Přihlásíte se jednou pomocí `az login`a skripty toto přihlášení znovu použijí. Nepoužívá se žádný klíč API |
| role | soubor oprávnění v Azure. Role s nejmenšími potřebnými oprávněními pro tento doplněk je **Foundry User** (viz [Potřebná role](#the-role-you-need-foundry-user)) |
| token | malý kousek textu, zhruba krátké slovo nebo jeho část. Modely tokeny čtou a zapisují a služba obvykle účtuje podle jejich počtu |
| agent s promptem | model, pokyny a volitelné nástroje uložené v projektu pod názvem a číslem verze |
| nástroj | běžná funkce, jejíž spuštění může model *požádat* váš kód. Zde jde o vyhledávání lekce kurzu pouze pro čtení |
| Microsoft Agent Framework | knihovna Microsoftu s otevřeným zdrojovým kódem pro vytváření agentů v Pythonu a .NET. Tento doplněk používá její balíček pro Python |

Název Foundry se v průběhu času měnil. Na starších stránkách a snímcích obrazovky může být uvedeno *Azure AI Foundry* nebo *Azure AI Studio*, a změnily se také názvy rolí. Portál Foundry obsahuje přepínač **New Foundry** . Zapněte ho, protože níže uvedené kroky se týkají nového portálu.

## Foundry Local, nebo hostovaný projekt Foundry?

Obě možnosti používají slovo *Foundry*, , ale jde o různé věci. Foundry Local spouští model na vašem počítači. Hostovaný projekt Foundry ho spouští v cloudu.

| | Foundry Local ([druhý doplněk](../X2-FoundryLocal/README.md)) | Hostovaný projekt Foundry (tento doplněk) |
|---|---|---|
| Kde model běží | na vašem počítači | v cloudu, v oblasti Azure, kde je vaše nasazení |
| Co potřebujete | žádný účet, klíč ani platbu | předplatné Azure, projekt Foundry, nasazení modelu a roli |
| Náklady | za službu žádné. Využívá procesor a disk vašeho počítače | obvykle se účtuje podle počtu tokenů, takže každé spuštění něco stojí |
| Přihlášení | žádné | Microsoft Entra ID (`az login`) |
| Který model | ten, který vyberete a stáhnete | ten, který se skrývá za názvem vašeho nasazení. Název není totožnost, proto skript 01 načte skutečný model |
| Kam putuje váš text | prompty a odpovědi se zpracovávají na vašem počítači | vaše prompty se odesílají službě. Používejte pouze smyšlená data nebo data, k jejichž použití máte souhlas |
| Kdo zajišťuje dostupnost modelu | vy, jako soubor na svém disku | služba a vlastník nasazení. Modely se vyřazují podle zveřejněného harmonogramu |
| Co se může pokazit | velké stahování, pomalý počítač | potíže s přihlášením nebo rolí, omezení kvóty (HTTP 429), chybějící nebo vyřazené nasazení, neočekávaný účet |
| Vhodné pro | učení bez účtu | sdílený třídní projekt, agenty ukládané službou a procvičování návyků potřebných pro skutečné projekty |

Pokud s tím vším začínáte, nejprve projděte [doplněk Foundry Local](../X2-FoundryLocal/README.md) . Je to první krok: nevyžaduje předplatné a naučí vás postupy hodnocení, které tento doplněk znovu používá.

Hostovaný model lze také volat přímo přes adresu prostředku Azure, který ho obsahuje, bez použití projektu. Tato možnost nemá agenty, vyhodnocování ani nástroje platformy Foundry, proto ji tento doplněk nepoužívá a neotestovali jsme ji.

## Kdo co vlastní?

Skript 01 představuje nejjednodušší případ: váš kód odešle prompt přímo do nasazení v projektu a neukládá se nic kromě odpovědi (viz [Náklady](#cost)). Skripty 03 a 04 přidávají *agenty*, a slovo *agent* může znamenat dvě různé věci. Než spustíte skript 04, prostudujte si tuto tabulku:

| | Způsob 1: vlastněný aplikací (`Agent` + `FoundryChatClient`) | Způsob 2: spravovaný službou (`FoundryAgent`) |
|---|---|---|
| Co to je | objekt `Agent` existující v procesu Pythonu, který volá vaše nasazení | klient agenta uloženého ve vašem projektu a určeného názvem a číslem verze |
| Kdo vlastní pokyny a kritéria | váš skript | uložená verze agenta (skript 04 vytvoří dočasného agenta ze stejného textu) |
| Kdo deklaruje nástroj | váš skript | uložená verze agenta |
| Kdo spouští funkci | váš skript | váš skript. Služba nikdy nespouští `lookup_lesson`; požádá váš kód o její spuštění |
| Který model | nasazení uvedené v položce `FOUNDRY_MODEL_DEPLOYMENT` | model (nebo připojení) uložené ve verzi agenta. Agent Framework pro tento způsob nepřebírá žádné nastavení modelu |
| Co se ukládá do vašeho projektu | odpovědi, které se ve výchozím nastavení uchovávají 30 dní | agent a jeho verze a také odpovědi |
| Co musíte uklidit | nic, co jste vytvořili ručně | dočasný agent. Skripty ho odstraní v bloku `finally` finally |
| Za co platíte | tokeny modelu | tokeny modelu (spuštění agenta se účtuje podle volání modelu a případných nástrojů; tento doplněk nepoužívá žádné nástroje na straně služby) |

* **Každá otázka začíná od začátku** v obou způsobech. V rámci jedné otázky odkazuje následný požadavek po volání nástroje na předchozí odpověď pomocí jejího ID: oba způsoby odesílají `previous_response_id` pro tento následný požadavek. Naše živé spuštění potvrdilo, že skutečná služba takové následné požadavky přijímá ve skriptu 03 i v obou způsobech ve skriptu 04.
* Agent `Agent` v procesu Pythonu **není** agent hostovaný ve Foundry. Nasazení hostovaného agenta a vytváření systémů složených z více agentů přesahují rozsah tohoto doplňku.
* Skripty nepoužívají starší rozhraní Assistants API (vlákna a spuštění) ani funkce dostupné pouze v preview.

## Než začnete

Ve výuce obvykle projekt, nasazení i roli připraví vyučující. Pokud pracujete samostatně, postup najdete v dokumentaci Microsoftu [v rychlém průvodci nastavením prostředků Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) .

| Co potřebujete | Podrobnosti |
|---|---|
| Předplatné Azure | vaše vlastní, školní nebo předplatné vašeho vyučujícího. Tento doplněk může být zpoplatněn, proto si nejprve přečtěte část [Náklady](#cost) . |
| Projekt Foundry | vytvořený na portálu Foundry na adrese [ai.azure.com](https://ai.azure.com) se zapnutým přepínačem **New Foundry** . Potřebujete jeho koncový bod projektu |
| Nasazení modelu v tomto projektu | nasazení s modelem, který podporuje Responses API a volání nástrojů, v oblasti, kde máte kvótu. Tento doplněk nedoporučuje žádný konkrétní model: zeptejte se vyučujícího, které nasazení použít. Mělo by zůstat dostupné nejméně šest měsíců po skončení vašeho kurzu, proto si ověřte datum jeho vyřazení |
| Přihlášení přes Microsoft Entra | Azure CLI, ve kterém jste přihlášeni pomocí `az login` ([nainstalujte ho](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Role | **Foundry User** ve vašem projektu nebo jeho prostředku Foundry (viz níže) |
| Python | verze 3.11 až 3.14. Při použití verze mimo tento rozsah skripty skončí se zprávou. Naše živé spuštění proběhlo ve Windows s Pythonem 3.13.14. Naše offline testy prošly ve Windows s Pythonem 3.11, 3.12, 3.13 a 3.14 |
| Místo na disku | přibližně 110 MB pro balíčky Pythonu |
| Doba | jednorázově změřená ve Windows, nejde tedy o záruku: skript 01 trval přibližně 10 sekund, skript 03 přibližně 24 sekund (vytvoření agenta z toho zabralo přibližně 11 sekund), skript 04 s `--limit 5` přibližně 36 sekund a celý skript 04 přibližně 78 sekund. Přihlašování může přidat zhruba sekundu, protože se přihlašovací knihovna před použitím vašeho `az login` přihlášení pokouší využít jiné zdroje přihlašovacích údajů. První spuštění každého skriptu může trvat déle, protože Python načítá velké balíčky (v některých našich offline spuštěních na vytíženém počítači s Windows to bylo 30 až 60 sekund) |

Pokud jste si Python pro kurz ještě nenastavili, začněte s [Jak spouštět kód](../../0-course-setup/how-to-run.md).

### Potřebná role: Foundry User

**Foundry User** je role s nejmenšími potřebnými oprávněními, kterou Microsoft Learn doporučuje lidem vytvářejícím a testujícím agenty a používajícím nasazené modely. Požádejte o ni, nikoli o roli Owner nebo Contributor. **Neověřili jsme, zda role Foundry User postačuje (NEOVĚŘENO):** účet, který jsme použili při živém spuštění, měl také širší oprávnění, takže toto spuštění neukazuje, co lze dělat pouze s rolí Foundry User.

* **Název:** Foundry User se dříve nazývala **Azure AI User** dokud Microsoft nepřejmenoval role Foundry. Oprávnění se nezměnila. Na starších stránkách a na některých místech portálu se během zavádění změny může stále zobrazovat starý název.
* **Rozsah:** Stránka rolí Microsoftu uvádí, že ji máte přiřadit k **prostředku Foundry**, a přehled SDK uvádí, že ji máte přiřadit k **projektu Foundry**. Požádejte o ni pro projekt, a pokud přihlášení nebo volání stále selhávají, požádejte o ni pro prostředek. Neověřili jsme, který rozsah postačuje pro každé volání v tomto doplňku.
* **Co tato role neumožňuje:** vytvářet projekty nebo účty, spravovat nasazení modelů ani publikovat agenty. Tento doplněk nic z toho nepotřebuje.
* **Vyhledávání pouze pro čtení:** skripty 01 a 04 načítají podrobnosti o vašem nasazení a část 2 vypisuje nasazení a připojení. Při našem živém testu tato vyhledávání fungovala, ale účet měl širší oprávnění, takže jsme neověřili, zda samotná role Foundry User umožňuje jejich čtení. Pokud je vyhledávání odmítnuto, skript oznámí, že identita modelu je `UNVERIFIED` a pokračuje s nasazením, které jste zadali. Nikdy nepřepne na jiné.
* **Kdo ji přiřazuje:** vlastník projektu nebo prostředku. Na portálu Foundry vlastník otevře **Spravovat**, poté **Podrobnosti o projektu**, poté **Uživatelé**, poté **Přidat uživatele**.
* **Ve skriptech:** Microsoft Learn doporučuje během zavádění přejmenování používat ID definice role namísto jejího názvu. Tento doplněk nepřiřazuje žádné role v kódu, takže nepotřebuje ani jedno.

Skripty nikdy nepoužívají klíč API. Klíče obcházejí kontroly rolí, proto používáme pouze Microsoft Entra ID. Podrobnosti najdete na stránce [rolí](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) .

### Oblast a kvóta

Nasazení se nachází v jedné oblasti Azure a ne každý model je dostupný ve všech oblastech. Každé nasazení čerpá z **kvóty**: limitu nastaveného pro každé předplatné, oblast a model a měřeného v tokenech za minutu. Pokud jedno nasazení sdílí mnoho účastníků kurzu nebo spustíte skript 04 několikrát za sebou, služba může odpovědět stavem **HTTP 429** (příliš mnoho požadavků). Skript pak zobrazí zprávu „Limit rychlosti nebo kvóty (HTTP 429)“. Počkejte minutu a spusťte jej znovu, nebo požádejte vyučujícího o vyšší kvótu. Pro menší běh použijte `python 04_agent_framework.py --limit 5`. Zobrazení kvóty může vyžadovat další roli, proto požádejte vyučujícího.

Další informace najdete na stránkách Microsoftu o [kvótách](https://learn.microsoft.com/azure/foundry/how-to/quota) a [dostupnosti v jednotlivých oblastech](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Náklady

> **Spouštění těchto skriptů není zdarma.** Při jednom živém běhu jsme změřili počet požadavků a tokenů, ale neuvádíme žádné ceny a nemůžeme říci, kolik to stálo v penězích. Tuto část použijte k odhadu nákladů, než cokoli spustíte.

* U standardních typů nasazení se účtuje **za token**: tokeny ve vašem zadání plus tokeny v odpovědi. U typu nasazení *s předem rezervovanou kapacitou* se účtuje rezervovaná kapacita po hodinách bez ohledu na to, zda zpracovává požadavky. Skript 01 vypíše typ vašeho nasazení.
* Za běh agenta se účtují jeho volání modelu a také všechny nástroje spuštěné službou. Tento doplněk nepoužívá žádný nástroj na straně služby.
* Ceny neuvádíme, protože závisí na modelu, oblasti a typu nasazení. Použijte průvodce Microsoftu [pro odhad nákladů](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) a svůj vlastní ceník.

| Skript | Odeslané požadavky (alespoň) | Z toho volání modelu (alespoň) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| výpis v části 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (všech 20 otázek) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (všech 20 otázek) | 41 | 40 |

*Požadavky* zahrnují vyhledávání pouze pro čtení a volání pro vytvoření a odstranění agenta. *Volání modelu* jsou požadavky Responses, které používají tokeny. Uvedené počty jsou **minimální**: předpokládají, že model zavolá nástroj jednou, kvůli otázce pro nástroj, a nikdy kvůli otázce na označení. Pokud nástroj zavolá častěji, skript odešle více požadavků, až do pevně stanoveného limitu. Při našem živém běhu odeslal celý skript 04 49 požadavků, z nichž 45 tvořila volání modelu, protože ve 2. trase model zavolal nástroj u jedné otázky na označení. U skriptu 05 je minimem jedno vyhledání nasazení plus jedno volání modelu na otázku v každém ze dvou běhů. Pokaždé, když model načte dovednost nebo přečte některý z jejích souborů, odešle běh B jedno další volání modelu (až 3 další na otázku), přičemž každé z těchto volání znovu obsahuje text dovednosti, takže počet vstupních tokenů roste. Při našem jediném živém běhu `--limit 5` bylo provedeno 13 volání modelu (5 v běhu A a 8 v běhu B)a běh B přečetl 6 706 vstupních tokenů oproti 624 v běhu A.

Úplný běh skriptu 04 používá přibližně 10 000 až 15 000 tokenů. Jde o hrubý odhad vycházející z velikosti zadání. Při našem jediném živém běhu jsme naměřili přibližně 12 400 tokenů pro obě trasy dohromady. Skript 04 po dokončení vypíše skutečné součty.

* Údaje o nákladech se v Azure mohou zobrazit až za 8 až 24 hodin. Rozpočet v Azure Cost Management odesílá upozornění, ale nezastaví utrácení. Viz [Správa nákladů](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Odstraňte vše, co už nepotřebujete (viz [krok 9](#step-9-clean-up)).

## Postup

Všechny příkazy spouštějte z této složky (`lessons/X-Extras/X3-Foundry`), ve stejném okně terminálu.

### Krok 1: Vytvořte virtuální prostředí a nainstalujte balíčky

Virtuální **prostředí** je soukromá složka s balíčky Pythonu. Díky němu zůstanou tyto balíčky oddělené od `ai4beg` prostředí kurzu.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS nebo Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` připíná přesné verze, které jsme otestovali. Existují novější verze, které jsme netestovali. Pokud provedete upgrade, nejprve spusťte offline testy (viz [Spuštění offline testů](#run-the-offline-tests)).

### Krok 2: Přihlaste se

```text
az login
```

Otevře se okno prohlížeče. Vyberte účet, který má roli **Foundry User** Pokud patříte do několika tenantů (organizací), přidejte `--tenant <your-tenant-id>` a vyberte správný tenant.

Skripty používají `DefaultAzureCredential`, která vyhledá přihlášení ve vašem počítači, včetně vaší `az login` relace. Vyzkouší několik zdrojů v daném pořadí; prvním z nich je sada `AZURE_` proměnných prostředí. Pokud jste tyto proměnné nastavili pro jinou práci, může vás tato knihovna místo toho přihlásit pod touto identitou. Pokud vás chyba oprávnění překvapí, odeberte tyto proměnné z tohoto terminálu a spusťte `az account show` abyste zjistili, který účet `az login` se používá.

### Krok 3: Nastavte dvě proměnné prostředí

Proměnná **prostředí** je pojmenované nastavení, které terminál předává programům, jež z něj spouštíte. Skripty čtou nastavení z těchto dvou proměnných:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS nebo Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Nahraďte každý zástupný text včetně lomených závorek.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Otevřete [ai.azure.com](https://ai.azure.com) se zapnutým přepínačem **New Foundry** , vyberte svůj projekt a zkopírujte koncový bod projektu z uvítací stránky projektu. Některé stránky tuto stránku označují jako *Domů* nebo *Přehled*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** Název *nasazení* modelu, nikoli název modelu. Hledejte v části **Vytvořit**, a poté **Modely** (na některých stránkách **Vytvořit**, a poté **Nasazení**). Názvy nabídek se mění, takže pokud danou položku nemůžete najít, požádejte vyučujícího.

Toto jsou jediná dvě nastavení, která skripty čtou. Knihovna pro přihlašování čte také vlastní `AZURE_` proměnné (viz krok 2). Skripty nečtou žádný `.env` soubor a ani jedno nastavení nemá výchozí hodnotu. Je to záměr: skript tak nikdy nemůže použít model, který jste si nevybrali. Pokud některé nastavení chybí, skript se zastaví a upozorní vás. Do těchto proměnných nevkládejte klíče a neukládejte je do systému správy verzí. V každém novém okně terminálu je musíte nastavit znovu.

### Krok 4: Odešlete svou první odpověď

```text
python 01_first_response.py
```

Skript provede dvě věci:

1. Vyhledá **vaše nasazení** a pouze pro čtení (vypíše, co je podle vašeho projektu pod daným názvem: vydavatele, model, jeho verzi, typ nasazení a možnosti. Název nasazení je jen přezdívka, proto si tuto zprávu přečtěte, než začnete důvěřovat jakékoli odpovědi. Zpráva neukazuje cloud, oblast ani zásady upgradu: zkontrolujte je na portálu a ověřte) datum ukončení podpory modelu [modelu.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Odešle jeden krátký, smyšlený dotaz („Vysvětli jednou větou, co je perceptron.“) pomocí `responses.create`a vypíše odpověď, název, který služba uvádí v `Model:` řádku (při našem živém běhu to byl název nasazení; skutečný model zjistíte ze zprávy o nasazení výše), dobu odezvy a počty tokenů. Doba odezvy zahrnuje vaše první přihlášení.

Náklady: 2 požadavky, 1 volání modelu. Pokud je vyhledávání odmítnuto, skript oznámí, že identita modelu je **NEOVĚŘENÁ** a odešle dotaz do nasazení, které jste zadali. Nikdy nezkusí jiné nasazení.

### Krok 5: Přečtěte si o připojeních modelů (nepovinné)

Otevřete [`02_model_connections.md`](02_model_connections.md). Část A je průvodce pro vyučujícího, který nastavuje připojení. Část B je cvičení pouze pro čtení pro účastníky kurzu: zkopírujte krátký skript do `list_models.py` a spusťte jej, aby vypsal nasazení a připojení vašeho projektu (pouze názvy, modely a typy, nikdy adresy ani klíče).

```text
python list_models.py
```

Náklady: 2 požadavky, žádná volání modelu.

### Krok 6: Vytvořte, zavolejte a odstraňte agenta promptu

```text
python 03_prompt_agent.py
```

Skript vytvoří agenta promptu s jedinečným, dočasným názvem (`ai4beg-disposable-` za kterým následuje 12 náhodných znaků), načte zpět uloženou verzi, aby ukázal, který model (nebo připojení) používá, položí mu jednu otázku na označení a jednu otázku pro nástroj a poté agenta odstraní v bloku `finally` finally, takže se úklid provede i při chybě. Náklady: 6 požadavků, 3 volání modelu. V našem živém běhu trvalo vytvoření agenta přibližně 11 sekund, proto skript během čekání nezastavujte.

### Krok 7: Porovnejte dvě trasy Agent Framework

Nejprve zkuste malý běh a pak úplný:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` pokládá pouze prvních N z 20 otázek. Obě trasy dostávají stejné otázky, stejné pokyny a používají stejné hodnocení, takže případný rozdíl závisí na tom, kdo vlastní agenta (viz [Kdo co vlastní?](#who-owns-what)). Trasa 2 vytvoří jednoho dočasného agenta, určeného názvem a verzí, a na konci ho odstraní. Pokud zadaný model nebo připojení není dostupné nebo dojde k jakékoli jiné chybě, skript se zastaví a zobrazí srozumitelnou zprávu. Nepřejde k jinému modelu.

Skript také ověřuje cestu nástroje. Nástroj `lookup_lesson`, přijímá pouze řetězec o délce 1 až 60 znaků a argumenty, které tomuto omezení nevyhovují, se funkci nikdy nepředají.

### Krok 8: Spusťte stejné otázky s dovedností agenta i bez ní (nepovinné)

```text
python 05_agent_skill.py --limit 5
```

Dovednost **agenta** je složka se souborem s názvem `SKILL.md`: nahoře je krátký popis a pod ním pokyny. Tento formát je otevřená specifikace (specifikace Agent Skills, na kterou odkazuje stránka Agent Framework v části [Reference](#references)), a Microsoft Agent Framework načítá takové složky z vašeho vlastního disku. Dovednost v této složce je soubor [`skills/support-triage/`](skills/support-triage/SKILL.md): prostý text s radami pro rozhodování při shodě mezi pěti štítky. Skript vypisuje jednotlivé kroky:

1. **Zjištění.** Váš kód přečte složku. Modelu se sdělí pouze název a popis dovednosti.
2. **Načtení.** Pokud se otázka hodí, model požádá o dovednost podle názvu (prostřednictvím `load_skill` nástroje). Váš kód vrátí text souboru `SKILL.md`. Nástroj spouští váš kód, nikdy služba.
3. **Další čtení.** Model může požádat o jeden další soubor ze složky (prostřednictvím `read_skill_resource` nástroje).

. Běh A používá pouze hodnoticí kritéria kurzu. Běh B používá stejná kritéria, stejné otázky a stejné hodnocení, navíc však dovednost. Skript vypíše obě skóre včetně jejich jmenovatelů, počet otázek, při kterých model načetl dovednost, a dodatečné požadavky a tokeny, které dovednost spotřebovala. Model nemusí dovednost načíst vůbec; pokud se tak stane, skript vás na to upozorní. **Jediný běh s 5 nebo 20 otázkami nemůže prokázat, že dovednost pomáhá**, a dovednost navíc zvyšuje počet tokenů i požadavků.

**V projektu se nic neukládá.** Trasa 1 je vlastněna aplikací, takže dovednost běží ve vašem procesu Pythonu a skript v projektu nevytváří žádného agenta, žádnou dovednost ani žádný jiný objekt. Není tedy co mazat. Tento doplněk nepoužívá funkci dovedností na straně služby Foundry, kterou Microsoft Learn popisuje jako předběžnou verzi; podpora dovedností použitá zde je ve stabilním `agent-framework-core` balíčku, který už máte nainstalovaný, takže `requirements.txt` nedošlo ke změně.

Skript před odesláním jakéhokoli požadavku spustí ve složce níže uvedenou offline kontrolu a zastaví se, pokud jí dovednost neprojde.

#### Než dovednost použijete, zkontrolujte ji

Dovednost je text, kterým se bude model řídit, proto s ní zacházejte jako s kódem, který jste si stáhli. Používejte pouze dovednosti z důvěryhodných zdrojů a přečtěte si každý soubor. Stejnou radu najdete i v dokumentaci Agent Framework. Kontrolní seznam, který `skill_review.py` se automaticky použije:

* Název složky odpovídá `name` v `SKILL.md` (malá písmena, číslice a jednotlivé spojovníky, maximálně 64 znaků)a `description` je přítomen a má nejvýše 1024 znaků.
* Objevují se pouze pole specifikace Agent Skills. `allowed-tools`, který předem schvaluje nástroje, je odmítnut.
* Pouze soubory `.md` a `.txt` , maximálně 10 souborů, každý o velikosti nejvýše 8 000 bajtů a celkem nejvýše 20 000 bajtů. Žádné skripty, skryté soubory, odkazy ani neobvyklé bajty.
* Žádné webové adresy ani bloky kódu. Čistě textová dovednost nemá ani jedno z toho.
* Žádné formulace, které se snaží převzít kontrolu od aplikace, například „ignoruj předchozí pokyny“ nebo „prozraď své pokyny“.
* Každý soubor, který `SKILL.md` je uveden, existuje.

Potom si **sami** přečtěte text: říká pouze to, co uvádí jeho popis? Žádá model, aby něco provedl, skryl nebo odeslal? Skript to posoudit nedokáže. Skript vypíná potvrzovací výzvy pro dva nástroje dovedností určené pouze ke čtení, což je přijatelné pouze u složky, která touto kontrolou prošla. U dovednosti obsahující skripty by potvrzovací výzvy musely zůstat zapnuté; tento doplněk žádné takové dovednosti neobsahuje.

### Krok 9: Úklid

* Skripty 03 a 04 odstraní agenta, kterého vytvoří. Skript 05 v projektu nic nevytváří. Přesto v portálu Foundry otevřete seznam agentů svého projektu, vyhledejte názvy začínající na `ai4beg-disposable-`a všechny zbývající odstraňte. Pokud seznam nemůžete najít, požádejte svého instruktora.
* Microsoft Learn uvádí, že data odpovědí se ve výchozím nastavení uchovávají 30 dní a skripty je nemažou. Uloženou odpověď můžete [odstranit pomocí jejího ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Pokud jste vytvořili skupinu prostředků pouze pro tuto lekci, požádejte jejího vlastníka, aby ji odstranil; tím se odstraní vše, co obsahuje. Udělejte to pouze tehdy, pokud v ní není nic jiného, protože odstraněním skupiny prostředků se odstraní i její nasazení.
* Zavřením okna terminálu z něj odstraníte proměnné prostředí.

## Jak číst výstup

Skripty 01, 03, 04 a 05 nejprve každý vypíše řádek **Ověřeno za běhu** naživo (uvádí, co bylo a nebylo spuštěno naživo). Poté následuje:

* **Zpráva o nasazení** (skript 01 a začátek skriptu 04) zobrazuje vydavatele, model, verzi, typ nasazení a možnosti. Pokud se zobrazí **NEOVĚŘENO**, identita modelu není potvrzena: zkontrolujte nasazení na portálu a poznamenejte si, co zjistíte.
* **`Score: N of M correct; ...`** vždy uvádí jmenovatel. Následuje **matice záměn** . Každý řádek představuje očekávaný štítek a každý sloupec to, co uvedl model, takže číslo mimo diagonálu znamená chybu.
* **`Review one error by hand`** uvádí první chybnou odpověď, abyste si ji mohli přečíst (viz [Cvičení s hodnocením](#evaluation-exercise)).
* **`Usage`:** ve skriptu 03, *volání* počítá požadavky modelu. Ve skriptu 04 *otázky* počítá spuštění agenta včetně otázky pro nástroj, takže počet je o jeden vyšší než počet otázek se štítkem. Tokeny zahrnují všechny požadavky, včetně dodatečného požadavku po volání nástroje.
* **`Tool check`** zobrazuje argumenty odeslané modelem, výsledek a poslední řádek, který uvádí `The answer contains the lesson path the tool returned: yes` nebo `no`. Výsledek `no` může znamenat, že model nástroj nikdy nezavolal, nebo že výsledek ignoroval.
* **`Side by side`** (skript 04) staví obě trasy vedle sebe: skóre, odpovědi, které nebyly štítkem, průměrnou latenci, tokeny a řádek o nástroji.
* Na trase 2 Agent Framework zaznamená upozornění, že deklarace nástrojů se neposílají spolu s požadavkem agenta. To je očekávané: uložená verze už nástroj deklaruje a váš kód pouze provede volání.
* **Skript 05** vypíše u každého běhu skóre včetně jmenovatele, využití a `Model calls counted from the responses`, které se čte z odpovědí, nikoli odhaduje. Běh B navíc obsahuje `The model loaded the skill for N of M questions` a volání nástrojů dovednosti, například `load_skill(support-triage)`. Pokud se zobrazí `The model never called a skill tool`, dovednost tento běh nijak neovlivnila. Srovnávací tabulka ukazuje, kolik volání modelu a tokenů dovednost stála.

## Cvičení s hodnocením

Skript 04 je zároveň malé hodnocení. Změříte, jak dobře každá trasa přiřazuje otázkám štítky, a procvičíte si poctivé uvádění výsledků. Otázky tvoří pevná sada 20 smyšlených položek v souboru [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), čtyři pro každý štítek: `setup`, `notebook`, `concept`, `ethics` a `other`. Jde o stejný soubor jako v doplňku Foundry Local, takže je můžete později porovnat.

1. **Nejprve odhadněte.** Než spustíte skript 04, zapište si, kolik z 20 otázek podle vás každá trasa správně zodpoví a který štítek bude podle vás nejčastěji zaměňován.
2. **Spusťte jej.** Spusťte `python 04_agent_framework.py --limit 5`a poté celý běh.
3. **Přečtěte si pravidla hodnocení.** Skóre se počítá v čistém Pythonu a není k tomu zapotřebí žádný model. Vezme odpověď modelu, převede ji na malá písmena, ponechá pouze první slovo (pouze písmena)a porovná ho se **správným štítkem**, tedy odpovědí, kterou jsme určili jako správnou ještě předtím, než otázku uviděl jakýkoli model. Pokud slovo není jedním z pěti štítků nebo je odpověď prázdná, počítá se jako `invalid`. Pokud jde o jiný štítek, je to chybná odpověď.
4. **Uveďte jmenovatel.** Výsledek uvádějte jako „N z 20“, nikdy jako samotné procento. Pokud jste použili `--limit`, N je menší.
5. **Prohlédněte si matici záměn.** Najděte největší číslo mimo diagonálu.
6. **Jednu chybu zkontrolujte ručně.** Skript 04 vypíše první chybnou odpověď pro každou trasu, pokud nějaká existuje. Rozhodněte, zda jde o *chybu modelu*, , *sporný štítek* (člověk by také mohl zvolit štítek modelu)nebo *problém hodnotitele*. . Například odpověď „Myslím, že jde o otázku týkající se nastavení“ se vyhodnotí jako `invalid` , protože její první slovo je „i“. Model může mít pravdu, ale hodnotitel je přísný.
7. **Podívejte se na latenci a využití.** Porovnejte průměrnou latenci a počet tokenů obou tras. První volání zahrnuje přihlášení a otázka pro nástroj stojí další požadavek, proto tato čísla interpretujte opatrně. Nástroj také může model odvést od úkolu přiřazovat štítky: při našem běhu naživo byla jedna odpověď trasy 2 vyhodnocena jako `invalid` , protože model zavolal `lookup_lesson` u otázky na přiřazení štítku a místo štítku odpověděl cestou k lekci.
8. **Zaznamenejte výsledek.** Zapište skóre včetně jmenovatele, model a verzi ze zprávy o nasazení, typ nasazení, datum a všechny změny, které jste provedli v pokynech. Neuvádějte skóre, které se ve vašem vlastním běhu nezobrazilo. Tento README ho záměrně neobsahuje.

Pamatujte na dvě omezení. Rozdíl jednoho nebo dvou správných odpovědí mezi trasami nic nevypovídá o tom, která trasa je lepší: 20 otázek je příliš málo a model může pokaždé odpovědět jinak. Skripty navíc nezapínají trasování ani hodnocení na straně služby. Foundry nabízí obojí. Pokud si je váš instruktor přeje vyzkoušet, použijte smyšlená data nebo data se souhlasem, nejprve odstraňte osobní údaje a běh udržte malý. Nepoužívejte zde model jako hodnotitele, protože chceme skóre, které můžete ověřit ručně.

Nepovinná cvičení:

* Spusťte celý skript dvakrát beze změn. Změnilo se skóre? Co vám to říká o jediném běhu?
* Než jej spustíte, odhadněte počet tokenů a cenu podle [tabulky nákladů](#cost) a svého ceníku. O den později porovnejte odhad se službou Azure Cost Management.
* Přidejte klíčové slovo k lekci v souboru `LESSONS` ve složce `foundry_common.py`, aby `lookup_lesson` našlo téma, které vás zajímá. Poté spusťte offline testy.

## Odpovědné používání

* **Váš text opustí počítač.** Pokyn se odešle do cloudové služby. Posílejte pouze smyšlený text nebo text, k jehož použití máte souhlas, a nikdy neposílejte tajné ani osobní údaje. Zdejších 20 otázek je smyšlených.
* **Skóre z 20 otázek není benchmark.** Uvádějte ho společně se jmenovatelem, verzí modelu, typem nasazení, datem a všemi změnami, které jste provedli v pokynech.
* **Zkontrolujte text modelu i po volání nástroje.** Nástroj vrací cestu k lekci z pevně dané tabulky, ale větu, která ji obklopuje, stále vytváří model.
* **Dovednost je text, kterým se model řídí.** Používejte pouze důvěryhodné dovednosti, před použitím si přečtěte každý soubor a ponechte skripty i potvrzovací výzvy vypnuté, pokud jste nezkontrolovali, co spouštějí (viz [Než dovednost použijete, zkontrolujte ji](#review-a-skill-before-you-use-it)). Dovednost nezaručuje správné odpovědi: může také zvýšit počet tokenů, náklady a množství nových chyb.
* **Nástroje potřebují ochranná opatření.** `lookup_lesson` přijímá jeden krátký řetězec, čte pevně danou tabulku uloženou v paměti a nikdy nepřistupuje k souborům ani síti. Neplatné argumenty nespustí jeho činnost. Poskytněte modelu nástroj pouze tehdy, pokud byste byli ochotni spustit libovolné argumenty, které odešle.
* **V souborech nejsou žádné tajné údaje.** Skripty používají Microsoft Entra ID, nikoli klíče. Do gitu neukládejte klíče, tokeny ani soubory `.env` . Koncový bod projektu není tajný, ale nezveřejňujte ho ve veřejných hlášeních problémů.
* **Sdílené náklady a kvóta.** Kvótu a náklady na nasazení sdílejí všichni, kdo ho mohou volat. Před spuštěním skriptu 04 v rámci výuky informujte svého instruktora a odstraňte vytvořené prostředky.
* **Nejmenší možná oprávnění.** Používejte roli Foundry User a nikdy nesdílejte účet Owner.
* **Modely se vyřazují.** Nasazení, které dnes funguje, může přestat fungovat ve zveřejněném termínu. Zkontrolujte [harmonogram vyřazování](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) dříve, než na daném modelu začnete stavět.

Více informací o odpovědném vytváření AI najdete v lekci kurzu [Etika AI](../../7-Ethics/README.md).

## Řešení potíží

Když služba odpoví chybou, skripty záměrně vypíší stručné vysvětlení. Nikdy nevypisují váš koncový bod, tělo požadavku ani nezpracovaný text chyby a vysvětlení končí větou „Nebyl zkoušen žádný jiný model, připojení ani koncový bod.“

| Co se zobrazí | Co to znamená | Co zkusit |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (nebo totéž pro `FOUNDRY_MODEL_DEPLOYMENT`) | v tomto terminálu chybí nastavení | proveďte [krok 3](#step-3-set-two-environment-variables) ve stejném okně |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | virtuální prostředí není aktivní nebo se instalace nedokončila | zopakujte [krok 1](#step-1-create-a-virtual-environment-and-install-the-packages) a aktivujte prostředí v tomto okně |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | vaše verze Pythonu není v podporovaném rozsahu | vytvořte virtuální prostředí pomocí Pythonu 3.11 až 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 nebo 403, případně nebylo nalezeno přihlášení | spusťte `az login`, požádejte vlastníka, aby ověřil vaši roli, a zkontrolujte, zda nezůstaly nějaké `AZURE_` proměnné (krok 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | koncový bod nebo název nasazení je nesprávný | znovu zkopírujte obojí z portálu. Název je název nasazení, nikoli modelu |
| `The service rejected the request (HTTP 400). ...` | nasazení možná chybí, není dostupné nebo ho pro toto volání nelze použít. Při našem běhu naživo vedla ke stejné odpovědi i smyšlená `<connection-name>/<model-name>` reference | požádejte svého instruktora a ověřte, že model funguje s Responses API a nástroji |
| `Rate or quota limit (HTTP 429). ...` | kvóta nasazení je vyčerpána | počkejte minutu a zkuste to znovu, použijte `--limit 5`nebo požádejte o navýšení kvóty |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | požadavek nedostal žádnou odpověď | zkontrolujte síť, případnou VPN nebo proxy a koncový bod projektu |
| zprávu, která říká *připojení* místo *nasazení* | nastavíte `FOUNDRY_MODEL_DEPLOYMENT` na připojení projektu, a pokud chybí, není dostupné nebo k němu nemáte oprávnění | přečíst [`02_model_connections.md`](02_model_connections.md). Skript se zastaví a nepřejde na nativní nasazení |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | vyhledávání neposkytlo použitelnou odpověď. HTTP 404 znamená, že váš projekt nemá nasazení s tímto názvem. HTTP 401 nebo 403 znamená, že váš účet možná nemá oprávnění číst nasazení | běh pokračuje. U chyby 404 zkontrolujte název. U chyby 401 nebo 403 se obraťte na svého instruktora. V obou případech zkontrolujte nasazení na portálu a poznamenejte si, co zjistíte |
| `Stopped during <stage>.` | skript 04 uvede krok, ve kterém se zastavil, a pak vysvětlí příčinu, jak je popsáno výše | odstraňte příčinu a spusťte skript znovu |
| `The skill folder failed the offline review, so no request was sent (N problems)` | skript 05 našel problém v `skills/support-triage/`, například změněný název, odkaz nebo skript. Službě nebylo nic odesláno | přečtěte si každý vypsaný problém, opravte soubor nebo jej obnovte pomocí `git checkout -- skills`. Kontroly nevypínejte |
| `The model never called a skill tool, so the skill had no effect on this run.` | model odpověděl pouze na základě hodnoticí rubriky, což je povoleno. Dovednost je nabízena, nikoli vynucována | nic není rozbité. Výsledek čtěte jako běh bez dovednosti. Zkuste to znovu nebo si přečtěte otázku a ověřte, zda odpovídá popisu dovednosti |
| `WARNING: could not delete the disposable agent '<name>' ...` | vyčištění se nezdařilo, takže agent může stále existovat | odstraňte jej na portálu Foundry. Agenti vytvoření tímto doplňkem začínají na `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (skript 04) nebo `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (skript 03) | model odpověděl bez použití nástroje | modely to někdy dělají. Spusťte běh znovu a výsledek uveďte tak, jak je. Model, který nikdy nevolá nástroje, se pro tuto laboratorní úlohu nehodí |
| `N answers did not end normally: ...` | služba některé odpovědi předčasně ukončila, takže skóre může být nižší, než odpovídá skutečnosti | přečtěte si vypsaný důvod a zkuste to znovu |
| Agent Framework zaznamená upozornění na deklarace nástrojů (Varianta 2) | očekáváno, viz [Jak číst výstup](#how-to-read-the-output) | není třeba nic dělat |
| PowerShell odmítá spustit `Activate.ps1` | spouštění skriptů je ve vašem počítači omezeno | spusťte Python přímo z prostředí: `.venv\Scripts\python.exe 01_first_response.py` |
| pomalé první spuštění | balíčky jsou velké | počkejte. Při některých našich offline bězích trvalo každé spuštění 30 až 60 sekund na vytíženém počítači s Windows. V našem živém běhu trval skript 01 celkem asi 10 sekund |

## Co jsme testovali a co ne

| Co | Stav | Podrobnosti |
|---|---|---|
| Offline testy v `tests/` | **Provedeno** | všechny úspěšně prošly ve Windows s Pythonem 3.11, 3.12, 3.13 a 3.14: s verzí 3.13.14 v našem laboratorním prostředí a s ostatními verzemi v novém virtuálním prostředí vytvořeném z `requirements.txt`. Ověřují podobu požadavků, vyhodnocovací nástroj, ochranná opatření nástrojů, vyčištění a tento soubor README vůči falešné službě. Jeden test, který porovnává datovou sadu s doplňkem Foundry Local, se přeskočí, pokud tato složka chybí |
| Skript 01, první odpověď | **Provedeno celé** | jeden živý běh vůči projektu Foundry s nasazením GlobalStandard gpt-5.4-mini, 2026-12-11, s nativním nasazením: 2 požadavky, 1 volání modelu, přibližně 10 sekund, stav odpovědi `completed`. Zpráva o nasazení odpovídala nasazení a `Model:` řádek vypsal název nasazení |
| Výpis v části 2 `02_model_connections.md` | **Provedeno celé** | 2 požadavky pouze pro čtení. Seznam nasazení zobrazil naše nasazení s modelem, verzí a typem a seznam připojení byl prázdný. Účet měl širší role než Foundry User, takže to neukazuje, co může číst samotná role Foundry User |
| Skript 03, agent s promptem | **Provedeno celé** | 6 požadavků, 3 volání modelu, přibližně 24 sekund (vytvoření agenta zabralo asi 11 sekund). Uložená verze používala nasazení, obousměrná komunikace s nástrojem fungovala, agent byl odstraněn a při pozdějším vyhledání se nenašel žádný náš zbývající agent |
| Skript 04 s testem `--limit 5` | **Provedeno (kouřovým)** | 18 požadavků, 14 volání modelu, přibližně 36 sekund. Obě varianty správně zodpověděly 4 z 5 otázek |
| Skript 04, všech 20 otázek | **Provedeno celé** | 49 požadavků, 45 volání modelu (tabulka nákladů uvádí minima), přibližně 78 sekund, přibližně 12 400 tokenů. Varianta 1 správně zodpověděla 18 z 20 otázek a varianta 2 správně zodpověděla 17 z 20, přičemž jedna `invalid` odpověď (viz [Cvičení na vyhodnocování](#evaluation-exercise)). Jde o jediný běh: skóre neukazují, která varianta je lepší |
| Skript 05 s testem `--limit 5` | **Provedeno (kouřovým)** | jeden živý běh v Pythonu 3.13.14 vůči podobnému nasazení, 2026-12-12, přibližně 32 sekund: 13 volání modelu (5 v běhu A, 8 v běhu B) plus vyhledání nasazení; v seznamu agentů projektu poté nic nezůstalo. Model načetl dovednost u 3 z 5 otázek. Oba běhy správně zodpověděly 4 z 5 otázek a udělaly stejnou chybu, takže tento běh neukazuje, zda dovednost pomáhá. Běh B použil 6 706 vstupních tokenů oproti 624 v běhu A. Skript 05 se všemi 20 otázkami nebyl **spuštěn** |
| Chybný název nasazení nebo vymyšlený odkaz na připojení | **Provedeno** | neznámý název nasazení vedl k HTTP 404 a vymyšlený `<connection-name>/<model-name>` odkaz vedl k HTTP 400 (připojení nebylo nalezeno). Skripty 01, 03 a 04 se zastavily se zprávami uvedenými v části [Řešení problémů](#troubleshooting). Skript 03 přesto svého agenta odstranil a skript 04 nezkusil ani variantu 2, ani jiný model |
| Skutečné připojení projektu a část A z `02_model_connections.md` | **Nespouštěno** | náš projekt neměl připojení, takže se zkoušel pouze vymyšlený odkaz |
| Foundry User jako jediná role | **Neověřeno** | účet, který jsme použili pro živý běh, měl také širší role. Jediným dokladem, že role Foundry User stačí, je doporučení v Microsoft Learn |
| Chybné argumenty nástroje, živý běh | **Nespouštěno** | nepodařilo se nám přimět skutečný model, aby je odeslal. Offline testy ověřují, že nikdy nespustí nástroj |
| HTTP 429 (kvóta) | **Nespouštěno** | je k tomu potřeba nasazení s nízkou kvótou |
| Jakýkoli jiný model nebo typ nasazení | **Nespouštěno** | při živém běhu bylo použito jedno nasazení |
| Kontrola životního cyklu modelu při našem živém běhu | **Zamítnuto** | kontrola životního cyklu provedená kurzem dne 2026-12-11 (`etc/model-preflight`) zamítla toto nasazení jako dlouhodobě použitelný vzorek. Microsoft Learn uvádí datum vyřazení modelu (2027-09-21) ale neuvádí datum ukončení podpory. Podle zásad začíná fáze ukončení podpory, po níž mohou model používat pouze stávající zákazníci, 12 měsíců po uvedení na trh, tedy přibližně 2027-03-17. To spadá do období šesti měsíců, které tento kurz požaduje. Neověřili jsme ani zásady upgradu nasazení. Proto tento doplněk neuvádí žádný model, který byste měli nasadit: spusťte kontrolu na modelu, který si vyberete |
| Vše ostatní, co popisuje chování při živém běhu | **Nespouštěno** | vychází z Microsoft Learn a ze zdrojového kódu nainstalovaného balíčku |
| Skripty vůči skutečnému projektu v Pythonu 3.11, 3.12 a 3.14 | **Nespouštěno** | tam jsme spustili offline testy, ale nikoli skripty. Náš živý běh používal Python 3.13.14 ve Windows |
| macOS a Linux | **Nespouštěno** | příkazy bash jsou odvozené od příkazů PowerShellu a nebyly spuštěny |
| Kroky na portálu a názvy rolí | **Nespouštěno** | vycházejí z našeho výkladu informací v Microsoft Learn. Na portálu jsme jednotlivé kroky neprováděli a názvy nabídek se mění |
| Novější vydání balíčků | **Nespouštěno** | existují novější vydání než ta připnutá v `requirements.txt`. Upgradujte až po opětovném spuštění offline testů |

## Spuštění offline testů

Testy v `tests/` nevyžadují účet, přihlášení ani připojení k síti. Používají falešné přihlašovací údaje a falešnou službu ve stejném procesu a ověřují každý požadavek vytvořený skripty: cestu koncového bodu, pole těla požadavku, že trasa Responses projektu neobsahuje `api-version`, schéma nástroje a připnutou verzi agenta. Ověřují také vyhodnocovací nástroj, ochranná opatření nástrojů a vyčištění a to, že tento soubor README a `02_model_connections.md` odpovídají kódu: zprávy, které citují, tabulka nákladů, připnuté verze a skript pro výpis v části 2.

```text
python -m unittest discover -s tests
```

Spusťte jej z této složky s aktivním virtuálním prostředím. Při našich bězích to trvalo asi 8 sekund na málo vytíženém počítači a několik minut na velmi vytíženém, většinou kvůli načítání velkých balíčků Pythonu. Na konci by se mělo zobrazit `OK` . Jeden test, který porovnává datovou sadu s kopií z doplňku Foundry Local, se přeskočí, pokud tato složka chybí.

Úspěšné absolvování těchto testů ukazuje, že *kód* vytváří požadavky, které očekáváme. Nedokazuje **však** že je skutečná služba Foundry přijme: živý běh v tabulce výše je samostatnou kontrolou a pokrývá pouze to, co je uvedeno v tabulce.

## Soubory v této složce

| Soubor | Co obsahuje |
|---|---|
| `README.md` | tato lekce |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | vyhledá nasazení a potom odešle jeden prompt prostřednictvím rozhraní Responses API |
| [`02_model_connections.md`](02_model_connections.md) | příručka pro instruktora a cvičení pro studenty pouze pro čtení o nativních nasazeních a připojeních projektů |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | vytvoří, zavolá a odstraní dočasného agenta s promptem |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | spustí stejné otázky prostřednictvím dvou variant Agent Framework a porovná je |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | volitelné: spustí stejné otázky s dovedností agenta založenou pouze na textu i bez ní |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | offline kontroly složky dovednosti (pouze standardní knihovna, bez připojení k síti). Skript 05 ji spustí před jakýmkoli požadavkem |
| [`skills/`](skills/support-triage/SKILL.md) | dovednost, kterou používá skript 05: `support-triage/SKILL.md` a `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | pomocné prvky sdílené skripty: pokyny, vyhodnocovací nástroj, nástroj a chybové zprávy. Neodesílá žádné požadavky přes síť |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 smyšlených otázek se správnými štítky, stejný soubor jako v doplňku Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | přesné verze balíčků, které jsme testovali |
| `tests/` | offline testy |

## Odkazy

* [Nastavení prostředků Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Řízení přístupu na základě rolí pro Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Přehled sady SDK Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Rychlý úvod k rozhraní Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Rychlý úvod k agentovi s promptem](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Připojené modely](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry jako poskytovatel modelů](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: dovednosti agentů](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), které odkazují na otevřenou specifikaci Agent Skills
* [Kvóty](https://learn.microsoft.com/azure/foundry/how-to/quota) a [dostupnost v oblastech](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Typy nasazení](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) a [fakturace podle zajištěné propustnosti](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Principy fakturace](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [odhad nákladů](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) a [správa nákladů](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Harmonogram vyřazování modelů](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Instalace Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Co dál

* Přečtěte si [`02_model_connections.md`](02_model_connections.md) pokud jste jej přeskočili.
* Podívejte se, jak si vede model ve vašem vlastním počítači ve srovnání s modelem v [Foundry Local](../X2-FoundryLocal/README.md).
* Přečtěte si v kurzu [lekci AI Ethics](../../7-Ethics/README.md), a dodržujte návyky z cvičení Evaluation: uvádějte jmenovatel, ručně zkontrolujte jednu chybu a nikdy si skóre nevymýšlejte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->