# Rozpoznávání pojmenovaných entit

Dosud jsme se většinou věnovali jedné úloze zpracování přirozeného jazyka – klasifikaci. Existují však i další úlohy zpracování přirozeného jazyka, které lze řešit pomocí neuronových sítí. Jednou z nich je **[rozpoznávání pojmenovaných entit](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), které se zabývá rozpoznáváním konkrétních entit v textu, například míst, jmen osob, časových intervalů, chemických vzorců a podobně.

## [Kvíz před přednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Příklad použití NER

Představte si, že chcete vyvinout chatbota pro zpracování přirozeného jazyka, podobného hlasovému asistentovi, jako je Amazon Alexa. Fungování inteligentních chatbotů spočívá v tom, že *porozumí* tomu, co uživatel chce, a to tak, že klasifikují vstupní větu. Výsledkem této klasifikace je takzvaný **záměr**, který určuje, co má chatbot udělat.

<img alt="Bot NER" src="../../../../../translated_images/cs/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Obrázek od autora

Uživatel však může ve frázi uvést i některé parametry. Když se například ptá na počasí, může určit místo nebo datum. Bot by měl být schopný těmto entitám porozumět a před provedením akce odpovídajícím způsobem vyplnit příslušné parametry. Právě zde přichází ke slovu NER.

