# Rozpoznávanie pomenovaných entít

Doteraz sme sa väčšinou venovali jednej úlohe NLP – klasifikácii. Existujú však aj ďalšie úlohy NLP, ktoré možno vykonávať pomocou neurónových sietí. Jednou z nich je **[Rozpoznávanie pomenovaných entít](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), ktoré sa zaoberá rozpoznávaním konkrétnych entít v texte, napríklad miest, mien osôb, časových intervalov, chemických vzorcov a podobne.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Príklad použitia NER

Predstavme si, že chcete vytvoriť chatovacieho robota v prirodzenom jazyku, podobného hlasovému asistentovi, ako je Amazon Alexa. Inteligentné chatovacie roboty fungujú tak, že *porozumejú* tomu, čo používateľ chce, tak, že vstupnú vetu klasifikujú. Výsledkom tejto klasifikácie je takzvaný **zámer**, ktorý určuje, čo má chatovací robot urobiť.

<img alt="Bot NER" src="../../../../../translated_images/sk/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Obrázok od autora

Používateľ však môže v rámci frázy uviesť aj niektoré parametre. Napríklad pri otázke na počasie môže zadať miesto alebo dátum. Robot by mal vedieť rozpoznať tieto entity a pred vykonaním akcie podľa toho vyplniť príslušné parametre. Práve na to slúži NER.

