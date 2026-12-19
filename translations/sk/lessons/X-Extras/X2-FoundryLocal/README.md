# Spustite malý jazykový model vo vlastnom počítači pomocou Foundry Local

Vitajte! Tento voliteľný doplnok ukazuje, ako spustiť **jazykový model** (program, ktorý číta text a vytvára text) úplne **vo vlastnom počítači**. Povinná cesta nevyžaduje účet, kľúč ani platbu a žiadny model sa nestiahne, kým nedáte súhlas.

Modelu zadáte dve malé úlohy. Najprv roztriedi 20 vymyslených otázok na podporu kurzu do piatich kategórií a vy **vyhodnotíte** jeho odpovede pomocou jednoduchých pravidiel v Pythone. Potom odpovie na otázku tak, že zavolá malú vyhľadávaciu funkciu iba na čítanie (nástroj **nástroj**) ktorá vyhľadá lekciu, v ktorej sa preberá určitá téma. Veľmi malý model robí veľa chýb a práve o to v tejto lekcii ide: chyby zmeriate, niektoré z nich si ručne prezriete a rozhodnete sa, nakoľko môžete modelu dôverovať.

Od tejto lekcie nezávisí žiadna z ostatných, takže ju môžete teraz preskočiť a vrátiť sa k nej, kedykoľvek budete chcieť.

## Čo sa naučíte

* Čo je Foundry Local a ako spustiť model pomocou jeho Python SDK
* Ako zistiť informácie o modeli (veľkosť, licencia, zariadenie) *skôr* ako súhlasíte s jeho stiahnutím
* Ako odoslať jednu chatovú správu a prečítať si odpoveď, počty tokenov a časové údaje
* Ako vyhodnotiť model na 20 označených otázkach a prečo skóre potrebuje svoj *menovateľ* („6 z 20“, nielen percento)
* Ako ručne skontrolovať jednu nesprávnu odpoveď a rozhodnúť, či ide o chybu modelu, sporné označenie alebo problém s vyhodnocovaním
* Ako môže model bezpečne zavolať nástroj: skontrolovať argumenty, spustiť funkciu iba na čítanie a odoslať výsledok späť

## Čo je Foundry Local?

**Foundry Local** je runtime od spoločnosti Microsoft na spúšťanie modelov AI vo vašom zariadení. Poskytuje Python **SDK** (súprava na vývoj softvéru: balík, ktorý umožňuje vášmu kódu používať ho), katalóg modelov pripravených na bežné počítače a automatické využívanie vášho hardvéru, pričom ako záložná možnosť slúži procesor. Každý model môže mať viacero *variantov*. Variant je jedna zostava modelu určená pre určitý typ hardvéru: procesor (CPU)grafická karta (GPU) alebo neurónová procesorová jednotka (NPU). V tejto lekcii sa vždy používa variant CPU, aby každý účastník dosiahol rovnaký typ spustenia.

Pomocou SDK model beží **vo vašom vlastnom programe v Pythone**, takže nemusíte spúšťať samostatný server. Foundry Local má aj nástroj príkazového riadka (ktorý je stále v predbežnej verzii) a voliteľný lokálny webový server. Táto lekcia nepoužíva ani jeden z nich.

Je to súkromné? Dokumentácia spoločnosti Microsoft uvádza, že výzvy a odpovede sa spracúvajú v zariadení a že Foundry Local môže naďalej využívať sieť na sťahovanie modelov a komponentov a na voliteľnú diagnostiku. Nevyžaduje predplatné Azure. Pri lokálnom spustení zostáva váš text vo vašom počítači, to však nezaručuje, že model je správny alebo neškodný, preto si pred použitím modelu na čokoľvek skutočné prečítajte časť Zodpovedné používanie.

Niekoľko slov, ktoré sa v tejto lekcii používajú:

| Pojem | Čo tu znamená |
|---|---|
| model | veľký súbor čísel, ktorý premieňa váš text na odpoveď |
| alias | krátky názov modelu v katalógu, napríklad `qwen2.5-0.5b` (znamená `0.5b` má približne pol miliardy nastaviteľných čísel, čo je málo v porovnaní s modelmi, ktoré stoja za hosťovanými chatovacími službami) |
| token | malý úsek textu, približne krátke slovo alebo časť slova |
| správne označenie | odpoveď, ktorú sme označili za správnu *predtým* ako otázku videl ktorýkoľvek model |
| menovateľ | celkový počet, z ktorého sa skóre počíta: v zápise „6 z 20“ je menovateľ 20 |
| nástroj | bežná funkcia, ktorú model môže *požiadať* váš kód, aby spustil |

## Skôr než začnete