> ✅ Dalším příkladem je [analýza odborných lékařských článků](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Jednou z hlavních věcí, které potřebujeme hledat, jsou konkrétní lékařské termíny, například názvy nemocí a léčivých látek. Malý počet nemocí lze pravděpodobně najít vyhledáváním podřetězců, složitější entity, jako jsou chemické sloučeniny a názvy léků, však vyžadují komplexnější přístup.

## NER jako klasifikace tokenů

Modely NER jsou v podstatě **modely klasifikace tokenů**, protože u každého vstupního tokenu musíme rozhodnout, zda patří k nějaké entitě, a pokud ano, do které třídy entit.

Uvažujme následující název článku:

**Regurgitace trojcípé chlopně** a **uhličitan lithný** **toxicita** u novorozence.

Entity jsou zde:

* Regurgitace trojcípé chlopně je nemoc (`DIS`)
* Uhličitan lithný je chemická látka (`CHEM`)
* Toxicita je také nemoc (`DIS`)

Všimněte si, že jedna entita může zahrnovat několik tokenů. A stejně jako v tomto případě musíme rozlišovat mezi dvěma po sobě následujícími entitami. Proto se běžně používají dvě třídy pro každou entitu – jedna označuje první token entity (často se používá předpona `B-` označuje začátek, tedy **b**začátek), a druhá označuje pokračování entity (`I-`tedy **i**vnitřní token). Také používáme `O` jako třídu pro všechny **o**statní tokeny. Takové označování tokenů se nazývá [BIO označování](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (nebo IOB). Po označení bude náš název vypadat takto:

Token | Štítek
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Čtení a zápis štítků BIO

Předpona `B-` nám umožňuje oddělit dvě sousedící entity stejného typu, protože nový `B-` štítek vždy označuje začátek nové entity. Podívejme se na obecný příklad s entitami typu osoba (`PER`), organizace (`ORG`) a místo (`LOC`) :

Token | Štítek | Poznámka
------|-----|--------
Angela | B-PER | zde začíná nová entita osoby
Merkel | I-PER | …a pokračuje
visited | O | nepatří k žádné entitě
the | O |
United | B-ORG | zde začíná nová entita organizace
Nations | I-ORG | …a pokračuje
in | O |
New | B-LOC | zde začíná nové místo
York | I-LOC | …a pokračuje
. | O |

Převod štítků zpět na entity je jednoduchá smyčka: začněte novou entitu při každém `B-X`a rozšiřte ji při každém `I-X` stejného typu; uzavřete ji při `O` (nebo při následující entitě). Model může vytvořit osamocený štítek `I-X`: vnitřní štítek, kterému nepředchází žádná entita daného typu. Stejně jako při výchozím vyhodnocování v `seqeval`jej považujeme za začátek nové entity, a to i v případě, že se typ entity změní:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Volání této funkce nad tabulkou výše vrátí `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Pro `["met", "Angela", "Merkel", "."]` se štítky `O I-PER I-PER O`dekodér vrátí `[("PER", "Angela Merkel")]`. Ve srovnání se správnými štítky `O B-PER I-PER O`, `seqeval` dává F1 = 1,0: vrácená entita a vyhodnocovaná entita se shodují. Pokud následuje `I-ORG` potom `I-PER`, zahájí se organizace místo pokračování osoby.

Výše popsané schéma se někdy nazývá IOB2. Můžete se také setkat se schématem *IOB1* (kde se `B-` používá pouze k oddělení dvou sousedících entit stejného typu) a se schématem *BIOES* (které přidává `E-` pro **e**konec entity a `S-` pro **s**jednotokenové entity). Principy jsou stejné; dbejte jen na to, abyste při trénování a vyhodnocování používali stále stejné schéma.

Protože potřebujeme vytvořit vzájemně jednoznačné přiřazení mezi tokeny a třídami, můžeme z tohoto obrázku natrénovat pravostranný model neuronové sítě **mnoho ku mnoha** :

![Obrázek znázorňující běžné architektury rekurentních neuronových sítí.](../../../../../translated_images/cs/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Obrázek z [tohoto blogového příspěvku](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) od [Andreje Karpathyho](http://karpathy.github.io/). Modely klasifikace tokenů pro NER odpovídají na tomto obrázku architektuře zcela vpravo.*

## Trénování modelů NER

Protože je model NER v podstatě modelem klasifikace tokenů, můžeme pro tuto úlohu použít nám již známé rekurentní neuronové sítě. V tomto případě každý blok rekurentní sítě vrací ID štítku. Sešit [TensorFlow](NER-TF.ipynb) ukazuje, jak natrénovat LSTM pro klasifikaci tokenů.

### Doladění předtrénovaného transformátoru

LSTM jsou dobrým výchozím bodem, ale v praxi se ve většině moderních systémů NER dolaďuje předtrénovaný transformátor, například [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (viz [předchozí lekce](../18-Transformers/README.md)). Předtrénovaný model už o jazyce mnoho „ví“, takže stačí poměrně malá označená datová sada a mírné množství trénování. Postup je následující:

1. Vezměte předtrénovaný model a přidejte nad výstupní vektor **každého** tokenu malou klasifikační vrstvu (; v knihovně [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) se tato vrstva nazývá `AutoModelForTokenClassification`). Počet výstupních tříd je `2 * (number of entity types) + 1`: jedna třída `B-` a jedna `I-` třída pro každý typ entity, plus `O`.
2. Převeďte datovou sadu na slova se štítky BIO a tokenizujte ji pomocí tokenizátoru předtrénovaného modelu (více informací v následující části).
3. Trénujte s obvyklou ztrátou křížové entropie vypočítanou pro každý token a použijte nízkou rychlost učení (přibližně `2e-5` až `5e-5`) po několik epoch.
4. Vyhodnoťte model pomocí metrik na úrovni entit (viz níže) na vyhrazené testovací množině a spusťte jej na vlastních větách.

### Podslovní tokeny a zarovnání štítků

V praxi nastává jedna komplikace. Modely transformátorů nepracují s celými slovy, ale s **podslovními tokeny**: vzácné slovo se rozdělí na několik částí a do věty se přidají speciální tokeny, například `[CLS]` a `[SEP]` . Počet tokenů proto už neodpovídá počtu štítků na úrovni slov! Obecný tokenizátor BERT například rozdělí slovo `Tricuspid` na `Tri`, `##cus` a `##pid` (; předpona `##` označuje pokračování slova), takže se musíme rozhodnout, co udělat s jediným štítkem `B-DIS` který tomuto slovu náleží.

S tím nám pomůže tokenizátor: dokáže určit, ze kterého původního slova každý token pochází (`word_ids()` v knihovně Hugging Face Tokenizers). Nejběžnější postup je:

* přiřadit štítek slova **prvnímu** podslovnímu tokenu;
* všem ostatním tokenům přiřadit speciální hodnotu `-100` ; (speciálním tokenům a pokračovacím částem). Tuto hodnotu PyTorch při výpočtu ztráty křížové entropie ve výchozím nastavení ignoruje, takže tyto pozice nepřispívají ke ztrátě při trénování a při vyhodnocování se přeskakují.

Token | Slovo | Štítek použitý při trénování
------|------|------------------------
[CLS] | *(speciální)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(speciální)* | -100

Další možností je označit všechny části slova a změnit štítek `B-DIS` na `I-DIS` u částí pokračování. Ať už zvolíte kteroukoli možnost, při predikci použijte štítek prvního podslovního tokenu jako štítek celého slova. Ukázkový sešit [s příkladem](NER-PyTorch.ipynb) ukazuje, jak toto zarovnání prakticky implementovat.

## Vyhodnocování modelů NER

Jak poznáme, zda je model NER dobrý? První možností je měřit **přesnost na úrovni tokenů**: , tedy procento tokenů se správným štítkem. Toto číslo je bohužel velmi zavádějící, protože ve většině textů tvoří naprostou většinu tokenů štítek `O` (; v oblíbené datové sadě CoNLL-2003 je to více než 80 %). „Model“, který vždy vrátí `O` , by dosáhl vysoké přesnosti, aniž by našel jedinou entitu!

Ve skutečnosti nám záleží na tom, zda jsme našli celé **entity**. . Při **vyhodnocování na úrovni entit** se predikovaná entita počítá jako správná, pouze pokud se její hranice *i* typ přesně shodují se skutečnou (zlatou) entitou. Poté můžeme spočítat:

* **Pravdivě pozitivní případy (TP)**: predikované entity, které se přesně shodují se zlatou entitou;
* **Falešně pozitivní případy (FP)**: predikované entity, které neodpovídají žádné zlaté entitě;
* **Falešně negativní případy (FN)**: zlaté entity, které model přehlédl.

Z těchto hodnot vypočítáme **preciznost** = TP / (TP + FP) (kolik nalezených entit je správných), **úplnost** = TP / (TP + FN) (kolik skutečných entit se podařilo najít), a **F1**, , což je jejich harmonický průměr: 2 × * preciznost * úplnost / (preciznost + úplnost).

Podívejme se, jak to funguje na krátké větě:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Správné | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Predikované | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Model správně označil 7 z 9 tokenů (78% přesnost na úrovni tokenů). Zlaté entity jsou `Barack Obama` (PER), `Honolulu` (LOC) a `Hawaii` (LOC). Model našel `Obama` (PER), `Honolulu` a `Hawaii`. Přesně se shodují pouze poslední dvě, takže TP = 2, FP = 1 (`Obama`, nesprávná hranice), FN = 1 (`Barack Obama`), a preciznost = úplnost = F1 = 2/3 ≈ 0,67. I nepatrná chyba v hranicích se počítá jako úplně přehlédnutá entita, proto bývají skóre na úrovni entit obvykle nižší než přesnost na úrovni tokenů – a mnohem výstižnější.

Nemusíte to implementovat sami: knihovna [`seqeval`](https://github.com/chakki-works/seqeval) počítá preciznost, úplnost a F1 na úrovni entit ze seznamů štítků BIO, a to pro jednotlivé typy entit i celkově:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Pokud máte několik typů entit, můžete skóre jednotlivých typů zprůměrovat různými způsoby (*Mikroprůměr* počítá všechny entity dohromady; *makroprůměr* přikládá všem typům stejnou váhu). Kterou možnost byste zvolili, pokud je pro vaši aplikaci obzvlášť důležitý jeden vzácný typ entity?

## ✍️ Ukázkové sešity: NER

Pokračujte ve studiu v následujících sešitech:

* [NER s TensorFlow](NER-TF.ipynb)
* [NER s PyTorch a Transformers](NER-PyTorch.ipynb) – doladění malého předtrénovaného transformeru (DistilBERT) na podmnožině dat CoNLL-2003

Pro notebook s PyTorch použijte Python 3.11 nebo 3.12 v odděleném prostředí, nikoli v prostředí pro lekce TensorFlow. V této složce vytvořte prostředí pomocí `python -m venv .venv` (nejprve zkontrolujte `python --version` nejdřív). Nainstalujte balíčky pro lekci příkazem odpovídajícím vašemu operačnímu systému:

| Operační systém | Příkaz k instalaci |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS nebo Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Otevřete notebook ve VS Code nebo ve své stávající instalaci Jupyter a vyberte jádro tohoto `.venv` prostředí. Pracovní adresář notebooku ponechte v této složce lekce. První buňka notebooku také spustí `%pip install -r requirements.txt`; žádné instalace nejsou skryté ani nepřipnuté. Pro počáteční stažení balíčků, datové sady a modelu je potřeba připojení k internetu. Výchozí experiment používá 2 000 trénovacích vět po dobu 3 epoch a po 500 větách pro validaci a testování.

Tato lekce připíná NumPy 2 a PyArrow společně, protože aktuální balíčky PyArrow vyžadují NumPy 2. Neinstalujte tento balíček do prostředí kurzu s Gensim, které vyžaduje NumPy 1.

**PLNĚ SPUŠTĚNO, 2026-12-12:** všech 17 buněk s kódem se spustilo s výchozím nastavením v Linux Dockeru na CPU s použitím Pythonu 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 a PyArrow 26.0.1. Notebook běžel 630,29 sekundy (přibližně 10,5 minuty), se dvěma výpočetními vlákny a limitem kontejneru na čtyři CPU. Přesnost entit při validaci/úplnost/F1 činily 0,860/0.868/0,864; F1 entit při testování bylo 0,829. Přesnost tokenů při validaci byla 97,7 % oproti 83,6 % při neustálém předpovídání `O`. Jde o výsledky jednoho běhu s nastaveným seedem, nikoli o zaručené skóre nebo benchmark hardwaru. Příklad s vlastní větou stále chybně klasifikoval `Eiffel Tower` jako organizaci.

Z kořenové složky repozitáře spusťte regresní testy dekodéru pomocí `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **PLNĚ SPUŠTĚNO:** všechny čtyři testy ve stejném prostředí prošly; kontrolovaly úryvek kódu z této lekce i notebook vůči `seqeval`. Chcete-li notebook znovu spustit a získat jeho provedenou kopii a zprávu JSON, použijte [testovací nástroj pro notebooky](../../../etc/notebook-tests/README.md); jeho závislosti pro spuštění jsou oddělené od požadavků této lekce. Trénování v nativním prostředí Windows, macOS ani na GPU **NEBYLO SPUŠTĚNO**: tato kontrola proběhla pouze na CPU v Linux Dockeru. Notebook TensorFlow ani volitelné varianty úlohy nebyly změněny ani znovu spuštěny.

**Kontrola modelu s otevřenými vahami, 2026-12-12.** Model i tokenizer se načtou `distilbert/distilbert-base-cased` v revizi `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, s použitím vah safetensors. Dokumentace [modelu od vydavatele](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) a [aktuální dokumentace Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) popisují podporu klasifikace tokenů. Vydavatel neuvádí data ukončení podpory ani stažení, takže údaje o životním cyklu a dostupnosti za šest měsíců jsou **NEOVĚŘENÉ**. Jde o místní cvičení, nikoli o schválení životního cyklu hostovaného modelu. Datová sada je rovněž připnuta ke konkrétní revizi `3a0c0677d3177b6122fceed3239dda7a5de6a514`; před jiným použitím si prostudujte její [kartu datové sady a licenci](https://huggingface.co/datasets/tomaarsen/conll2003) .

> **Datová sada.** `NER-TF.ipynb` trénuje se na základě souboru Kaggle [Anotovaný korpus pro rozpoznávání pojmenovaných entit](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Soubor `ner_dataset.csv` není v tomto repozitáři: stáhněte jej z Kaggle a před spuštěním umístěte vedle notebooku.

## Závěr

Model NER je **model klasifikace tokenů**, což znamená, že jej lze použít ke klasifikaci tokenů. Jde o velmi běžnou úlohu v NLP, která pomáhá rozpoznávat konkrétní entity v textu, například místa, jména, data a další.

## 🚀 Výzva

Dokončete níže odkazované zadání, ve kterém natrénujete model pro rozpoznávání pojmenovaných entit v lékařských termínech, a poté jej vyzkoušejte na jiné datové sadě.

## [Kvíz po přednášce](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Opakování a samostudium

Přečtěte si blogový příspěvek [Neuvěřitelná efektivita rekurentních neuronových sítí](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) a prohlubte si znalosti podle oddílu Další četba v tomto článku.

## [Zadání](lab/README.md)

V zadání k této lekci budete trénovat model pro rozpoznávání lékařských entit. Můžete začít trénováním modelu LSTM, jak je popsáno v této lekci, a poté přejít k použití transformerového modelu BERT. Přečtěte si [pokyny](lab/README.md) se všemi podrobnostmi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->