> ✅ Ďalším príkladom môže byť [analýza vedeckých medicínskych článkov](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Jednou z hlavných vecí, ktoré potrebujeme hľadať, sú konkrétne medicínske výrazy, napríklad choroby a liečivá. Malý počet chorôb sa pravdepodobne dá extrahovať pomocou vyhľadávania podreťazcov, no zložitejšie entity, ako sú chemické zlúčeniny a názvy liekov, si vyžadujú sofistikovanejší prístup.

## NER ako klasifikácia tokenov

Modely NER sú v podstate **modely klasifikácie tokenov**, pretože pri každom vstupnom tokene musíme rozhodnúť, či patrí k nejakej entite, a ak áno, do ktorej triedy entít.

Pozrime sa na názov tohto článku:

**Regurgitácia trojcípej chlopne** a **uhličitan lítny** **toxicita** u novorodenca.

Entity sú tu:

* Regurgitácia trojcípej chlopne je choroba (`DIS`)
* Uhličitan lítny je chemická látka (`CHEM`)
* Toxicita je tiež choroba (`DIS`)

Všimnite si, že jedna entita môže pozostávať z viacerých tokenov. A ako v tomto prípade, musíme rozlíšiť dve po sebe nasledujúce entity. Preto sa pre každú entitu bežne používajú dve triedy – jedna označuje prvý token entity (často sa používa `B-` predpona na označenie **začiatku**entity)a druhá označuje pokračovanie entity (`I-`pre **vnútorný**token). Na označenie všetkých ostatných tokenov používame aj triedu `O` ako triedu, ktorá zastupuje všetky **ostatné**tokeny. Takéto označovanie tokenov sa nazýva [označovanie BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (alebo IOB). Po označení bude náš názov vyzerať takto:

Token | Značka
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

### Čítanie a zapisovanie značiek BIO

Predpona `B-` nám umožňuje rozlíšiť dve entity rovnakého typu, ktoré stoja vedľa seba, pretože nová `B-` značka vždy označuje začiatok novej entity. Pozrime sa na všeobecný príklad s osobou (`PER`), organizáciou (`ORG`) a miestom (`LOC`) :

Token | Značka | Komentár
------|-----|--------
Angela | B-PER | tu sa začína entita novej osoby
Merkel | I-PER | ...a pokračuje
navštívila | O | nepatrí k žiadnej entite
the | O |
United | B-ORG | tu sa začína nová organizácia
Nations | I-ORG | ...a pokračuje
in | O |
New | B-LOC | tu sa začína nové miesto
York | I-LOC | ...a pokračuje
. | O |

Prevod značiek späť na entity je jednoduchý cyklus: pri každej značke `B-X`začnite novú entitu a pri každej značke `I-X` rovnakého typu ju rozšírte; entitu uzavrite pri značke `O` (alebo pri nasledujúcej entite). Model môže vytvoriť osamotenú značku `I-X`: vnútornú značku, ktorej nepredchádza entita daného typu. Podobne ako pri predvolenom vyhodnocovaní v knižnici `seqeval`, považujeme ju za začiatok novej entity, aj keď sa zmení typ entity:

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

Jej použitie na tabuľke vyššie vráti `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Pre `["met", "Angela", "Merkel", "."]` so značkami `O I-PER I-PER O`dekodér vráti `[("PER", "Angela Merkel")]`. Porovnanie so zlatými značkami `O B-PER I-PER O`, `seqeval` dáva F1 = 1.0: vrátená entita a hodnotená entita sa zhodujú. Ak `I-ORG` nasleduje `I-PER`, začne sa organizácia namiesto rozšírenia osoby.

Vyššie opísaná schéma sa niekedy nazýva IOB2. Môžete sa stretnúť aj so schémou *IOB1* (kde sa značka `B-` používa len na rozlíšenie dvoch susediacich entít rovnakého typu) a so schémou *BIOES* (ktorá pridáva značku `E-` pre **koniec**entity a značku `S-` pre **jednotokenové**entity). Základná myšlienka je rovnaká; dbajte len na to, aby ste pri trénovaní a vyhodnocovaní dôsledne používali jednu schému.

Keďže potrebujeme vytvoriť jednoznačnú korešpondenciu medzi tokenmi a triedami, môžeme z tohto obrázka natrénovať model neurónovej siete typu **many-to-many** :

![Obrázok znázorňujúci bežné architektúry rekurentných neurónových sietí.](../../../../../translated_images/sk/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Obrázok z [tohto blogového príspevku](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) od autora [Andrej Karpathy](http://karpathy.github.io/). Modely klasifikácie tokenov NER zodpovedajú na tomto obrázku architektúre úplne vpravo.*

## Trénovanie modelov NER

Keďže model NER je v podstate model klasifikácie tokenov, môžeme na túto úlohu použiť RNN, ktoré už poznáme. V tomto prípade každý blok rekurentnej siete vráti ID značky. V [notebooku TensorFlow](NER-TF.ipynb) je ukázané, ako natrénovať LSTM na klasifikáciu tokenov.

### Doladenie predtrénovaného transformera

LSTM sú dobrým začiatkom, ale v praxi sa vo väčšine moderných systémov NER dolaďuje predtrénovaný transformer, napríklad [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (pozri [predchádzajúce lekcie](../18-Transformers/README.md)). Predtrénovaný model už o jazyku veľa „vie“, takže postačí relatívne malá označená množina údajov a primerane krátke trénovanie. Postup je takýto:

1. Vezmite predtrénovaný model a na vrch pridajte malú klasifikačnú vrstvu pre **každý** výstupný vektor tokenu (v knižnici [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) je to `AutoModelForTokenClassification`). Počet výstupných tried je `2 * (number of entity types) + 1`: jedna trieda `B-` a jedna `I-` trieda pre každý typ entity, plus `O`.
2. Preveďte množinu údajov na slová so značkami BIO a tokenizujte ju tokenizátorom predtrénovaného modelu (viac o tom v nasledujúcej časti).
3. Trénujte pomocou bežnej straty krížovej entropie vypočítanej pre každý token a použite nízku rýchlosť učenia (približne `2e-5` až `5e-5`) počas niekoľkých epoch.
4. Vyhodnoťte model pomocou metrík na úrovni entít (pozri nižšie) na odloženej množine a spustite ho na vlastných vetách.

### Podslovné tokeny a zarovnávanie značiek

V praxi sa vyskytuje jedna komplikácia. Modely transformerov nepracujú s celými slovami, ale s **podslovnými tokenmi**: zriedkavé slovo sa rozdelí na niekoľko častí a do vety sa pridajú špeciálne tokeny, napríklad `[CLS]` a `[SEP]` . Výsledkom je, že počet tokenov už nezodpovedá počtu značiek na úrovni slov! Napríklad všeobecný tokenizátor BERT rozdelí slovo `Tricuspid` na `Tri`, `##cus` a `##pid` (označuje pokračovanie slova `##` , takže sa musíme rozhodnúť, čo urobiť s jedinou značkou)ktorá patrí danému slovu. `B-DIS` Tokenizátor nám s tým pomáha: dokáže určiť, z ktorého pôvodného slova pochádza každý token

v (`word_ids()` tokenizátoroch Hugging Face). Najbežnejšia stratégia je:

* priradiť značku slova **prvému** podslovnému tokenu;
* všetkým ostatným tokenom priradiť špeciálnu hodnotu `-100` špeciálnym tokenom a pokračovacím častiam (. Túto hodnotu funkcia krížovej entropie v PyTorch predvolene ignoruje, takže tieto pozície neprispievajú k strate pri trénovaní a pri vyhodnocovaní sa preskočia.)Token

Slovo | Značka použitá pri trénovaní | special
------|------|------------------------
[CLS] | *(špeciálny)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(špeciálny)* | -100

Ďalšou možnosťou je označiť všetky časti slova a zmeniť značku `B-DIS` na `I-DIS` pre pokračovacie časti. Nech už si vyberiete ktorúkoľvek možnosť, pri predikcii použijete značku prvého podslovného tokenu ako značku celého slova. V [ukážkovom notebooku](NER-PyTorch.ipynb) je ukázané, ako toto zarovnávanie prakticky implementovať.

## Vyhodnocovanie modelov NER

Ako zistíme, či je model NER dobrý? Prvým nápadom je zmerať **presnosť klasifikácie tokenov**: , teda percento tokenov so správnou značkou. Toto číslo je, žiaľ, veľmi zavádzajúce, pretože vo väčšine textov tvorí drvivú väčšinu tokenov značka `O` (v obľúbenej množine údajov CoNLL-2003 ich je viac než 80 %). „Model“, ktorý vždy predikuje `O` dosiahol by vysokú presnosť bez toho, aby našiel jedinú entitu!

V skutočnosti nás zaujíma, či sme našli celé **entity**. Pri **vyhodnocovaní na úrovni entít** sa predikovaná entita považuje za správnu iba vtedy, ak sa jej hranice *aj* typ presne zhodujú so skutočnou (referenčnou) entitou. Potom môžeme spočítať:

* **pravdivo pozitívne prípady (TP)**: predikované entity, ktoré sa presne zhodujú s referenčnou entitou;
* **falošne pozitívne prípady (FP)**: predikované entity, ktoré sa nezhodujú so žiadnou referenčnou entitou;
* **falošne negatívne prípady (FN)**: referenčné entity, ktoré model prehliadol.

Z týchto údajov vypočítame **precíznosť** = TP / (TP + FP) (koľko z nájdených entít je správnych), **úplnosť** = TP / (TP + FN) (koľko zo skutočných entít sa podarilo nájsť), a **F1**, čo je ich harmonický priemer: 2 * precíznosť * úplnosť / (precíznosť + úplnosť).

Pozrime sa, ako to funguje na krátkej vete:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Referenčné | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Predikované | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Model správne klasifikoval 7 z 9 tokenov (78 % presnosť klasifikácie tokenov). Referenčné entity sú `Barack Obama` (PER), `Honolulu` (LOC) a `Hawaii` (LOC). Model našiel `Obama` (PER), `Honolulu` a `Hawaii`. Iba posledné dve sú presné zhody, takže TP = 2, FP = 1 (`Obama`, nesprávne hranice), FN = 1 (`Barack Obama`), a precíznosť = úplnosť = F1 = 2/3 ≈ 0,67. Aj malá chyba v hranici sa počíta ako úplne prehliadnutá entita, preto bývajú skóre na úrovni entít zvyčajne nižšie než presnosť klasifikácie tokenov – a oveľa výpovednejšie.

Nemusíte to implementovať sami: knižnica [`seqeval`](https://github.com/chakki-works/seqeval) vypočíta precíznosť, úplnosť a F1 na úrovni entít zo zoznamov značiek BIO, a to osobitne pre každý typ entity aj celkovo:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Ak máte viacero typov entít, môžete spriemerovať skóre jednotlivých typov rôznymi spôsobmi (*mikropriemer* počíta všetky entity spoločne; *makropriemer* priraďuje každému typu rovnakú váhu). Ktoré skóre by ste sledovali, ak je pre vašu aplikáciu mimoriadne dôležitý jeden zriedkavý typ entity?

## ✍️ Ukážkové notebooky: NER

Pokračujte v štúdiu v nasledujúcich notebookoch:

* [NER s TensorFlow](NER-TF.ipynb)
* [Rozpoznávanie pomenovaných entít pomocou PyTorch a Transformers](NER-PyTorch.ipynb) – doladenie malého predtrénovaného transformera (DistilBERT) na podmnožine CoNLL-2003

V poznámkovom bloku pre PyTorch použite Python 3.11 alebo 3.12 v samostatnom prostredí, oddelenom od lekcií TensorFlow. V tomto priečinku vytvorte prostredie pomocou `python -m venv .venv` (skontrolujte `python --version` najprv). Nainštalujte balíky potrebné pre lekciu pomocou príkazu pre váš operačný systém:

| Operačný systém | Príkaz na inštaláciu |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS alebo Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Otvorte poznámkový blok vo VS Code alebo vo svojej existujúcej inštalácii Jupyter a vyberte jadro tohto `.venv` prostredia. Pracovný priečinok poznámkového bloku nechajte nastavený na priečinok tejto lekcie. Prvá bunka poznámkového bloku tiež spustí `%pip install -r requirements.txt`; žiadne skryté neinštalované ani nepripnuté závislosti sa nedoinštalujú. Na prvé stiahnutie balíkov, datasetu a modelu je potrebné internetové pripojenie. Predvolené experimentálne nastavenie používa 2 000 tréningových viet počas 3 epoch a po 500 viet na validáciu a testovanie.

Táto lekcia pripína NumPy 2 a PyArrow spolu, pretože aktuálne balíky PyArrow vyžadujú NumPy 2. Neinštalujte túto sadu do prostredia Gensim používaného v kurze, ktoré vyžaduje NumPy 1.

**EXECUTED-FULL, 2026-12-12:** všetkých 17 buniek s kódom sa spustilo s predvolenými nastaveniami v Linux Docker na procesore CPU, s použitím Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 a PyArrow 26.0.1. Spustenie poznámkového bloku trvalo 630.29 sekundy (približne 10,5 minúty), pri použití dvoch výpočtových vlákien a limitu kontajnera na štyri jadrá CPU. Presnosť entít pri validácii/úplnosť/a F1 dosiahli hodnoty 0.860/0.868/0.864; F1 entít pri testovaní bolo 0.829. Presnosť tokenov pri validácii bola 97,7 %, v porovnaní s 83,6 % pri neustálom predikovaní `O`. Ide o výsledky jedného behu s nastaveným náhodným semenom, nie o zaručené skóre ani benchmark hardvéru. V príklade s vlastnou vetou boli stále nesprávne klasifikované `Eiffel Tower` ako organizácia.

Regresné testy dekodéra spustíte z koreňového priečinka repozitára pomocou `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** všetky štyri testy prešli v rovnakom prostredí a overili úryvok z tejto lekcie aj poznámkový blok voči `seqeval`. Ak chcete poznámkový blok spustiť znova a vytvoriť spustenú kópiu aj JSON správu, použite [testovací nástroj pre poznámkové bloky](../../../etc/notebook-tests/README.md); jeho závislosti na spustenie sú oddelené od požiadaviek tejto lekcie. Tréning na natívnom Windows, macOS a GPU sa **NEVYKONAL**: táto kontrola prebehla iba na Linux Docker s CPU. Poznámkový blok TensorFlow a voliteľné varianty výzvy sa nezmenili ani sa nespúšťali znova.

**Kontrola modelu s otvorenými váhami, 2026-12-12.** Model aj tokenizer sa načítajú `distilbert/distilbert-base-cased` vo verzii `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, s použitím váh safetensors. Karta modelu od [vydavateľa s pripnutou verziou](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) a [aktuálna dokumentácia Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) opisujú podporu klasifikácie tokenov. Vydavateľ neuvádza dátumy ukončenia podpory ani vyradenia, preto sú dátumy životného cyklu a dostupnosť počas šiestich mesiacov **NEOVERENÉ**. Ide o lokálne cvičenie, nie o schválenie životného cyklu hosťovaného modelu. Dataset je tiež pripnutý na revíziu `3a0c0677d3177b6122fceed3239dda7a5de6a514`; pred iným použitím si preštudujte jeho [kartu datasetu a licenciu](https://huggingface.co/datasets/tomaarsen/conll2003) .

> **Dataset.** `NER-TF.ipynb` sa trénuje na datasete Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Súbor `ner_dataset.csv` nie je v tomto repozitári: stiahnite si ho z Kaggle a pred spustením ho umiestnite vedľa poznámkového bloku.

## Záver

Model NER je **model klasifikácie tokenov**, čo znamená, že ho možno použiť na klasifikáciu tokenov. Ide o veľmi častú úlohu v NLP, ktorá pomáha rozpoznávať konkrétne entity v texte, napríklad miesta, mená, dátumy a ďalšie.

## 🚀 Výzva

Vypracujte nižšie uvedenú úlohu: natrénujte model na rozpoznávanie pomenovaných entít pre medicínske termíny a potom ho vyskúšajte na inom datasete.

## [Kvíz po lekcii](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Opakovanie a samostatné štúdium

Prečítajte si blogový článok [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) a prehĺbte si vedomosti podľa časti Further Reading v tomto článku.

## [Zadanie](lab/README.md)

V zadaní k tejto lekcii budete musieť natrénovať model na rozpoznávanie medicínskych entít. Môžete začať tréningom modelu LSTM podľa opisu v tejto lekcii a potom pokračovať použitím transformačného modelu BERT. Prečítajte si [pokyny](lab/README.md) so všetkými podrobnosťami.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->