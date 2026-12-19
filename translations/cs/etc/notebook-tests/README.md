# Reprodukovatelné spouštění notebooků

Tento nástroj pomáhá přispěvatelům doložit, které buňky notebooku se skutečně spustily,
s jakou revizí zdrojového kódu a v jakém prostředí Pythonu. Ukládá kopie spuštěných notebooků
a zprávu JSON, aniž by nahradil zdrojové notebooky.

Úspěšné spuštění není důkazem kvality modelu. Kromě zprávy o spuštění
zkontrolujte také vzdělávací cíle, metodu vyhodnocení
a naměřené výsledky. Složky s překlady jsou vždy vyloučeny.

## Příprava izolovaného prostředí

Použijte verzi Pythonu podporovanou lekcí, kterou kontrolujete. Virtuální
prostředí odděluje její balíčky od ostatních lekcí i od systémové instalace
Pythonu. Nejprve nainstalujte kompatibilní závislosti lekce a poté nástroje
testovacího prostředí z této složky.

Například z kořenového adresáře repozitáře v PowerShellu:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Při instalaci používejte zdroj balíčků nebo směrovací nástroj schválený vaší organizací.
Do souborů se závislostmi nevkládejte interní adresy URL zdrojů balíčků ani přihlašovací údaje.
Nástroj za vás neinstaluje balíčky ani nestahuje kód PR.

Nástroje testovacího prostředí neobsahují PyTorch, TensorFlow, datové sady ani váhy modelů.
Pro každou nekompatibilní sadu závislostí použijte samostatné prostředí. Nemíchejte
prostředí lekcí TensorFlow a PyTorch jen proto, abyste spustili všechny sady testů jedním
příkazem.

## Spuštění celého notebooku

Nejprve zkontrolujte kód notebooku: jeho spuštění může stáhnout data, vytvořit soubory
v adresáři lekce a přistupovat k vašemu prostředí. Nástroj není sandbox.
Každý notebook dostane nové jádro používající stejný spustitelný soubor Pythonu, kterým se spouští
nástroj, bez ohledu na název jádra uložený v notebooku.

Kořenovým adresářem zdrojového kódu může být tato pracovní kopie nebo samostatná pracovní kopie přesné
revize PR. Zvolte nový adresář pro podklady **mimo** tuto pracovní kopii:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Použijte `--notebook` vícekrát, chcete-li spustit několik notebooků. Případně vyberte
jednu předdefinovanou sadu:

