# Porovnání embeddingů s lokálním modelem

Vítejte! Tento volitelný doplněk navazuje na [lekci 14, Embeddingy](../../5-NLP/14-Embeddings/README.md). Umožní vám vyzkoušet si **embeddingový model** (model, který převádí větu na seznam čísel) na vlastním počítači pomocí Foundry Local. Pro tuto cestu není potřeba žádný účet, klíč ani platba a žádný model se nestáhne, dokud to sami nepotvrdíte.

Porovnáte dva způsoby měření podobnosti dvou vět. Prvním je jednoduchý **pytel slov** , který pouze počítá společná slova. Druhým je skutečný embeddingový model. Oba se hodnotí na stejné sadě 20 smyšlených otázek k podpoře kurzu, abyste sami viděli, kde každý z nich selhává.

Žádná z ostatních lekcí na této nezávisí, takže ji můžete přeskočit a vrátit se k ní, kdykoli budete chtít.

## Co se naučíte

* Jak převádět text na vektory pomocí lokálního embeddingového modelu a jak vypadá vektor s 1024 čísly
* Jak měřit podobnost dvou textů pomocí **kosinové podobnosti**
* Jak vytvořit základní model pytle slov v několika řádcích Pythonu, abyste měli s čím embeddingový model porovnat
* Jak hodnotit metodu pomocí **nejbližšího souseda, vynechání jednoho případu**, a proč skóre potřebuje svůj *jmenovatel* („15 z 20“, nikoli pouhé procento)
* Jak ručně přečíst jednu chybnou odpověď a určit, kdo udělal chybu: metoda, štítek, nebo data

## Pár pojmů

| Pojem | Co zde znamená |
|---|---|
| embedding | seznam čísel, který představuje význam textu a vytvořil ho model |
| vektor | libovolný seznam čísel; zde 1024 čísel pro embedding a 232 počtů slov pro pytel slov |
| kosinová podobnost | číslo od -1 do 1 vyjadřující, nakolik dva vektory míří stejným směrem; vyšší hodnota znamená větší podobnost |
| pytel slov | počítání, jak často se vyskytuje každé slovo, bez ohledu na pořadí |
| nejbližší soused | nejpodobnější *jiná* položka |
| vynechání jednoho případu | každá otázka se porovnává s ostatními 19, nikdy sama se sebou |
| správný štítek | odpověď, kterou jsme určili jako správnou ještě předtím, než kterákoli metoda otázku zpracovala |
| jmenovatel | celkový počet, ze kterého se skóre počítá: v „15 z 20“ je jmenovatelem 20 |
| alias | krátký název modelu v katalogu Foundry Local |

## Než začnete

| Co potřebujete | Podrobnosti |
|---|---|
| Python | 3.11 až 3.14, rozsah deklarovaný připnutou sadou SDK |
| Místo na disku | asi 300 MB pro balíčky Pythonu a dalších 495 MB ke stažení modelu (při našem běhu zabíral na disku 511 MB) |
| Paměť | skript při našem běhu v maximu využil asi 1,6 GB (1556 MB) |
| Čas | vyhraďte si několik minut. V našich bězích trvalo vytvoření embeddingů 36 vět na CPU 32 až 53 sekund a celý skript 37 až 58 sekund, pokud už byl model stažený |
| Účet, klíč nebo platba | nic z toho |
| Testováno na | notebooku s Windows 11 x64, na kterém model běžel na CPU (viz Rozdíly mezi platformami) |

Pokud jste si ještě nenastavili Python pro kurz, začněte u [Jak spustit kód](../../0-course-setup/how-to-run.md).

## Instalace

Otevřete terminál v této složce (`lessons/X-Extras/X4-Embeddings`) a vytvořte **virtuální prostředí**, soukromou složku s balíčky.

Ve Windows (PowerShellu):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

