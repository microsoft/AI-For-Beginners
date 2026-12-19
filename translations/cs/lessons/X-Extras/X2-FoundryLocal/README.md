# Spusťte malý jazykový model na vlastním počítači pomocí Foundry Local

Vítejte! Toto nepovinné rozšíření vám ukáže, jak spustit **jazykový model** (program, který čte text a vytváří text) zcela **na vlastním počítači**. Požadovaný postup nevyžaduje účet, klíč ani platbu a žádný model se nestáhne, dokud to sami nepotvrdíte.

Modelu zadáte dvě jednoduché úlohy. Nejprve roztřídí 20 smyšlených dotazů na podporu kurzu do pěti kategorií a vy potom **ohodnotíte** jeho odpovědi pomocí běžných pravidel v Pythonu. Poté odpoví na otázku tak, že požádá o jednoduchou funkci pro vyhledávání, která pouze čte data (o **nástroj**) uvádějící, která lekce se věnuje určitému tématu. Velmi malý model dělá spoustu chyb, a právě o to v této lekci jde: chyby změříte, některé z nich ručně prozkoumáte a rozhodnete, nakolik můžete modelu důvěřovat.

Na této lekci nezávisí žádná jiná, takže ji můžete přeskočit a vrátit se k ní, kdykoli budete chtít.

## Co se naučíte

* Co je Foundry Local a jak spustit model pomocí jeho sady Python SDK
* Jak zjistit informace o modelu (velikost, licence, zařízení) *než* potvrdíte jeho stažení
* Jak odeslat jednu chatovou zprávu a přečíst si odpověď, počet tokenů i dobu zpracování
* Jak ohodnotit model na 20 označených otázkách a proč je nutné uvést *jmenovatel* („6 z 20“, nikoli jen procento)
* Jak ručně zkontrolovat jednu chybnou odpověď a rozhodnout, zda jde o chybu modelu, sporné označení nebo problém s hodnocením
* Jak může model bezpečně zavolat nástroj: zkontrolovat argumenty, spustit funkci pouze pro čtení a odeslat výsledek zpět

## Co je Foundry Local?

**Foundry Local** je běhové prostředí společnosti Microsoft pro spouštění modelů AI na vlastním zařízení. Poskytuje sadu Python **SDK** (sada pro vývoj softwaru: balíček, který umožňuje vašemu kódu službu používat), katalog modelů připravených pro běžné počítače a automatické využití hardwaru s procesorem CPU jako záložní možností. Každý model může být dostupný v několika *variantách*. Varianta je jedna sestava modelu určená pro určitý druh hardwaru: procesor (CPU)grafická karta (GPU) nebo neurální procesor (NPU). Tato lekce vždy používá variantu pro CPU, aby všichni studenti měli stejný typ běhu.

Pomocí SDK model běží **přímo ve vašem vlastním programu v Pythonu**, takže nemusíte spouštět samostatný server. Foundry Local má také nástroj příkazového řádku (který je stále ve fázi předběžného vydání) a volitelný místní webový server. Tato lekce nepoužívá ani jedno.

Je to soukromé? Dokumentace společnosti Microsoft uvádí, že výzvy a odpovědi se zpracovávají v zařízení a že Foundry Local může stále používat síť ke stahování modelů a komponent i pro volitelnou diagnostiku. Nepotřebuje předplatné Azure. Místní spuštění ponechá váš text na počítači, ale nezaručuje, že model bude správný nebo neškodný. Než model použijete k čemukoli skutečnému, přečtěte si proto část Odpovědné používání.

Několik pojmů používaných v této lekci:

| Pojem | Co zde znamená |
|---|---|
| model | velký soubor čísel, který převádí váš text na odpověď |
| alias | krátký název modelu v katalogu, například `qwen2.5-0.5b` (předpona `0.5b` znamená přibližně půl miliardy upravitelných čísel, což je ve srovnání s modely, na kterých stojí hostované chatovací služby, velmi málo) |
| token | malá část textu, zhruba krátké slovo nebo část slova |
| správné označení | odpověď, kterou jsme určili jako správnou *předtím, než* otázku uviděl jakýkoli model |
| jmenovatel | celkový počet, vůči kterému se skóre počítá: ve výrazu „6 z 20“ je jmenovatelem 20 |
| nástroj | běžná funkce, o jejíž spuštění může model *požádat* váš kód |

## Než začnete