| Sada | Pokryté zdroje | Související PR |
|---|---|---|
| `nlp` | Sedm NLP notebooků pro PyTorch včetně GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER v PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Úvod do Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Embeddingy Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Tyto sady určují cesty, nikoli schválené nebo začleněné implementace. Pokud notebook
ve vybrané pracovní kopii chybí, spuštění výslovně selže, místo aby jej přeskočilo.
Při testování nového příspěvku nasměrujte `--root` na příslušnou zkontrolovanou pracovní kopii PR.
Skript testovacího prostředí ponechte v této větvi a spusťte jej nad samostatnou pracovní kopií zdrojového kódu:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` je časový limit v sekundách **pro každou buňku**, včetně buněk pro trénování/stahování
. Při chybě nebo vypršení časového limitu příkaz skončí s nenulovým návratovým kódem a zachová
částečně spuštěný notebook. Existující adresáře s podklady se nikdy nepřepisují.
Značky notebooku jako `skip-execution` nebo `raises-exception` neskrývají chyby.

## Poctivé používání výsledků předběžného testu

Předběžný test spustí pouze několik prvních neprázdných buněk s kódem. Může rychle odhalit
chybu importu nebo nastavení, ale nedokazuje, že funguje trénování,
vyhodnocení ani pozdější cvičení.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Zpráva uvádí `smoke_passed`, nikdy ne `passed`, a to ani tehdy, je-li notebook kratší
než limit předběžného testu. Úplné spuštění nikdy nepřijímá `--max-cells`. Žádný z režimů
potichu nepřepisuje modely, nesnižuje počet epoch ani nenahrazuje nedostupné prostředky.

## Interpretace podkladů

Přečtěte si `report.json` spolu se spuštěnými notebooky v adresáři `notebooks/`.
Zprávy obsahují revizi Git a příznak nečisté pracovní kopie, hashe SHA-256 zdrojů,
spustitelný soubor/verzi Pythonu, verze nainstalovaných balíčků, požadovaný seed/zařízení, počty
buněk, uplynulý čas, konzistenci závislostí a chyby při spuštění.

Nástroj před spuštěním vymaže uložené výstupy, vyžaduje úspěšné dokončení `pip check` ,
ve výchozím nastavení používá nastavení CUDA viditelné pro CPU a před každým notebookem inicializuje seed pro Python a případně nainstalované
balíčky NumPy/PyTorch. Použijte `--device auto` pro zachování viditelnosti GPU
vašeho prostředí a `--seed` pro změnu počátečního seedu. Kód notebooku
může tato nastavení přepsat; jeho chování zdokumentujte. Samotné náhodné seedy
nezaručují totožné výsledky napříč hardwarem, verzemi balíčků či datovými sadami.

Pro reprodukovatelnost použijte čistou pracovní kopii a zachovejte specifikaci kompatibilního prostředí
i soupis verzí. Příznak nečisté pracovní kopie upozorňuje, že
samotný commit nestačí k reprodukci zdrojového kódu: zachovejte také zkontrolovaný patch.
Soupisy balíčků obsahují názvy/verze, nikoli adresy URL soukromých registrů.
Výstupy spuštění a chybové zprávy přesto mohou obsahovat citlivé informace;
před sdílením artefakty zkontrolujte.

U kontrolovaných příspěvků proveďte také tyto dodatečné kontroly:

| Oblast | Podklady ke kontrole nad rámec úspěšného spuštění |
|---|---|
| Závislosti NLP | Podporovaná verze Pythonu, bezproblémové vyřešení závislostí, skutečně použité modely a případná vynechaná stažení předtrénovaných vektorů. Upravené nebo částečné spuštění není úplným spuštěním beze změn. |
| DQN | Odměny při trénování/vyhodnocování, počet epizod, seed a naměřená doba běhu na CPU. Z absence výjimek nevyvozujte konvergenci. |
| NER | Konzistentní zpracování neplatných/osiřelých značek BIO v dekodéru entit a při vyhodnocení; malý explicitní příklad a skóre na úrovni entit na vyhrazených datech. |
| Lightning | Skutečná volání smyček trénování, validace a testování; výstup loggeru/vykreslování. `trainer.fit(...)` testovací smyčku nespouští. |
| Gensim | Články obsahující pouze neznámé položky, prázdné dávkování a nezávislé počáteční embeddingy pro každé porovnání. |

Nástroj zaznamenává, co se stalo; tyto vědecké kontroly automaticky
nepotvrzuje ani neprohlašuje nepodporované kombinace balíčků za bezpečné.

## Testování nástroje

Testy nástroje spouštějí malé vygenerované notebooky v dočasných repozitářích Git.
Další testy logiky lekcí načítají skutečné definice z notebooků
úvodu do PyTorch a genetických algoritmů a tam, kde je to nutné, používají
odlehčené náhrady tenzorů. Potřebují závislosti testovacího prostředí, ale žádné balíčky pro strojové učení,
datové sady ani stahování modelů.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testy pokrývají zachování zdrojů, výběr interpretu/pracovního adresáře,
nová jádra, viditelná selhání buněk a vypršení časových limitů, chybějící notebooky, výslovné
označení předběžného testu ve zprávě, konflikty závislostí a vyloučené cesty.
Kontroly lekcí pokrývají aktualizace parametrů/gradientů, backtracking při řešení problému N dam a
výstup segmentačních modelů PyTorch. V posledním případě načítají zdrojový kód
notebooku a kontrolují, zda modely vracejí surová skóre podle očekávání ztrátové funkce
a prahu masky. Nedokazují skutečné spuštění v PyTorch ani
konvergenci trénování.

Regresní testy pomocných funkcí NLP a NER navíc vyžadují NumPy ze závislostí
lekce, ale nikoli PyTorch, TensorFlow, datové sady ani stahování modelů:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Tyto testy načítají skutečné pomocné funkce a buňky notebooku pro přípravu/vyhodnocení
. Odlehčené náhrady frameworků kontrolují ztráty vážené podle vzorků, neznámé
tokeny, rozdělení vět s vyhrazenou testovací sadou a masky doplnění; úplné spuštění ve frameworku
zůstává samostatným krokem ověření.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->