V macOS nebo Linuxu (testovali jsme pouze příkazy pro Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` obsahuje jeden řádek: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Verze `==` záměrně připíná na jednu verzi: tu, kterou jsme testovali, a [lekce X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) vysvětluje, proč novější verze nemusí být automaticky lepší. Tuto laboratoř jsme nezkoušeli s SDK 2.5.0. Značka `python_version < "3.15"` zastaví pip v Pythonu, který SDK nepodporuje, a skript se pak ukončí s jasnou zprávou. Balíček je `foundry-local-sdk`; balíček s názvem `foundry-local` je něco jiného.

## Než začnete stahovat

Model je velký soubor, takže tato laboratoř ho nikdy nestahuje bez vašeho vědomí. Nejdřív se podívejte, co nabízí váš katalog (tímto se nic nestáhne):

```powershell
python 01_compare_embeddings.py --list
```

*Ukázkový běh z 2026-12-12, notebook s Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Použijte ten menší. Model 8b je více než desetkrát větší a my jsme ho nespouštěli. Výchozí alias tu záměrně není: model si vyberete sami.

Pak spusťte skript s aliasem. Pokud model chybí a vy jste se stažením nesouhlasili, skript vypíše informace, oznámí, že se nic nestáhlo, a skončí s návratovým kódem 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Chcete-li se stažením souhlasit, přidejte příznak. Stažení proběhne jednou:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Poznámka ke kontrole modelů v kurzu

Kurz obsahuje [předběžnou kontrolu modelu](../../../etc/model-preflight/README.md) , která model zkontroluje předtím, než ho lekce použije. U modelu `qwen3-embedding-0.6b` přijala údaje z katalogu (varianty pro CPU o velikosti 495 MB, `apache-2.0`, veřejného zdroje), ale její živé sondy umějí testovat pouze chatovací model nebo model pro volání nástrojů. Embeddingový model otestovat nedokázala a nikdy nic nestahuje. Živou kontrolou pro tuto laboratoř je tedy samotná laboratoř: tento skript odmítne model, jehož úloha není `embeddings` nebo jehož licence není `apache-2.0` ani `mit`, a jednou jsme ho spustili se skutečným modelem (viz Co jsme testovali).

## Krok 1: Nejdřív odhadněte

Otevřete `support_questions.json`. Je v něm 20 smyšlených otázek, každá se správným štítkem: `setup`, `notebook`, `concept`, `ethics` nebo `other`. Například otázka „Jaký je rozdíl mezi přeučením a nedostatečným naučením?“ má štítek `concept`.

Než cokoli spustíte, zapište si svůj odhad: kolik z 20 otázek bude mít nejbližší soused se *stejným* štítkem, u pytle slov a u embeddingového modelu? Pak spusťte laboratoř a porovnejte výsledky.

## Krok 2: Spusťte program

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skript provede těchto pět kroků v uvedeném pořadí:

1. vypíše informace o modelu a zkontroluje je;
2. vytvoří embeddingy 20 otázek a 16 vět z `pairs.json` v jediném požadavku a vypíše rozměry a čas;
3. vytvoří vektory pytle slov pro stejné texty (slovník o 232 slovech);
4. pro každou otázku najde její nejpodobnějšího *jiného* otázku pomocí každé metody a zkontroluje správné štítky;
5. vypíše skóre každé metody, tabulku dvojic a otázky, které je třeba prověřit.

Užitečné volby: `--limit 10` použije pouze prvních 10 otázek (skóre se pak počítá z 10), zatímco `--results-json out.json` uloží skóre a časy, ale ne vektory.

*Ukázkový běh (výňatek), notebook s Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Ve čtyřech bězích na stejném počítači byla obě skóre stejná (7 z 20 a 15 z 20); měnily se pouze časy. Jde o **jeden** malý experiment: viz Omezení a otevřenost.

## Krok 3: Stejný význam, nebo stejná slova?

`pairs.json` obsahuje 8 smyšlených dvojic vět. Čtyři mají stejný význam, ale jen málo společných slov (`same_meaning`), a čtyři mají společná slova, ale různý význam (`shared_words`). Skript vypíše kosinovou podobnost každé dvojice pro obě metody:

| Dvojice | Typ | Pytel slov | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

U čtyř dvojic se stejným významem `same_meaning` dal embedding pokaždé vyšší hodnotu než pytel slov. U p05 a p06 dal pytel slov vyšší hodnotu, přestože se významy liší. Věnujte pozornost p07 a p08: embedding přiřadil p07 hodnotu 0,964, což je vysoká hodnota u dvojice, kterou jsme označili jako *bez* společného významu. Je to výsledek, který stojí za prozkoumání, ne za zatajení: otevřete `pairs.json` a rozhodněte, zda je na vině dvojice, náš štítek, nebo model. Také si všimněte, že kosinové hodnoty různých modelů mají různá měřítka, takže 0,6 u jednoho modelu neznamená totéž co 0,6 u jiného.

## Krok 4: Ručně prozkoumejte jednu chybu

V našem běhu měla embeddingová metoda 5 chyb: q03↔q04, q06, q08 a q10. Například q03 („Jaký je rozdíl mezi přeučením a nedostatečným naučením?“, správný štítek `concept`) měla jako nejbližšího souseda q04 („Jak může nedostatečně zastoupení některých skupin v trénovací sadě vést k nespravedlivým výsledkům?“, správný štítek `ethics`) a q04 ukazovala zpět na q03. Obě otázky se týkají toho, jak se model učí z dat, takže čtenář může o štítcích polemizovat.

Vyberte jednu vlastní chybu a položte si tři otázky: Je *model* špatný, je *štítek* sporný, nebo jsou *data* příliš malá na to, aby metoda našla lepšího souseda? Ke každé otázce napište jednu větu. Chyba modelu je pouze první případ.

## Jak číst výstup

* **Skóre je počet vztažený k jmenovateli.** „15 z 20“ znamená, že 15 z 20 otázek mělo nejbližšího souseda se stejným štítkem.
* **Každý `ERR` řádek** zobrazuje otázku, jejího nejbližšího souseda a kosinovou podobnost. Zkontrolujte správný štítek souseda.
* **Skript záměrně končí upozorněním:** jde o jeden běh na malé sadě a neukazuje, která metoda je lepší.

## Cvičení

1. **Změňte slovník.** V souboru `embedding_tools.py`najděte `tokenize` a upravte jej tak, aby vynechával slova `the`, `a`, `is`, `how` a `i`. Spusťte offline testy a potom laboratoř. Změnilo se skóre pytle slov? Uveďte je i se jmenovatelem.
2. **Napište novou dvojici.** Přidejte do souboru `pairs.json` devátou dvojici, u které očekáváte, že pytel slov selže a embedding uspěje. Spusťte laboratoř. Byl váš odhad správný?
3. **Změňte štítek.** Zkopírujte `support_questions.json` do nového souboru, změňte jeden správný štítek, který považujete za sporný, a spusťte program s `--questions your-file.json`. Jak se skóre změnilo a co vám to říká o skóre počítaném z 20 položek?
4. **Použijte `--limit`.** Spusťte program s `--limit 10`. Proč nelze porovnávat skóre z 10 se skóre z 20?
5. **Vyzkoušejte druhý model.** Pokud máte na disku místo pro 5773 MB, spusťte `--list` a potom alias 8b s `--consent-download`. Porovnejte *typy* chyb. Nikdy neporovnávejte vektor z jednoho modelu s vektorem z jiného.

## Omezení a otevřenost

* **20 otázek je na srovnávací test zdaleka příliš málo.** Jedna správná odpověď navíc či méně změní skóre o 5 procentních bodů. Otázky napsali stejní autoři jako štítky.
* **Jeden běh nic nedokazuje o tom, která metoda je lepší.** Výsledek platí pro tento model, tato data a tento počítač.
* **Pytel slov je zde nejjednodušším možným základním modelem.** Lepší základní model (například takový, který přikládá větší váhu vzácným slovům,) by mohl dosáhnout lepších výsledků, ale žádný takový jsme netestovali.
* **Vektory z různých modelů nelze vzájemně porovnávat** protože jejich čísla znamenají různé věci.
* **Pouze smyšlená data.** Do modelu nevkládejte zprávy skutečných studentů ani žádné důvěrné informace, pokud k tomu nemáte oprávnění. Výzvy zůstávají ve vašem počítači, protože skript při vkládání textu nevyužívá síťové připojení. Stažení modelu síťové připojení vyžaduje a SDK může pro své vlastní komponenty síť stále kontaktovat. Síťový provoz jsme nekontrolovali.
* **Ověřte licenci.** Laboratoř přijímá pouze modely, jejichž metadata uvádějí `apache-2.0` nebo `mit`. Metadata jsou tvrzením vydavatele.

## Náklady a bezpečnost

| Položka | Co očekávat |
|---|---|
| Cena | žádná. Bez účtu, klíče i hostované služby |
| Stažení | jednou, přibližně 495 MB pro `qwen3-embedding-0.6b` (v našem běhu přibližně 511 MB na disku) |
| Paměť | v našem běhu přibližně 1,6 GB v maximu |
| Čas procesoru | 32 až 53 sekund na vložení 36 vět ve čtyřech našich bězích |
| Umístění modelu | ve složce mezipaměti pojmenované podle laboratoře: `.ai-for-beginners-x4` ve vaší uživatelské složce, pokud nepředáte `--cache-dir` |
| Jak ho odstranit | zavřete všechny programy, které ho používají, a pak tuto složku odstraňte. Ve Windows (PowerShellu): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. V systému macOS nebo Linux: `rm -rf ~/.ai-for-beginners-x4`. Nejprve zkontrolujte cestu, protože odstranění nelze vrátit zpět |

## Řešení problémů

| Co vidíte | Proč k tomu dochází | Co dělat |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Nebo pip vypíše `Ignoring foundry-local-sdk: markers ...` | Vaše verze Pythonu je novější, než jakou SDK podporuje | Vytvořte virtuální prostředí s Pythonem 3.11 až 3.14 a proveďte instalaci znovu |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | V prostředí, ve kterém se skript spouští, chybí SDK | Nainstalujte požadavky do tohoto prostředí |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias je chybně napsaný nebo ho váš katalog neuvádí | Spusťte `--list` a zkopírujte z něj alias. Nic se nestáhlo |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Jde o krok udělení souhlasu, nikoli o chybu | Souhlaste s `--consent-download` |
| `cached: False` ačkoli jste model už stáhli | SDK hledalo v jiné složce | Přidejte `--cache-dir <folder with your downloaded models>` |
| Běh trvá minutu nebo déle | Vkládání na procesoru je pomalé a při vytíženém počítači ještě pomalejší | Počkejte a zavřete programy, které nepotřebujete |
| Vaše skóre se liší od příkladů | Jiná verze SDK, soubory modelu nebo hardware | Porovnejte čísla *s jejich jmenovateli* a druhy chyb |

## Rozdíly mezi platformami

Foundry Local podporuje Windows, macOS (Apple silicon) a Linux, podle dokumentace Microsoftu. **Tuto laboratoř jsme spustili na notebooku s Windows 11 x64 a modelem na CPU.** Na macOS ani Linuxu jsme ji nespouštěli a nepoužili jsme ani varianty pro GPU nebo NPU. Laboratoř záměrně vyžaduje variantu pro CPU, aby všichni studenti měli srovnatelný běh.

Stránka Microsoft Learn „Generate text embeddings with Foundry Local“ ukazuje novější způsob čtení (takzvanou `embedding.dimensions` vlastnost). Tato vlastnost v připnuté verzi SDK 2.4.1 neexistuje, proto tato laboratoř dekóduje nezpracovaná čísla sama v `01_compare_embeddings.py`. Pokud přejdete na novější SDK, spusťte znovu offline testy i laboratoř.

## Co jsme testovali a co ne

| Co | Jak | Stav |
|---|---|---|
| Matematika, bag of words, nejbližší soused, skórování, formátování, adaptér SDK s falešným SDK, tok souhlasu, dokumenty | Offline testy bez SDK a modelu: `python -W error -m unittest discover -s tests`, ve Windows 11 x64 | Provedeno: 70 testů prošlo v Pythonu 3.11.18, 3.12.16, 3.13.14 a 3.14.10 |
| Skutečný model | Skript, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: čtyři běhy, první se stažením | Provedeno |
| `--list`, neznámý alias a větev souhlasu (prázdná složka mezipaměti, nic se nestáhlo) | Python 3.13.14 | Provedeno |
| Model 8b | | **Nespouštěno** |
| macOS, Linux, GPU a NPU | | **Nespouštěno** |
| SDK 2.5.0 | | **Nespouštěno** |
| Příkazy bash v tomto README | | **Nespouštěno** |
| Předběžné kontroly kurzu pro tento model | Kontroly katalogu prošly; živé kontroly se na model pro embeddingy nevztahují (viz poznámka výše) | Částečně provedeno |

## Spuštění offline testů

```powershell
python -W error -m unittest discover -s tests
```

Nepotřebují SDK ani model a trvají méně než sekundu.

## Kam dál

Pokud chcete místo toho vyzkoušet hostovaný model, podívejte se na [doplněk Microsoft Foundry](../X3-Foundry/README.md). Tato možnost vyžaduje předplatné Azure a může být zpoplatněna; tato laboratoř na ní nezávisí. Chcete-li lokálně spustit malý konverzační model, podívejte se na [doplněk Foundry Local](../X2-FoundryLocal/README.md).

## Soubory v této složce

| Soubor | Co obsahuje |
|---|---|
| `README.md` | Tato laboratoř |
| `01_compare_embeddings.py` | Skript příkazového řádku a adaptér Foundry Local |
| `embedding_tools.py` | Pomocný kód: kosinus, bag of words, nejbližší soused, skórování, formátování |
| `support_questions.json` | 20 smyšlených otázek s jejich správnými štítky (stejný soubor jako v X2) |
| `pairs.json` | 8 smyšlených dvojic vět |
| `requirements.txt` | Připnuté SDK |
| `tests/test_tools.py` | Offline testy pomocného kódu a dat |
| `tests/test_lab.py` | Offline testy skriptu s falešným SDK |
| `tests/test_docs.py` | Offline testy, které udržují toto README a kód v souladu |

## Zdroje

* [Generování textových embeddingů pomocí Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Co je Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Referenční příručka Foundry Local SDK](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lekce 14: Embeddingy](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->