| Čo potrebujete | Podrobnosti |
|---|---|
| Python | 3.11 až 3.14, rozsah deklarovaný pripnutou verziou SDK. Lekciu sme spustili so skutočným modelom v Pythone 3.13.14 a jednotkové testy vo všetkých verziách tohto rozsahu (pozrite si [Čo sme testovali a čo nie](#what-we-tested-and-what-we-did-not)) |
| Miesto na disku | približne 300 MB pre balíky Pythonu a ďalších 822 MB pre testovaný model po udelení súhlasu so stiahnutím |
| Pamäť | podľa našich meraní skript pri najvyššom zaťažení využil približne 1,6 GB |
| Čas | vyhraďte si niekoľko minút. Pri našich meraniach spustenie SDK trvalo 20 až 36 sekúnd a celá lekcia 97 sekúnd (najrýchlejšie spustenie skriptu u nás) až po 213 sekúnd (spustenie notebooku) na vyťaženom počítači |
| Účet, kľúč alebo platba | nič z toho |
| Testované na | notebooku so systémom Windows 11 x64, pričom model bežal na CPU (pozrite si Rozdiely medzi platformami) |

Ak ste si ešte nenastavili Python pre kurz, začnite tu: [Ako spustiť kód](../../0-course-setup/how-to-run.md).

## Inštalácia

Otvorte terminál v tomto priečinku (`lessons/X-Extras/X2-FoundryLocal`) a vytvorte **virtuálne prostredie**. Ide o súkromný priečinok s balíkmi, aby táto lekcia nemenila vaše ostatné prostredia Pythonu.

V systéme Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

V systéme macOS alebo Linux (testovali sme iba príkazy pre Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` musí vypísať verziu od 3.11 do 3.14. Ak namiesto toho používate prostredie conda kurzu, spustite `python --version` najprv tam, pretože toto SDK sa neinštaluje do starších ani novších verzií. `pip install -r requirements.txt` potom nainštaluje SDK a všetko potrebné, čo je jediný krok inštalácie. Nástroj príkazového riadka Foundry Local inštalovať nemusíte.

Skript už nič ďalšie nepotrebuje. Ak chcete spustiť **notebook** z nového virtuálneho prostredia, toto prostredie potrebuje aj jadro notebooku: spustite `pip install ipykernel` tam (notebook sme spustili pomocou `ipykernel` 7.4.0), prípadne použite prostredie conda kurzu, ktoré ho už obsahuje.

### Prečo práve táto verzia SDK?

`requirements.txt` obsahuje jeden riadok: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** zámerne pripína jednu verziu. Vybrali sme najnovšiu verziu, ktorá prešla našimi kontrolami, nie najnovšiu existujúcu verziu: 2026-12-11 bola najnovšou verziou v použitom indexe balíkov verzia 2.5.0. V malom teste nástroja, ktorý nie je súčasťou tohto priečinka (jeden nástroj na počasie a potom druhá požiadavka, ktorá odošle výsledok nástroja späť), verzia 2.4.1 použila výsledok v odpovedi, ale verzia 2.5.0 vykonala rovnaké volanie nástroja a potom odpovedala: „Je mi ľúto, ale s touto požiadavkou nemôžem pomôcť.“ Tento test sme spustili s verziami 2.4.1 a 2.5.0 dňa 2026-12-11. Aj predchádzajúce kontroly verzií 2.2.1, 2.3.0, 2.3.1 a 2.4.0 priniesli správnu odpoveď, no test sme nezopakovali. Bežný chat fungoval vo verzii 2.5.0. V teste sa použil jeden veľmi malý model, preto nevieme povedať, či sa to týka aj väčších modelov; vlastný skript tejto lekcie sme vo verzii 2.5.0 nespustili. Pripíname verziu 2.4.1. Ak budete neskôr chcieť novšiu verziu SDK, predtým, ako jej začnete dôverovať, znova spustite jednotkové testy a krok s nástrojom.
* **`; python_version < "3.15"`** je *značka*. Hovorí pip, aby tento riadok použil iba vo verziách Pythonu starších ako 3.15, pretože metadáta samotného SDK uvádzajú podporu Pythonu 3.11 až 3.14. V Pythone 3.15 pip vypíše `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` a nič nenainštaluje; skript sa potom zastaví s jasným hlásením (pozrite si Riešenie problémov).
* Balík sa volá **`foundry-local-sdk`**. Balík s názvom `foundry-local` (bez `-sdk`) nie je toto SDK, preto ho neinštalujte.

### Skontrolujte inštaláciu (Nestiahne sa žiadny model)

```powershell
python foundry_local_labeller.py --list
```

Týmto sa spustí Foundry Local, vypíšu sa modely, ktoré môže táto lekcia použiť, a nestiahne sa žiadny model. Podľa našich meraní prvé spustenie trvalo 20 až 36 sekúnd. Zoznam je zámerne obmedzený: licencia modelu musí byť označená ako `apache-2.0` alebo `mit`, musí mať variant CPU a musí ísť o textový model určený na chat alebo programovanie.

*Ukážkové spustenie z 2026-12-11, notebook so systémom Windows 11 x64, Python 3.13.14, SDK 2.4.1 (úryvok: tri riadky skutočného výstupu príkazu `--list` s vynechanými ostatnými riadkami):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Každý riadok zobrazuje alias, veľkosť na stiahnutie, či SDK našlo model v priečinku, ktorý prehľadalo (`downloaded`), a či katalóg uvádza, že model podporuje volanie nástrojov. Tento posledný údaj je tvrdením vydavateľa, nie dôkazom, preto sa to v lekcii overuje skutočným obojsmerným volaním v časti „Nechajte model zavolať nástroj“. Testovali sme iba `qwen2.5-0.5b`. Ostatné riadky sú uvedené, aby ste videli, aké možnosti ponúka váš vlastný katalóg.

Tu `downloaded=no` sa vypísalo, hoci model už bol v danom počítači, pretože sme skriptu nepovedali, kde sa modely nachádzajú. Vysvetlenie nájdete v častiach „Pred stiahnutím si overte“ a „Riešenie problémov“.

## Pred stiahnutím si overte

Model je veľký súbor, preto by lekcia nikdy nemala nič sťahovať bez vášho vedomia. Táto lekcia to nikdy nerobí. Ak model chýba, skript najprv vypíše informácie a zastaví sa; stiahne ho iba vtedy, keď pridáte `--consent-download` (v notebooku, ak zmeníte `I_CONSENT_TO_DOWNLOAD` na `True`).

| Situácia | Čo sa stane |
|---|---|
| Model už máte v počítači | Nič sa nemusí sťahovať a lekcia pokračuje |
| Model chýba a neudelili ste súhlas | Skript vypíše informácie, oznámi, že sa nič nestiahlo, a zastaví sa s návratovým kódom 2 |
| Model chýba a pridali ste `--consent-download` | Skript ho stiahne, pričom každých 10 percent vypíše jeden riadok, a pokračuje |

Medzi informácie patrí alias, presný variant, zariadenie, veľkosť na stiahnutie, licencia a priečinok, do ktorého by sa súbory uložili. Tu je to, čo sme videli na počítači, v ktorom bol predvolený priečinok modelov SDK prázdny:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Ukážkové spustenie z 2026-12-11, notebook so systémom Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (skutočný výstup, návratový kód 2, nič sa nestiahlo):*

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

Prečítajte si tieto informácie, kým neudelíte súhlas. Skontrolujte, či máte dostatok miesta na disku a či vám vyhovuje použité pripojenie, a prečítajte si licenciu modelu. Uvedená licencia je tvrdením vydavateľa, preto si pred použitím modelu na čokoľvek prečítajte skutočnú licenciu. Súhlas udelíte takto:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Samotné sťahovanie sme nespustili, pretože model už bol v použitom počítači, takže nemáme skutočný výstup sťahovania, ktorý by sme mohli ukázať. Logiku rozhodovania pokrývajú jednotkové testy, ktoré používajú fiktívny model.

Ak ste už stiahli modely pomocou nástroja príkazového riadka Foundry Local, SDK môže hľadať v inom priečinku, než aký použil tento nástroj. Na našom počítači to tak bolo: SDK uvádzalo `cached: False` dovtedy, kým sme nepridali `--cache-dir <folder with your downloaded models>`. Nástroj príkazového riadka pomocou `foundry cache location` zobrazí svoj priečinok.

## ✍️ Príklad: [Označovanie otázok a volanie nástroja pomocou Foundry Local](X2-FoundryLocal.ipynb)

Otvorte [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook a spúšťajte ho bunku po bunke. Vyberte jadro (prostredie Pythonu) v ktorom ste spustili `pip install -r requirements.txt`. Notebook priebežne vysvetľuje jednotlivé kroky a obsahuje uložený výstup jedného skutočného spustenia, aby ste mohli porovnať svoje výsledky. Model sa nestiahne, pokiaľ nezmeníte `I_CONSENT_TO_DOWNLOAD`.

Uprednostňujete terminál? Spustite rovnakú lekciu ako skript z tohto priečinka:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Možnosť | Čo robí |
|---|---|
| `--alias` | Alias modelu, ktorý sa má použiť. Je povinný a nemá predvolenú hodnotu. `qwen2.5-0.5b` je alias, ktorý sme *testovali*, nie odporúčanie |
| `--list` | Vypíše modely, ktoré môže táto lekcia použiť, a potom sa zastaví |
| `--cache-dir` | Priečinok, v ktorom sú uložené stiahnuté modely. Ak ho vynecháte, použije sa predvolený priečinok SDK |
| `--consent-download` | Udelí súhlas so stiahnutím modelu, ak chýba |
| `--system-prompt-file` | Namiesto vstavaného systémového pokynu použije váš vlastný, načítaný z textového súboru |
| `--limit N` | Použije iba prvých N otázok. Menovateľom skóre potom bude N |
| `--skip-tool` | Preskočí obojsmerné volanie nástroja |
| `--results-json` | Zapíše nespracované odpovede, časy a skóre do súboru JSON |
| `--questions` | Použije iný súbor s označenými otázkami |

Skript skončí s kódom 0, keď sa dokončí, s kódom 1, keď sa niečo pokazí, a s kódom 2, keď niečo preskočí (napríklad alias, ktorý nie je v katalógu, alebo model, ktorý nie je stiahnutý, pričom nebol udelený súhlas so stiahnutím).

`qwen2.5-0.5b` je veľmi malý model zo staršej rodiny. Novší malý model by mohol podať lepší výkon, ale žiadny iný model sme netestovali a každý nový model by si vyžadoval samostatné rozhodnutie o stiahnutí a vlastné kontroly.

Nižšie uvedené výstupy pochádzajú z našich spustení skriptu a notebooku. Všetky sú skutočné a žiadny nebol upravený, s výnimkou prípadov, keď je blok označený ako „výňatok“.

> **Ukážkové spustenie 2026-12-11, notebook so systémom Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB pamäte; model bežal na procesore; počítač bol zdieľaný s inými programami a v tom čase vyťažený), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Model už bol v tomto počítači a nasmerovali sme `--cache-dir` naň. Vaše časy sa budú líšiť.

## Jedno dokončenie chatu

Jedno **dokončenie chatu** je jedna otázka a jedna odpoveď. Skript načíta model do pamäte (9,2 sekundy pri spustení notebooku) a požiada ho, aby jednou vetou vysvetlil perceptrón. Odpoveď je obmedzená na 80 tokenov, aby pomalý počítač nemusel čakať na dlhú esej.

*Ukážkové spustenie 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (spustenie skriptu, výňatok):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Na čo si všimnúť:

* Odpoveď sa končí uprostred vety. `finish: length` znamená, že ju ukončil náš limit 80 tokenov, nie model. `finish: stop` by znamenalo, že model skončil sám.
* Požiadali sme o *jednu* vetu a dostali ich niekoľko. Malé modely často ignorujú pokyny týkajúce sa dĺžky.
* Plynulosť neznamená správnosť. „Binárna klasifikácia“ znamená dve triedy, odpoveď však hovorí „dve alebo viac skupín“. Plynulý text môže zakryť chybu, preto sa vo zvyšku lekcie odpovede hodnotia namiesto toho, aby sme dôverovali tomu, ako znejú.
* Teplota je 0, čo znamená, že model vždy vyberie najpravdepodobnejší nasledujúci token, takže tá istá otázka by mala priniesť rovnakú odpoveď. Vďaka tomu sú výsledky *opakovateľné*. To však neznamená, že sú správne.

## Označenie otázok a hodnotenie odpovedí

`support_questions.json` obsahuje 20 **vymyslených** otázok, ktoré by mohol poslať účastník tohto kurzu, bez použitia skutočných údajov o účastníkoch. Každá má referenčný štítok. Existuje päť štítkov (`setup`, `notebook`, `concept`, `ethics` a `other`) a ku každému štítku štyri otázky. Program, ktorý by vždy hádal *rovnaký* štítok, by mal 4 správne odpovede z 20; v priemere by rovnako dopadlo aj náhodné hádanie (jedna pätina). Model musí prekonať túto hodnotu, aby ukázal, že dokáže čokoľvek užitočné.

Systémový **prompt** je pokyn, ktorý si model prečíta pred každou otázkou. Toto je vstavaný prompt:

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

Každá otázka sa modelu odošle ako `Question: <the question>` a za ňou nasleduje `Label:`, v novej chatovej relácii, takže model pri jednej otázke nikdy nevidí inú. Každá odpoveď je obmedzená na 16 tokenov.

Modely nie vždy odpovedajú jedným čistým slovom, preto je hodnotenie prísne a jednoduché. `normalise_answer` odstráni medzery na oboch koncoch, prevedie odpoveď na malé písmená a ponechá jej **prvú súvislú sekvenciu písmen**. Takže `Setup.` a `**Setup**` sa zmenia na `setup`, a `I think this is about ethics` sa zmení na `i`, čo nie je štítok. Prázdna odpoveď alebo odpoveď, ktorá nie je jedným z piatich štítkov, sa počíta ako **neplatná**. Je nesprávna a stále sa započítava do celkového počtu 20. S týmto pravidlom nemusíte súhlasiť. Je to pravidlo, ktoré *sme* stanovili, a iné pravidlo by prinieslo iné skóre.

`score_labels` porovná normalizované odpovede s referenčnými štítkami. Vráti počet správnych odpovedí, celkový počet (menovateľ), počet neplatných odpovedí a **maticu zámen**: jeden riadok pre každý referenčný štítok a jeden stĺpec pre každú odpoveď, takže správne odpovede sú na uhlopriečke. Percento sa nevypisuje, pretože percento z 20 otázok pôsobí presnejšie, než v skutočnosti je.

*Ukážkové spustenie 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (spustenie skriptu so vstavaným promptom, výňatok):*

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

Ako to čítať:

* Model správne zodpovedal **6 z 20** otázok, v porovnaní so 4 z 20 pri vždy rovnakom hádaní štítku. O dve otázky viac je **nie** dôkazom kvalitného klasifikátora a pri iba 20 otázkach môže výsledok zmeniť jedna či dve odpovede.
* Model **nikdy** neodpovedal `concept` ani `other`. Odpovedal `notebook` 8-krát a `ethics` 7-krát, takže 15 z 20 odpovedí tvorili iba tieto dve slová.
* Tri z 20 odpovedí boli **neplatné**: `activation`, `convolutions` a `language` sú slová skopírované z otázky, nie štítky.
* Odpovede sú krátke (37 tokenov v dokončeniach pri všetkých 20 odpovediach), ale pokyny a otázka sa posielajú znova pri každom volaní. Odtiaľ pochádza 2636 tokenov promptu.
* Časy boli namerané na vyťaženom zdieľanom počítači. Odpovedanie na tých istých 20 otázok trvalo pri tomto spustení skriptu 70,21 sekundy a pri spustení notebooku 84,74 sekundy; notebook priniesol aj rovnakých 20 nespracovaných odpovedí.

### Úprimný opis jednej zmeny promptu

Po prvom spustení sme vyskúšali **jednu** zmenu promptu: posledný riadok, `Reply with the label only: one lowercase word and nothing else.`, sa zmenil na `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Tu sú všetky naše spustenia:

| Spustenie (skript alebo notebook) | Prompt | Správne | Neplatné | Čas na 20 volaní |
|---|---|---|---|---|
| Skript | Vstavaný | 6 z 20 | 3 z 20 | 70,21 s |
| Notebook | Vstavaný | 6 z 20 | 3 z 20 | 84,74 s |
| Skript | Zmenený posledný riadok | 7 z 20 | 4 z 20 | 47,83 s |

* Zmenený riadok zmenil **15 z 20 odpovedí** (po normalizácii zostalo rovnakých iba 5), no skóre sa posunulo o jednu otázku (zo 6 na 7 z 20) a počet neplatných odpovedí stúpol z 3 na 4. Zmena skóre o jednu otázku z 20 je šum, nie pokrok.
* Zmenilo sa slepé miesto modelu. Pri vstavanom prompte nikdy neodpovedal `concept` ani `other`. Pri zmenenom riadku nikdy neodpovedal `setup` ani `notebook`.
* Prompt sme upravili *po* prečítaní chýb modelu v tých istých 20 otázkach, takže výsledok 7 z 20 **nie je férovým odhadom** toho, ako by si zmenený prompt počínal pri nových otázkach. Otázky aj prompt majú navyše rovnakých autorov. Všetky tieto čísla berte ako cvičenie v triede, nie ako benchmark.

## Ručne preskúmajte jednu chybu

Skóre skrýva *prečo* bola odpoveď nesprávna, preto skript ukončuje označovanie zoznamom všetkých otázok, ktoré neboli vyhodnotené ako správne (14 z 20 v uvedenom spustení), spolu s nespracovanou odpoveďou. Niektoré z nich si sami prečítajte. Tu je jeden prípad preskúmaný krok za krokom.

*Ukážkové spustenie 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (spustenie skriptu, výňatok: 2 zo 14 položiek):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Podrobný rozbor otázky q17**

1. **Prečítajte si otázku.** Uvádza konkrétny výučbový notebook a bunku v ňom. Prompt hovorí, že `notebook` znamená „problém alebo otázku týkajúcu sa spustenia konkrétneho výučbového notebooku“, takže referenčný štítok zodpovedá promptu.
2. **Prečítajte si ostatné definície v prompte.** `setup` znamená „inštalovanie alebo konfiguráciu softvéru, prostredí, jadier, hardvéru alebo cloudových pracovných priestorov“. Uvádza *jadrá*, a jadro, ktoré sa pri načítavaní obrázkov neustále reštartuje, môže mať problém s pamäťou, čo súvisí s hardvérom. Prompt teda naznačuje obe možnosti.
3. **Vyneste záver.** Ide o **diskutabilný referenčný štítok** a zároveň sa definície štítkov prekrývajú. Nie je to jednoznačná chyba modelu: druhý čitateľ by mohol rozumne zvoliť `setup`.
4. **Rozhodnite sa, čo urobiť.** Ponechajte referenčný štítok v pôvodnej podobe. Zmena štítku po tom, čo ste videli odpoveď modelu, by zvýšila skóre z nesprávneho dôvodu. Ak chcete zmeniť štítok alebo definíciu, urobte to *pred* spustením a potom znova vyhodnoťte všetkých 20 otázok.

**Nie každá chyba je takáto.** Prečítajte si otázku q03: „Aký je rozdiel medzi preučením a nedostatočným učením?“, ktorá dostala `ethics`. Žiadne čítanie tejto otázky nevedie k tomu, že by bola `ethics` správna, takže ide o obyčajnú chybu modelu. Zoradenie chýb podľa druhu vám povie viac než samotné skóre. A keby bol referenčný štítok otázky q17 `setup`, prvé spustenie by dosiahlo 7 z 20 namiesto 6: jediný diskutabilný štítok môže zmeniť skóre o celú otázku, čo ukazuje, ako málo nám 20 otázok dokáže povedať.

## Nechajte model zavolať nástroj

Nástroj **nástroj** (nazývané aj *volanie funkcie*) je obyčajná funkcia Pythonu, ktorú môže model požiadať váš kód spustiť. Model sám nikdy nič nespúšťa: zapíše názov nástroja a niekoľko argumentov a **váš kód rozhodne** či ho spustí. Nástroj v tejto lekcii je `lookup_lesson(topic)`. Je zámerne malý a bezpečný: číta iba tabuľku zapísanú vnútri `foundry_local_labeller.py`, neotvára súbory, nepoužíva sieť a vráti názov a cestu k lekcii alebo `error`.

Výmena prebieha v štyroch krokoch:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Nikdy nedôverujte argumentom pochádzajúcim od modelu.** Prichádzajú ako text a text môže byť prázdny, príliš dlhý, nesprávneho typu alebo dokonca nemusí byť vo formáte JSON. `run_tool_call` overuje názov nástroja a argumenty *predtým, ako* sa vykoná vyhľadávanie: presne jeden kľúč, `topic`, obsahujúci reťazec s dĺžkou 1 až 60 znakov. Tieto volania sme si vymysleli my (nejde o výstup modelu):

*Ukážkové spustenie 2026-12-11, SDK 2.4.1 (spustenie notebooku; tento blok nepoužíva model):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Teraz skutočná výmena s modelom. Prvý krok *vynútime* pomocou `ToolChoice.REQUIRED`, aby ukážka vždy zobrazila volanie nástroja.

*Ukážkové spustenie 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (spustenie skriptu):*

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

Na čo si všimnúť:

* **Výmena prebehla úspešne.** Model zapísal `{"topic":"perceptron"}`, náš kód to skontroloval, vykonal vyhľadávanie a odoslal výsledok späť. Keďže sme prvý krok vynútili, toto spustenie nám nehovorí, či by sa model sám rozhodol použiť nástroj. To sme netestovali.
* **Porovnajte výsledný text s výsledkom nástroja.** Prvá veta zodpovedá názvu `Perceptron` aj priečinku `lessons/3-NeuralNetworks/03-Perceptron/` (model vynechal názov súboru `README.md`). Druhá veta **nepochádzala** z nástroja, ktorý vrátil iba názov a cestu. Model ju doplnil a nehovorí toho veľa. Výsledok nástroja môže podporovať časť odpovede bez toho, aby podporoval celú odpoveď.
* **`True` na poslednom riadku je slabá kontrola.** Hovorí iba to, že odpoveď spomína priečinok alebo cestu k lekcii. Nehovorí, že každé tvrdenie v odpovedi je podložené.

## Cvičenia

Každé cvičenie využíva iba notebook, skript a tento priečinok a nevyžaduje ďalšie sťahovanie.

1. **Ručne preskúmajte jednu chybu.** Vyberte zo zoznamu chýb jednu otázku, ktorá nie je *otázka* q17. Zapíšte si otázku, referenčný štítok, nespracovanú odpoveď a svoj záver: *chyba modelu*, *diskutabilný referenčný štítok*, *príliš prísne hodnotenie* alebo *nejasný prompt*. Ak zvolíte „diskutabilný referenčný štítok“, uveďte, ktorý štítok by ste priradili a prečo. Vzor:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Prekonajte základnú líniu?** Porovnajte skóre modelu so skóre „vždy hádaj jeden štítok“ 4 z 20. Keď je otázok iba 20, je tento rozdiel dostatočne veľký na to, aby niečo znamenal? Čo by ste ešte potrebovali zistiť?
3. **Upravte prompt a potom ho spravodlivo otestujte.** Skopírujte systémový prompt do vlastného textového súboru, zmeňte jeho znenie a spustite skript s `--system-prompt-file`. Zaznamenajte si každé znenie, ktoré vyskúšate. Ak budete prompt upravovať pri pohľade na týchto 20 otázok, nové skóre už nebude férovým odhadom. Vytvorte 5 až 10 **nových** otázok so správnymi štítkami *predtým, ako* ich spustíte, a uveďte obe skóre aj s ich menovateľmi.
4. **Naučte nástroj nové slovo.** Nástroj zatiaľ nepozná slovo „neuron“, preto `lookup_lesson("neuron")` vráti chybu. V `foundry_local_labeller.py`pridajte `"neuron"` medzi kľúčové slová položky Perceptron v `LESSONS` tabuľke, zavolajte `lookup_lesson("neuron")` a overte, či teraz vráti lekciu Perceptron. Potom z tohto priečinka spustite jednotkové testy: `python -m unittest discover -s tests`. Nepotrebujú SDK ani model. Nakoniec zmeňte kľúčové slovo na `"Neuron"` s veľkým začiatočným písmenom a znova spustite testy. Ktorý test zlyhá a prečo zlyhá aj vyhľadávanie? (Tip: vyhľadávanie pred porovnaním prevedie tému na malé písmená.)

## Zodpovedné používanie

* **Model s pol miliardou parametrov nie je dobrý klasifikátor.** Vyššie uvedené skóre je toho dôkazom. Je to tiež skóre z 20 vymyslených otázok, ktoré vytvorili tí istí autori ako prompt, preto ho považujte za učebné cvičenie, nie za benchmark. Nepoužívajte takýto model na rozhodovanie o skutočných ľuďoch vrátane správ od skutočných študentov.
* **Kontrolujte, čo model hovorí, aj po zavolaní nástroja.** Záverečný text v časti „Nechajte model zavolať nástroj“ obsahuje tvrdenie, ktoré nástroj nikdy nevrátil. Pred zopakovaním odpovede ju porovnajte s výsledkom nástroja.
* **Používajte vymyslené údaje alebo údaje poskytnuté so súhlasom.** Nevkladajte do modelu skutočné správy študentov, osobné údaje ani nič dôverné, pokiaľ na to nemáte oprávnenie a neviete, kam sa text posiela. Pri lokálnom spustení zostáva *model* vo vašom počítači. Lekcia instruuje SDK, aby neposielalo nepodstatnú telemetriu, ale sieťovú prevádzku sme nekontrolovali, takže nemôžeme zaručiť, že z vášho počítača nič neodchádza. Stiahnutie modelu vyžaduje internetové pripojenie.
* **Nastavte nástrojom ochranné zábrany.** Overujte, čo model odosiela, sprístupňujte iba to, čo je potrebné, ponechávajte nástroje iba na čítanie, pokiaľ ich osoba neschváli, a zaznamenávajte, čo sa spustilo. `lookup_lesson` číta pevnú tabuľku a nič iné.
* **Skontrolujte licenciu.** Lekcia prijíma iba modely, ktorých metadáta uvádzajú `apache-2.0` alebo `mit`. Metadáta vyjadrujú tvrdenie vydavateľa, preto si pred použitím modelu prečítajte jeho licenciu.
* **Uveďte, čo ste merali.** Vždy uvádzajte skóre spolu s menovateľom, modelom, verziou SDK a promptom a napíšte, či ste prompt zmenili po tom, ako ste videli chyby.

## Riešenie problémov

Všetko uvedené nižšie je pri skúšaní niečoho nového bežné a nič z toho nie je vaša chyba.

| Čo vidíte | Prečo sa to deje | Čo robiť |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Alebo pip vypíše `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Vaša verzia Pythonu je novšia než rozsah podporovaný SDK | Vytvorte nové virtuálne prostredie s Pythonom 3.11 až 3.14 a znova vykonajte inštaláciu |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | V prostredí, v ktorom sa spúšťa kód, chýba SDK. V notebooku ide o prostredie jadra, nie o prostredie terminálu | Nainštalujte požiadavky do daného prostredia a reštartujte jadro |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias je nesprávne napísaný alebo ho váš katalóg neobsahuje | Spustite `--list` a skopírujte z neho alias. Žiadny model sa nestiahol |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Toto je krok so súhlasom, nie chyba | Vyjadrite súhlas pomocou `--consent-download`, alebo si prečítajte nasledujúci riadok |
| `cached: False` alebo `downloaded=no`, ale model ste už stiahli | SDK hľadalo v inom priečinku, než v ktorom sa nachádza model | Pridajte `--cache-dir <folder with your downloaded models>` (do notebooku a nastavte `CACHE_DIR`) |
| Zmenili ste `CACHE_DIR` v notebooku, ale nič sa nezmenilo | SDK už beží v tomto jadre a zachováva svoje prvé nastavenie | Reštartujte jadro a znova spustite bunky od začiatku |
| Prvé spustenie je pomalé alebo celé spustenie trvá niekoľko minút | V našich spusteniach trvalo spustenie SDK 20 až 36 sekúnd a vyťažený počítač je pomalší | Počkajte a zatvorte programy, ktoré nepotrebujete. V našich spusteniach skript v špičke využil približne 1,6 GB pamäte |
| Odpoveď sa uprostred vety preruší a zobrazí sa `finish: length` | Dosiahol sa limit tokenov | Zvýšte `max_output_tokens`, alebo ju prijmite; krok označovania to zámerne robí |
| Vaše skóre sa líšia od tu uvedených príkladov | Iná verzia SDK, súbory modelu, hardvér alebo prompt vedú k iným odpovediam | Porovnajte čísla *s ich menovateľmi*, a porovnajte typy chýb, nie presné skóre |
| Po vlastnej aktualizácii SDK nástroj v kroku s nástrojom odpovie „Je mi ľúto, ale s touto požiadavkou nemôžem pomôcť.“ | To sme zaznamenali pri SDK 2.5.0 v malom teste nástroja (pozrite si časť „Prečo práve táto verzia SDK?“) | Vráťte sa k pripnutej verzii alebo pred dôverovaním novej verzii znova spustite krok s nástrojom a jednotkové testy |
| Krok s nástrojom sa zastaví s chybou, v ktorej sa spomína `multi-call assistant turn` (skript vypíše `FAILED: FoundryLocalException: ...`) | Model v jednej odpovedi požiadal o dve volania nástroja, ale `ask_with_tool` vráti výsledok iba pre prvé volanie a SDK vyžaduje výsledok pre každé volanie. V troch spusteniach tejto lekcie sme to nezaznamenali (dve spustenia skriptu a jedno spustenie notebooku) | Vynechajte tento krok pomocou `--skip-tool`, alebo zmeňte `ask_with_tool` tak, aby odpovedal na každé volanie: jedno `ToolResultItem` pre každé ID volania, všetko v tej istej následnej požiadavke |

## Rozdiely medzi platformami

Podľa dokumentácie Microsoftu Foundry Local podporuje systémy Windows, macOS (s čipmi Apple silicon) a Linux. **Túto lekciu sme spustili na notebooku so systémom Windows 11 x64, pričom model bežal na CPU.** Notebook má aj grafické procesory (GPU) a neurónovú procesorovú jednotku (NPU), ktoré sme nepoužili. Lekciu sme nespustili v systéme macOS ani Linux, preto nemôžeme povedať, či sa tam nainštaluje pripnuté SDK ani či sa vo vašom katalógu nachádza rovnaký alias a variant pre CPU. Spustite `--list` a zistite, čo váš počítač ponúka. Ak alias chýba, skript sa zastaví s jasnou správou a nič nestiahne.

Lekcia zámerne používa **variant pre CPU** modelu, aby každý študent dosiahol rovnaký typ spustenia. Katalóg môže ponúkať aj varianty pre GPU a NPU. Netestovali sme ich a môžu byť rýchlejšie alebo sa správať inak. Príkazy na vytvorenie a aktiváciu virtuálneho prostredia sa v systémoch Windows a macOS alebo Linux líšia (pozrite si časť Inštalácia), a predvolený priečinok pre stiahnuté modely závisí od vášho systému, preto pridajte `--cache-dir` ak skript nedokáže nájsť model, ktorý ste už stiahli.

## Čo sme testovali a čo nie

| Čo | Ako | Stav |
|---|---|---|
| Vyhodnocovanie, vyhľadávací nástroj, kontroly argumentov, normalizácia odpovedí, rozhodnutia o súhlase | 62 jednotkových testov s falošným modelom, bez SDK a modelu: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Vykonané |
| Tých istých 62 jednotkových testov v ostatných verziách v rozsahu | Rovnaký príkaz v systéme Windows 11 x64 s Pythonom 3.11.18, 3.12.16, 3.14.10 a 3.15.2, v prostrediach bez SDK (testy ho nepotrebujú) | Vykonané |
| Inštalácia SDK v Pythone 3.14 | V novom virtuálnom prostredí s Pythonom 3.14.10 sa `pip install -r requirements.txt` nainštalovali `foundry-local-sdk` 2.4.1 a `onnxruntime` 1.31.0 a obe sa úspešne importovali. Prešlo tam aj všetkých 62 testov. Nenačítal sa žiadny model | Vykonané (rýchly test) |
| Dokončenie chatu, označenie 20 otázok a výmena správ pri použití nástroja so skutočným modelom | Skript, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dve spustenia, jedno so zmeneným promptom) | Vykonané |
| Notebook | Jedno spustenie od začiatku do konca v novom jadre, pričom model už bol v počítači | Vykonané |
| Vetva súhlasu | Skript na počítači, v ktorého predvolenom priečinku SDK nebol model | Vykonané |
| Vynechané správy | Neexistujúci alias (Python 3.13.14) a Python 3.15.2 (skúšobné spustenie pip a skript bez SDK) | Vykonané |
| Samotné stiahnutie | | **Nevykonané** (model už bol v počítači) |
| Skript so skutočným modelom v Pythone 3.11, 3.12 a 3.14 a inštalácia SDK vo verziách 3.11 a 3.12 | | **Nevykonané** |
| Varianty pre macOS, Linux, GPU a NPU | | **Nevykonané** |
| Akýkoľvek iný model než `qwen2.5-0.5b`; nechať model, aby sám vybral nástroj | | **Nevykonané** |
| Malý test nástroja v SDK 2.4.1 a 2.5.0, ktorý nie je súčasťou tohto priečinka | Jeden nástroj na počasie a potom druhá požiadavka, ktorá odošle výsledok späť: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Vykonané |
| SDK 2.5.0 s vlastným skriptom tejto lekcie | | **Nevykonané** (pozrite si časť „Prečo práve táto verzia SDK?“) |

## Kam ďalej

Ak chcete namiesto toho vyskúšať hostovaný model, pozrite si [doplnok Microsoft Foundry](../X3-Foundry/README.md). Táto možnosť vyžaduje predplatné Azure a môže byť spoplatnená, pričom táto lekcia od nej nezávisí. Ak chcete zistiť, ako lokálny model prevádza vety na vektory, vyskúšajte [doplnok embeddings](../X4-Embeddings/README.md).

## Súbory v tomto priečinku

| Súbor | Čo obsahuje |
|---|---|
| `README.md` | Táto lekcia |
| `X2-FoundryLocal.ipynb` | Notebook s uloženým výstupom jedného skutočného spustenia |
| `foundry_local_labeller.py` | Pomocný kód a skript príkazového riadka: vyhodnocovanie, vyhľadávací nástroj a adaptér Foundry Local |
| `support_questions.json` | 20 vymyslených otázok so správnymi štítkami |
| `requirements.txt` | Pripnutá verzia SDK |
| `tests/test_scorer.py` | Offline jednotkové testy |

## Referencie

* [Čo je Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Začíname s Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referenčná príručka SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referenčná príručka CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (nástroj príkazového riadka je vo verzii preview)
* [Foundry Local na GitHube](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->