| Co potřebujete | Podrobnosti |
|---|---|
| Python | 3.11 až 3.14, což je rozsah deklarovaný připnutou verzí SDK. Lekci jsme spustili se skutečným modelem v Pythonu 3.13.14 a jednotkové testy jsme provedli ve všech verzích tohoto rozsahu (viz [Co jsme testovali a co ne](#what-we-tested-and-what-we-did-not)) |
| Místo na disku | přibližně 300 MB pro balíčky Pythonu a dalších 822 MB pro testovaný model po potvrzení jeho stažení |
| Paměť | v našich bězích skript v maximu využil přibližně 1,6 GB |
| Čas | vyhraďte si několik minut. V našich bězích trvalo spuštění SDK 20 až 36 sekund a celá lekce 97 sekund (náš nejrychlejší běh skriptu) až 213 sekund (běh notebooku) na vytíženém počítači |
| Účet, klíč nebo platba | nic z toho |
| Testováno na | notebooku s Windows 11 x64, kde model běžel na CPU (viz Rozdíly mezi platformami) |

Pokud jste si ještě nenastavili Python pro kurz, začněte zde: [Jak spouštět kód](../../0-course-setup/how-to-run.md).

## Instalace

Otevřete v této složce terminál (`lessons/X-Extras/X2-FoundryLocal`) a vytvořte **virtuální prostředí**. Jde o soukromou složku s balíčky, aby tato lekce neměnila ostatní prostředí Pythonu.

V systému Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

V systému macOS nebo Linux (testovali jsme pouze příkazy pro Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` musí vypsat verzi od 3.11 do 3.14. Pokud místo toho používáte prostředí conda z kurzu, spusťte `python --version` nejprve tam, protože toto SDK se nenainstaluje do starších ani novějších verzí. `pip install -r requirements.txt` poté nainstaluje SDK a jeho závislosti; jde o jediný krok instalace. Nástroj příkazového řádku Foundry Local instalovat nemusíte.

Skript už nic dalšího nepotřebuje. Chcete-li spustit **notebook** z nového virtuálního prostředí, potřebuje toto prostředí také jádro notebooku: spusťte `pip install ipykernel` tam (notebook jsme spustili pomocí `ipykernel` 7.4.0), případně použijte prostředí conda z kurzu, které už toto jádro obsahuje.

### Proč právě tato verze SDK?

`requirements.txt` obsahuje jeden řádek: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** záměrně připíná jednu verzi. Vybrali jsme nejnovější verzi, která prošla našimi kontrolami, nikoli nejnovější dostupnou verzi: dne 2026-12-11 byla na použitém indexu balíčků nejnovější verze 2.5.0. V malém testu nástroje, který není součástí této složky (jeden nástroj pro počasí a následný druhý požadavek, který odeslal výsledek nástroje zpět), verze 2.4.1 použila výsledek v odpovědi, ale verze 2.5.0 provedla stejné volání nástroje a potom odpověděla „Omlouvám se, ale s tímto požadavkem nemohu pomoci.“ Tento test jsme spustili s verzemi 2.4.1 a 2.5.0 dne 2026-12-11. Dřívější kontroly verzí 2.2.1, 2.3.0, 2.3.1 a 2.4.0 také poskytly správnou odpověď, ale neopakovali jsme je. Běžný chat ve verzi 2.5.0 fungoval. Test použil jeden velmi malý model, takže nemůžeme říct, zda se problém týká i větších modelů; vlastní skript této lekce jsme ve verzi 2.5.0 nespustili. Připínáme verzi 2.4.1. Pokud budete chtít později novější SDK, předtím, než mu začnete důvěřovat, znovu spusťte jednotkové testy a krok s nástrojem.
* **`; python_version < "3.15"`** je *značka*. Říká nástroji pip, aby tento řádek použil pouze v Pythonu starším než 3.15, protože metadata samotného SDK uvádějí podporu Pythonu 3.11 až 3.14. V Pythonu 3.15 pip vypíše `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` a nic nenainstaluje; skript se pak zastaví s jasnou zprávou (viz Řešení potíží).
* Balíček se jmenuje **`foundry-local-sdk`**. Balíček s názvem `foundry-local` (bez `-sdk`) není toto SDK, proto ho neinstalujte.

### Zkontrolujte instalaci (Žádný model se nestáhne)

```powershell
python foundry_local_labeller.py --list
```

Tím se spustí Foundry Local, vypíší se modely, které lze v této lekci použít, a žádný model se nestáhne. V našich bězích trvalo první spuštění 20 až 36 sekund. Seznam je záměrně omezený: model musí uvádět, že jeho licence je `apache-2.0` nebo `mit`, musí mít variantu pro CPU a musí jít o textový model pro chat nebo programování.

*Ukázkový běh z 2026-12-11, notebook s Windows 11 x64, Python 3.13.14, SDK 2.4.1 (výňatek: tři řádky skutečného výstupu příkazu `--list` a vynechané ostatní řádky):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Každý řádek uvádí alias, velikost stahovaného souboru, zda SDK našlo model ve složce, kterou prohledalo (`downloaded`)a zda katalog uvádí, že model podporuje volání nástrojů. Poslední údaj je tvrzení vydavatele, nikoli důkaz, proto ho tato lekce ověřuje skutečným úplným cyklem v části „Nechte model zavolat nástroj“. Testovali jsme pouze `qwen2.5-0.5b`. Ostatní řádky ukazují, co nabízí váš vlastní katalog.

Zde `downloaded=no` se tento údaj vypsal, přestože model už v počítači byl, protože jsme skriptu neřekli, kde se modely nacházejí. Vysvětlení najdete v částech „Než stáhnete“ a „Řešení potíží“.

## Než stáhnete

Model je velký soubor, takže lekce by ho nikdy neměla stahovat bez vašeho vědomí. Tato lekce to nedělá. Pokud model chybí, skript vždy nejprve vypíše informace, zastaví se a stáhne ho pouze tehdy, když přidáte `--consent-download` (v notebooku, pokud změníte `I_CONSENT_TO_DOWNLOAD` na `True`).

| Situace | Co se stane |
|---|---|
| Model už je v počítači | Není co stahovat a lekce pokračuje |
| Model chybí a stahování jste nepotvrdili | Skript vypíše informace, oznámí, že se nic nestáhlo, a skončí s návratovým kódem 2 |
| Model chybí a přidali jste `--consent-download` | Skript ho stáhne, vypíše jeden řádek za každých 10 procent a pokračuje |

Informace zahrnují alias, přesnou variantu, zařízení, velikost stahovaného souboru, licenci a složku, do které by se soubory uložily. Zde je výstup, který jsme viděli v počítači, kde byla výchozí složka modelů SDK prázdná:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Ukázkový běh z 2026-12-11, notebook s Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (skutečný výstup, návratový kód 2, nic se nestáhlo):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Než potvrdíte stažení, přečtěte si tyto informace. Ověřte, že máte dost místa na disku a že vám vyhovuje použité připojení, a přečtěte si licenci modelu. Uvedená licence je tvrzením vydavatele, proto si před tím, než na modelu postavíte cokoli, přečtěte skutečné znění licence. Potvrzení provedete takto:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Samotné stažení jsme nespustili, protože model už byl v použitém počítači, takže nemáme skutečný výstup stahování, který bychom mohli ukázat. Logiku rozhodování pokrývají jednotkové testy, které používají falešný model.

Pokud jste už stáhli modely pomocí nástroje příkazového řádku Foundry Local, SDK může hledat v jiné složce než v té, kterou používá tento nástroj. V našem počítači tomu tak bylo: SDK uvedlo `cached: False` dokud jsme nepřidali `--cache-dir <folder with your downloaded models>`. Nástroj příkazového řádku pomocí svého příkazu `foundry cache location` zobrazí svou složku.

## ✍️ Příklad: [Označování otázek a volání nástroje pomocí Foundry Local](X2-FoundryLocal.ipynb)

Otevřete [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook a spouštějte jeho buňky postupně. Vyberte jádro (prostředí Pythonu) ve kterém jste spustili `pip install -r requirements.txt`. Notebook postupně vysvětluje jednotlivé kroky a obsahuje uložený výstup jednoho skutečného běhu, se kterým můžete své výsledky porovnat. Žádný model se nestáhne, pokud nezměníte `I_CONSENT_TO_DOWNLOAD`.

Dáváte přednost terminálu? Stejnou lekci spustíte jako skript z této složky:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Možnost | Co dělá |
|---|---|
| `--alias` | Alias modelu, který se má použít. Je povinný a nemá výchozí hodnotu. `qwen2.5-0.5b` je alias, který jsme *testovali*, nejde o doporučení |
| `--list` | Vypíše modely, které lze v této lekci použít, a poté skončí |
| `--cache-dir` | Složka, ve které jsou stažené modely. Pokud ji neuvedete, použije se výchozí složka SDK |
| `--consent-download` | Potvrdí stažení modelu, pokud chybí |
| `--system-prompt-file` | Použije vlastní systémovou výzvu z textového souboru namísto vestavěné výzvy |
| `--limit N` | Použije pouze prvních N otázek. Jmenovatelem skóre pak bude N |
| `--skip-tool` | Přeskočí úplný cyklus s nástrojem |
| `--results-json` | Zapíše nezpracované odpovědi, časy a skóre do souboru JSON |
| `--questions` | Použije jiný soubor s označenými otázkami |

Skript skončí s kódem 0, když doběhne, s kódem 1, když se něco pokazí, a s kódem 2, když něco přeskočí (například alias, který není v katalogu, nebo model, který není stažený, pokud k tomu nebyl udělen souhlas).

`qwen2.5-0.5b` je velmi malý model ze starší rodiny. Novější malý model může být lepší, ale žádný jiný model jsme netestovali a každý nový model by vyžadoval vlastní rozhodnutí o stažení a vlastní kontroly.

Níže uvedené výstupy pocházejí z našich spuštění skriptu a notebooku. Všechny jsou skutečné a žádný nebyl upraven, kromě případů, kdy je blok označen jako „výňatek“.

> **Ukázkové spuštění 2026-12-11, notebook s Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB paměti; model běžel na procesoru; počítač byl sdílen s dalšími programy a v danou chvíli vytížený), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Model už byl v tomto počítači a nasměrovali jsme `--cache-dir` na něj. Vaše časy se budou lišit.

## Jedno dokončení chatu

Dokončení **chatu** je jedna otázka a jedna odpověď. Skript načte model do paměti (9,2 sekundy při spuštění notebooku) a požádá ho, aby jednou větou vysvětlil perceptron; odpověď je omezena na 80 tokenů, aby pomalý počítač nemusel čekat na dlouhou esej.

*Ukázkové spuštění 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (spuštění skriptu, výňatek):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Čeho si všimnout:

* Odpověď končí uprostřed věty. `finish: length` znamená, že ji ukončil náš limit 80 tokenů, nikoli model. `finish: stop` by znamenalo, že model skončil sám.
* Požádali jsme o *jednu* větu a dostali jich několik. Malé modely často ignorují pokyny týkající se délky.
* Plynulost není totéž co správnost. „Binární klasifikace“ znamená dvě třídy, ale odpověď říká „dvě nebo více skupin“. Hladce znějící text může skrývat chybu, proto zbytek lekce odpovědi hodnotí, místo aby věřil tomu, jak znějí.
* Teplota je 0, což znamená, že model vždy zvolí nejpravděpodobnější další token, takže stejná otázka by měla vést ke stejné odpovědi. Díky tomu jsou výsledky *opakovatelné*. Neznamená to, že jsou správné.

## Označení otázek a hodnocení odpovědí

`support_questions.json` obsahuje 20 **vymyšlených** otázek, které by mohl položit student tohoto kurzu, bez použití skutečných údajů o studentech. Každá má správné označení. Označení je pět (`setup`, `notebook`, `concept`, `ethics` a `other`) a pro každé označení jsou čtyři otázky. Program, který by vždy hádal *stejné* označení, by správně odpověděl na 4 z 20 otázek; stejně by v průměru dopadlo náhodné hádání (jedna z pěti). To je výsledek, který musí model překonat, aby ukázal, že je k něčemu užitečný.

Systémový **prompt** je pokyn, který si model přečte před každou otázkou. Toto je vestavěný prompt:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Každá otázka se modelu předává jako `Question: <the question>` a následuje po ní `Label:`, v nově zahájené chatovací relaci, takže žádná otázka nevidí jinou. Každá odpověď je omezena na 16 tokenů.

Modely neodpovídají vždy jedním čistým slovem, proto je hodnoticí program přísný a jednoduchý. `normalise_answer` odstraní mezery na obou koncích, převede odpověď na malá písmena a ponechá její **první souvislou řadu písmen**. Takže `Setup.` a `**Setup**` se změní na `setup`, zatímco `I think this is about ethics` se změní na `i`, což není označení. Prázdná odpověď nebo odpověď, která není jedním z pěti označení, se počítá jako **neplatná**. Je nesprávná a stále se započítává do celkového počtu 20. S tímto pravidlem můžete nesouhlasit. Je to pravidlo, které *jsme* napsali, a jiné pravidlo by vedlo k jinému skóre.

`score_labels` porovná normalizované odpovědi se správnými označeními. Vrací počet správných odpovědí, celkový počet (jmenovatele), počet neplatných odpovědí a **matici záměn**: s jedním řádkem pro každé správné označení a jedním sloupcem pro každou odpověď, takže správné odpovědi leží na diagonále. Nevypisuje procenta, protože procentní údaj z 20 otázek působí přesněji, než ve skutečnosti je.

*Ukázkové spuštění 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (spuštění skriptu s vestavěným promptem, výňatek):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Jak tomu rozumět:

* Model správně zodpověděl **6 z 20** otázek, zatímco při neustálém hádání jednoho označení by správně odpověděl na 4 z 20. O dvě otázky více **není** důkazem dobrého klasifikátoru a při pouhých 20 otázkách může výsledek změnit jedna nebo dvě odpovědi.
* Model **nikdy** neodpověděl `concept` ani `other`. Odpověděl `notebook` osmkrát a `ethics` sedmkrát, takže 15 z 20 odpovědí tvořila jen tato dvě slova.
* Tři z 20 odpovědí byly **neplatné**: `activation`, `convolutions` a `language` jsou slova převzatá z otázky, nikoli označení.
* Odpovědi jsou krátké (celkem 37 tokenů v dokončeních pro všech 20 odpovědí), ale pokyny a otázka se posílají znovu při každém volání. Odtud pochází 2636 tokenů promptu.
* Časy jsou naměřené na vytíženém sdíleném počítači. Stejných 20 otázek zabralo při tomto spuštění skriptu 70,21 sekundy a při spuštění notebooku 84,74 sekundy; v obou případech vzniklo stejných 20 nezpracovaných odpovědí.

### Poctivý přehled jediné změny promptu

Po prvním spuštění jsme zkusili **jednu** změnu promptu: poslední řádek, `Reply with the label only: one lowercase word and nothing else.`, se změnil na `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Zde jsou všechna naše spuštění:

| Spuštění (skript nebo notebook) | Prompt | Správně | Neplatné | Čas pro 20 volání |
|---|---|---|---|---|
| Skript | Vestavěný | 6 z 20 | 3 z 20 | 70,21 s |
| Notebook | Vestavěný | 6 z 20 | 3 z 20 | 84,74 s |
| Skript | Změněný poslední řádek | 7 z 20 | 4 z 20 | 47,83 s |

* Změněný řádek změnil **15 z 20 odpovědí** (po normalizaci zůstalo stejných jen 5), přesto se skóre posunulo o jednu otázku (ze 6 na 7 z 20) a počet neplatných odpovědí se změnil z 3 na 4. Změna skóre o jednu otázku z 20 je šum, nikoli pokrok.
* Změnilo se, na co model nedokázal odpovědět. S vestavěným promptem nikdy neodpověděl `concept` ani `other`. Se změněným řádkem nikdy neodpověděl `setup` ani `notebook`.
* Prompt jsme upravili *poté, co jsme* si přečetli chyby modelu u stejných 20 otázek, takže výsledek 7 z 20 **není spravedlivým odhadem** toho, jak by si změněný prompt vedl u nových otázek. Otázky i prompt mají navíc stejné autory. Všechna tato čísla berte jako cvičení do výuky, nikoli jako benchmark.

## Ručně rozebrat jednu chybu

Skóre skryje *proč* byla odpověď nesprávná, proto skript při dokončení označování vypíše seznam všech otázek, které nebyly vyhodnoceny jako správné (14 z 20 v uvedeném spuštění), spolu s nezpracovanou odpovědí. Některé z nich si sami přečtěte. Zde je jeden rozbor krok za krokem.

*Ukázkové spuštění 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (spuštění skriptu, výňatek: 2 ze 14 položek):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Ukázkový rozbor otázky q17**

1. **Přečtěte si otázku.** Uvádí konkrétní notebook lekce a buňku v něm. Prompt říká, že `notebook` znamená „problém nebo otázku týkající se spuštění konkrétního notebooku lekce“, takže správné označení odpovídá promptu.
2. **Přečtěte si ostatní definice v promptu.** `setup` znamená „instalaci nebo konfiguraci softwaru, prostředí, jader, hardwaru nebo cloudových pracovních prostorů“. Uvádí *jádra*, a jádro, které se při načítání obrázků stále restartuje, může mít problém s pamětí, což je záležitost hardwaru. Prompt ukazuje oběma směry.
3. **Vyneste závěr.** Jde o **obhajitelné správné označení** spolu s překrývajícími se definicemi označení. Nejde o jednoznačnou chybu modelu: jiný čtenář by mohl rozumně zvolit `setup`.
4. **Rozhodněte, co udělat.** Ponechte správné označení tak, jak je napsané. Změna označení poté, co jste viděli odpověď modelu, by zvýšila skóre z nesprávného důvodu. Pokud chcete změnit označení nebo definici, udělejte to *před* spuštěním a potom znovu vyhodnoťte všech 20 otázek.

**Ne každá chyba je jako tato.** Přečtěte si otázku q03: „Jaký je rozdíl mezi přeučením a nedostatečným učením?“, která dostala `ethics`. Žádné čtení této otázky nevede k tomu, že by `ethics` bylo správně, takže jde o jasnou chybu modelu. Roztřídění chyb podle typu vám řekne víc než samotné skóre. A kdyby správné označení otázky q17 bylo `setup`, první spuštění by dosáhlo 7 z 20 místo 6: jedno sporné označení může změnit skóre o celou otázku, což ukazuje, jak málo nám 20 otázek může říct.

## Nechte model zavolat nástroj

Nástroj **neboli** (volání funkce *je běžná funkce Pythonu, o jejíž spuštění může model požádat váš kód. Model sám nikdy nic nespouští: zapíše název nástroje a argumenty a*) váš kód rozhodne **zda ji spustí. Nástrojem v této lekci je** . Je záměrně malý a bezpečný: čte pouze tabulku zapsanou přímo v `lookup_lesson(topic)`, neotevírá žádné soubory, nepoužívá síť a vrací název a cestu k lekci nebo `foundry_local_labeller.py`Celý proces má čtyři kroky: `error`.

Nikdy nedůvěřujte argumentům pocházejícím od modelu

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Přicházejí jako text a text může být prázdný, příliš dlouhý, nesprávného typu nebo dokonce nemusí být JSON..** kontroluje název nástroje a argumenty `run_tool_call` před *spuštěním vyhledávání: přesně jeden klíč,* obsahující řetězec o délce 1 až 60 znaků. Tyto volání jsme si vymysleli my `topic`nejde o výstup modelu (Ukázkové spuštění 2026-12-11, SDK 2.4.1):

*spuštění notebooku; v tomto bloku není zapojen žádný model (Nyní skutečný proces s modelem. První krok):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

vynutíme *pomocí* , aby ukázka vždy předvedla volání nástroje. `ToolChoice.REQUIRED`Ukázkové spuštění 2026-12-11, SDK 2.4.1, alias

*spuštění skriptu `qwen2.5-0.5b` (Čeho si všimnout:):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Celý proces proběhl úspěšně

* **Model zapsal.** , náš kód to zkontroloval, spustil vyhledávání a poslal výsledek zpět. Protože jsme první krok vynutili, toto spuštění nám neříká, zda by se model sám rozhodl nástroj použít. To jsme netestovali. `{"topic":"perceptron"}`Porovnejte konečný text s výsledkem nástroje
* **První věta odpovídá názvu.** a složce `Perceptron` model vynechal název souboru `lessons/3-NeuralNetworks/03-Perceptron/` (. Druhá věta `README.md`)nepocházela **z nástroje, který vrátil pouze název a cestu. Doplnil ji model a říká jen velmi málo. Výsledek nástroje může podpořit část odpovědi, ale ne nutně celou odpověď.** na posledním řádku je slabá kontrola
* **`True` Pouze říká, že odpověď zmiňuje složku nebo cestu k lekci. Neříká, že každé tvrzení v odpovědi má oporu..** Cvičení

## Každé cvičení využívá pouze notebook, skript a tuto složku a nevyžaduje žádné další stahování.

Ručně rozebrat jednu chybu

1. **Vyberte ze seznamu chyb jednu otázku, která není.** otázka q17. Zapište otázku, správné označení, nezpracovanou odpověď a svůj závěr: *chyba modelu* sporné správné označení *příliš přísné hodnocení*, *nebo*, *nejasný prompt* Pokud zvolíte „sporné správné označení“, uveďte, jaké označení byste přiřadili a proč. Vzor: *Překonání základního výsledku*. Porovnejte skóre modelu se skóre „vždy hádat jedno označení“ 4 z 20. Je při pouhých 20 otázkách tento rozdíl dostatečně velký, aby něco znamenal? Co byste potřebovali zjistit?

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Porovnejte skóre modelu se skóre „vždy hádat jedno označení“ 4 z 20. Je při pouhých 20 otázkách tento rozdíl dostatečně velký, aby něco znamenal? Co byste potřebovali zjistit??** Porovnejte skóre modelu se skóre „vždy hádat jedno označení“ 4 z 20. Je při pouhých 20 otázkách tento rozdíl dostatečně velký, aby něco znamenal? Co byste potřebovali zjistit?
3. **Změňte prompt a potom proveďte poctivou kontrolu.** Zkopírujte systémový prompt do vlastního textového souboru, změňte jeho znění a spusťte skript s `--system-prompt-file`. Zaznamenejte si každé vyzkoušené znění. Pokud budete znění ladit při pohledu na těchto 20 otázek, nové skóre už nebude férovým odhadem. Napište 5 až 10 **nových** otázek se správnými štítky *předtím, než* je spustíte, a uveďte obě skóre včetně jejich jmenovatelů.
4. **Naučte nástroj nové slovo.** Nástroj zatím nezná slovo „neuron“, takže `lookup_lesson("neuron")` vrátí chybu. V souboru `foundry_local_labeller.py`přidejte `"neuron"` do klíčových slov položky Perceptron v `LESSONS` tabulce, zavolejte `lookup_lesson("neuron")` a ověřte, že nyní vrací lekci Perceptron. Pak spusťte testy jednotek z této složky: `python -m unittest discover -s tests`. Nepotřebují SDK ani model. Nakonec změňte klíčové slovo na `"Neuron"` s velkým počátečním písmenem a spusťte testy znovu. Který test selže a proč selže i vyhledávání? (Nápověda: vyhledávání před porovnáním převede téma na malá písmena.)

## Zodpovědné používání

* **Model s půl miliardou parametrů není dobrý klasifikátor.** Výše uvedené skóre je toho důkazem. Jde také o skóre z 20 smyšlených otázek, které napsali stejní autoři jako prompt, proto ho berte jako cvičení do výuky, nikoli jako benchmark. Nepoužívejte podobný model k rozhodování o skutečných lidech, včetně zpráv skutečných studentů.
* **Ověřujte, co model říká, i po volání nástroje.** Závěrečný text v části „Nechte model zavolat nástroj“ obsahuje tvrzení, které nástroj nikdy nevrátil. Než odpověď zopakujete, porovnejte ji s výsledkem nástroje.
* **Používejte smyšlená data nebo data poskytnutá se souhlasem.** Nevkládejte do modelu skutečné zprávy studentů, osobní údaje ani nic důvěrného, pokud k tomu nemáte oprávnění a nevíte, kam text putuje. Při místním spuštění zůstává *model* ve vašem počítači. Lekce instruuje SDK, aby neodesílalo nepodstatnou telemetrii, ale síťový provoz jsme nekontrolovali, takže nemůžeme zaručit, že z počítače nic neodchází. Stažení modelu samozřejmě síť využívá.
* **Zajistěte nástrojům ochranná omezení.** Ověřujte, co model odesílá, zpřístupněte jen to, co je potřeba, ponechte nástroje jen pro čtení, pokud jejich použití neschválí člověk, a zaznamenávejte, co se spustilo. `lookup_lesson` čte pevně danou tabulku a nic dalšího.
* **Zkontrolujte licenci.** Lekce přijímá pouze modely, jejichž metadata uvádějí `apache-2.0` nebo `mit`. Metadata vyjadřují tvrzení vydavatele, proto si před použitím modelu ověřte jeho licenci.
* **Uvádějte, co jste měřili.** Vždy uvádějte skóre spolu s jeho jmenovatelem, modelem, verzí SDK a promptem a zmiňte, zda jste prompt po zjištění chyb změnili.

## Řešení problémů

Vše níže uvedené je při zkoušení něčeho nového běžné a nic z toho není vaše chyba.

| Co vidíte | Proč se to děje | Co dělat |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Nebo pip vypíše `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Vaše verze Pythonu je novější než rozsah podporovaný SDK | Vytvořte nové virtuální prostředí s Pythonem 3.11 až 3.14 a instalaci opakujte |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | V prostředí, ve kterém se spouští kód, chybí SDK. V notebooku jde o prostředí jádra, nikoli terminálu | Nainstalujte požadavky do tohoto prostředí a restartujte jádro |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Přezdívka je napsaná chybně nebo ji váš katalog neuvádí | Spusťte `--list` a zkopírujte z něj přezdívku. Žádný model se nestáhl |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Jde o krok se souhlasem, nikoli o chybu | Souhlaste pomocí `--consent-download`, nebo si přečtěte další řádek |
| `cached: False` nebo `downloaded=no`, ale model jste už stáhli | SDK hledalo v jiné složce, než ve které se model nachází | Přidejte `--cache-dir <folder with your downloaded models>` (do notebooku, nastavte `CACHE_DIR`) |
| Změnili jste `CACHE_DIR` v notebooku, ale nic se nezměnilo | SDK už v tomto jádře běží a zachovává původní nastavení | Restartujte jádro a znovu spusťte buňky od začátku |
| První spuštění je pomalé nebo celé spuštění trvá několik minut | Naše spuštění SDK trvala 20 až 36 sekund a na vytíženém počítači to trvá déle | Počkejte a zavřete programy, které nepotřebujete. Při našich spuštěních skript v nejvyšší zátěži využil asi 1,6 GB paměti |
| Odpověď se zastaví uprostřed věty a zobrazí `finish: length` | Byl dosažen limit tokenů | Zvyšte `max_output_tokens`, nebo odpověď přijměte, jak to záměrně dělá krok označování |
| Vaše skóre se liší od uvedených příkladů | Jiné verze SDK, soubory modelu, hardware nebo prompt vedou k jiným odpovědím | Porovnejte čísla *s jejich jmenovateli*, a porovnávejte druhy chyb, nikoli přesné skóre |
| Po vlastní aktualizaci SDK nástroj v kroku odpovídá „Omlouvám se, s tímto požadavkem nemohu pomoci.“ | To jsme zaznamenali v SDK 2.5.0 při malém testu nástroje (viz „Proč právě tato verze SDK?“) | Vraťte se k připnuté verzi nebo předtím, než nové verzi začnete důvěřovat, znovu spusťte krok nástroje a testy jednotek |
| Krok nástroje se zastaví a zobrazí chybu zmiňující `multi-call assistant turn` (skript vypíše `FAILED: FoundryLocalException: ...`) | Model v jedné odpovědi požádal o dvě volání nástroje, ale `ask_with_tool` vrátí výsledek pouze prvního volání a SDK požaduje výsledek pro každé volání. Při třech spuštěních této lekce jsme se s tím nesetkali (dvou spuštěních skriptu a jednom spuštění notebooku) | Přeskočte krok pomocí `--skip-tool`, nebo změňte `ask_with_tool` tak, aby odpovídal na každé volání: jedno `ToolResultItem` pro každé ID volání, vše v téže následné žádosti |

## Rozdíly mezi platformami

Podle dokumentace Microsoftu podporuje Foundry Local systémy Windows, macOS (s čipy Apple) a Linux. **Tuto lekci jsme spustili na notebooku s Windows 11 x64 a modelem běžícím na CPU.** Notebook má také grafické procesory (GPU) a neuronovou výpočetní jednotku (NPU), ale nepoužili jsme je. Na macOS ani Linuxu jsme lekci nespouštěli, takže nemůžeme říci, zda se tam připnuté SDK nainstaluje ani zda jsou ve vašem katalogu stejné přezdívky a varianty pro CPU. Spusťte `--list` a zjistěte, co váš počítač nabízí. Pokud přezdívka chybí, skript se zastaví s jasnou zprávou a nic nestáhne.

Lekce záměrně požaduje **variantu pro CPU** modelu, aby všichni studenti absolvovali stejný typ běhu. Katalog může nabízet také varianty pro GPU a NPU. Netestovali jsme je a mohou být rychlejší nebo se chovat jinak. Příkazy pro vytvoření a aktivaci virtuálního prostředí se ve Windows liší od macOS a Linuxu (viz Instalace), a výchozí složka pro stažené modely závisí na vašem systému, takže přidejte `--cache-dir` pokud skript nenajde model, který jste už stáhli.

## Co jsme testovali a co ne

| Co | Jak | Stav |
|---|---|---|
| Výpočet skóre, vyhledávací nástroj, kontroly argumentů, normalizace odpovědí, rozhodnutí o souhlasu | 62 testů jednotek s falešným modelem, bez SDK a modelu: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Provedeno |
| Stejných 62 testů jednotek na dalších verzích v daném rozsahu | Stejný příkaz ve Windows 11 x64 s Pythonem 3.11.18, 3.12.16, 3.14.10 a 3.15.2, v prostředích bez SDK (testy ho nepotřebují) | Provedeno |
| Instalace SDK v Pythonu 3.14 | V novém virtuálním prostředí s Pythonem 3.14.10 se nainstalovaly `pip install -r requirements.txt` nainstalovalo `foundry-local-sdk` 2.4.1 a `onnxruntime` 1.31.0 a oba balíčky šlo importovat. I tam prošlo 62 testů. Žádný model se nenačetl | Provedeno (základní) |
| Dokončení chatu, označení 20 otázek a výměna při volání nástroje se skutečným modelem | Skript, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dvě spuštění, jedno se změněným promptem) | Provedeno |
| Notebook | Jedno spuštění od začátku do konce v novém jádře, s modelem už uloženým v počítači | Provedeno |
| Větev se souhlasem | Skript v počítači, kde výchozí složka SDK neobsahovala žádný model | Provedeno |
| Přeskočené zprávy | Neexistující přezdívka (Python 3.13.14) a Python 3.15.2 (suchý běh pip a skript bez SDK) | Provedeno |
| Samotné stažení | | **Neprovedeno** (model už byl v počítači) |
| Skript se skutečným modelem v Pythonu 3.11, 3.12 a 3.14 a instalace SDK v 3.11 a 3.12 | | **Neprovedeno** |
| macOS, Linux, varianty pro GPU a NPU | | **Neprovedeno** |
| Jakýkoli jiný model než `qwen2.5-0.5b`; ponechání výběru nástroje na samotném modelu | | **Neprovedeno** |
| Malý test nástroje v SDK 2.4.1 a 2.5.0, který není součástí této složky | Jeden nástroj pro počasí a poté druhá žádost, která odešle výsledek zpět: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Provedeno |
| SDK 2.5.0 s vlastním skriptem této lekce | | **Neprovedeno** (viz „Proč právě tato verze SDK?“) |

## Kam dál

Pokud chcete místo toho vyzkoušet hostovaný model, podívejte se na [rozšíření Microsoft Foundry](../X3-Foundry/README.md). Tato možnost vyžaduje předplatné Azure a může být zpoplatněna; tato lekce na ní nezávisí. Chcete-li zjistit, jak místní model převádí věty na vektory, vyzkoušejte [rozšíření o vkládání](../X4-Embeddings/README.md).

## Soubory v této složce

| Soubor | Co obsahuje |
|---|---|
| `README.md` | Tato lekce |
| `X2-FoundryLocal.ipynb` | Notebook s uloženým výstupem jednoho skutečného spuštění |
| `foundry_local_labeller.py` | Pomocný kód a skript příkazového řádku: výpočet skóre, vyhledávací nástroj a adaptér Foundry Local |
| `support_questions.json` | 20 smyšlených otázek se správnými štítky |
| `requirements.txt` | Připnutá verze SDK |
| `tests/test_scorer.py` | Offline testy jednotek |

## Odkazy

* [Co je Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Začínáme s Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referenční příručka SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referenční příručka CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (nástroj příkazového řádku je ve verzi Preview)
* [Foundry Local na GitHubu](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->