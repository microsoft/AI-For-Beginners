# Prepoznavanje imenovanih entiteta

Do sada smo se uglavnom bavili jednim zadatkom iz obrade prirodnog jezika — klasifikacijom. Međutim, postoje i drugi zadaci iz obrade prirodnog jezika koji se mogu rešavati neuronskim mrežama. Jedan od njih je **[prepoznavanje imenovanih entiteta](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), koje se bavi prepoznavanjem određenih entiteta u tekstu, kao što su mesta, imena osoba, vremenski intervali, hemijske formule i slično.

## [Kviz pre predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Primer upotrebe NER-a

Pretpostavimo da želite da napravite četbota za prirodni jezik, sličnog glasovnom asistentu kao što je Amazon Alexa. Način na koji rade inteligentni četbotovi jeste da *razumeju* šta korisnik želi tako što klasifikuju ulaznu rečenicu. Rezultat ove klasifikacije naziva se **namera**, koja određuje šta četbot treba da uradi.

<img alt="Bot NER" src="../../../../../translated_images/sr/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Slika autora

Međutim, korisnik može da navede i neke parametre u okviru fraze. Na primer, kada pita kakvo je vreme, može da navede lokaciju ili datum. Bot treba da ume da razume te entitete i da u skladu s tim popuni odgovarajuća polja parametara pre nego što izvrši radnju. Upravo tu nastupa NER.

> ✅ Drugi primer bi bilo [analiziranje naučnih medicinskih radova](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Jedna od glavnih stvari koje treba da tražimo jesu konkretni medicinski termini, kao što su bolesti i medicinske supstance. Iako se mali broj bolesti verovatno može izdvojiti pretragom podniski, složeniji entiteti, poput hemijskih jedinjenja i naziva lekova, zahtevaju složeniji pristup.

## NER kao klasifikacija tokena

NER modeli su u suštini **modeli za klasifikaciju tokena**, jer za svaki ulazni token moramo da odlučimo da li pripada nekom entitetu i, ako pripada, kojoj klasi entiteta.

Razmotrimo naslov sledećeg rada:

**Regurgitacija trikuspidalnog zaliska** i **litijum-karbonata** **toksičnost** kod novorođenčeta.

Entiteti su ovde:

* Regurgitacija trikuspidalnog zaliska je bolest (`DIS`)
* Litijum-karbonat je hemijska supstanca (`CHEM`)
* Toksičnost je takođe bolest (`DIS`)

Imajte na umu da jedan entitet može da obuhvata više tokena. Takođe, kao u ovom slučaju, moramo da razlikujemo dva uzastopna entiteta. Zato je uobičajeno koristiti dve klase za svaki entitet — jednu koja označava prvi token entiteta (često se koristi `B-` prefiks, za **b**početak), a drugu za nastavak entiteta (`I-`, za **i**unutrašnji token). Kao klasu koja predstavlja sve `O` koristimo **o**stale tokene. Ovakvo označavanje tokena naziva se [BIO označavanje](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (ili IOB). Kada označimo tokene, naš naslov će izgledati ovako:

Token | Oznaka
------|-----
Trikuspidalni | B-DIS
zalistak | I-DIS
regurgitacija | I-DIS
i | O
litijum | B-CHEM
karbonat | I-CHEM
toksičnost | B-DIS
kod | O
jednog | O
novorođenčeta | O
deteta | O
. | O

### Čitanje i zapisivanje BIO oznaka

Prefiks `B-` nam omogućava da razdvojimo dva entiteta istog tipa koji se nalaze jedan pored drugog, jer nova `B-` oznaka uvek započinje novi entitet. Pogledajmo primer opšte namene sa entitetima osoba (`PER`), organizacija (`ORG`) i lokacija (`LOC`) :

Token | Oznaka | Komentar
------|-----|--------
Angela | B-PER | ovde počinje novi entitet osobe
Merkel | I-PER | ...i nastavlja se
posetila je | O | ne pripada nijednom entitetu
Ujedinjene | O |
Nacije | B-ORG | ovde počinje nova organizacija
Nacije | I-ORG | ...i nastavlja se
u | O |
Njujorku | B-LOC | ovde počinje nova lokacija
Jorku | I-LOC | ...i nastavlja se
. | O |

Vraćanje od oznaka do entiteta jednostavna je petlja: započnite novi entitet za svaki `B-X`, proširite ga za svaki `I-X` istog tipa, a zatvorite ga na `O` (ili pri pojavi sledećeg entiteta). Model može da proizvede usamljenu oznaku `I-X`: unutrašnju oznaku bez prethodnog entiteta tog tipa. Kao i `seqeval`podrazumevana evaluacija, tretiramo je kao početak novog entiteta, uključujući i slučaj kada se tip entiteta promeni:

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

Pozivanjem na gornjoj tabeli dobijamo `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Za `["met", "Angela", "Merkel", "."]` sa oznakama `O I-PER I-PER O`, dekoder vraća `[("PER", "Angela Merkel")]`. U poređenju sa zlatnim oznakama `O B-PER I-PER O`, `seqeval` dobijamo F1 = 1.0: vraćeni entitet i ocenjeni entitet se podudaraju. Ako `I-ORG` sledi `I-PER`, započinje organizaciju umesto da proširi osobu.

Gore opisana šema se ponekad naziva IOB2. Možda ćete naići i na *IOB1* (gde se `B-` koristi samo za razdvajanje dva susedna entiteta istog tipa) i *BIOES* (koji dodaje oznaku `E-` za **e**nd entiteta i oznaku `S-` za **s**ingle-token entitete). Ideje su iste; samo vodite računa da dosledno koristite jednu šemu za obuku i evaluaciju.

Pošto treba da uspostavimo korespondenciju jedan-na-jedan između tokena i klasa, za ovaj zadatak možemo da obučimo desni **model neuronske mreže sa mnogostrukim ulazima i izlazima** sa ove slike:

![Slika koja prikazuje uobičajene obrasce rekurentnih neuronskih mreža.](../../../../../translated_images/sr/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Slika preuzeta sa [ovog blog posta](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autora [Andreja Karpatija](http://karpathy.github.io/). Modeli za klasifikaciju NER tokena odgovaraju krajnjoj desnoj arhitekturi neuronske mreže na ovoj slici.*

## Obuka NER modela

Pošto je NER model u suštini model za klasifikaciju tokena, za ovaj zadatak možemo da koristimo RNN-ove koji su nam već poznati. U ovom slučaju, svaki blok rekurentne mreže vraća ID oznake. U [TensorFlow beležnici](NER-TF.ipynb) prikazano je kako da obučite LSTM za klasifikaciju tokena.

### Fino podešavanje unapred obučenog transformera

LSTM-ovi su dobar početak, ali u praksi većina savremenih NER sistema fino podešava unapred obučen transformer, kao što je [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (pogledajte [prethodne lekcije](../18-Transformers/README.md)). Unapred obučeni model već mnogo toga „zna“ o jeziku, pa su dovoljni relativno mali označeni skup podataka i umerena količina obuke. Postupak je sledeći:

1. Uzmite unapred obučeni model i dodajte mali klasifikacioni sloj na vrh izlaza **svakog** vektora tokena (u biblioteci [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) to je `AutoModelForTokenClassification`). Broj izlaznih klasa je `2 * (number of entity types) + 1`: jedna klasa `B-` i po jedna `I-` klasa za svaki tip entiteta, uz `O`.
2. Pretvorite skup podataka u reči sa BIO oznakama i tokenizujte ga pomoću tokenizatora unapred obučenog modela (više o tome sledi u narednom odeljku).
3. Obučavajte model uobičajenim gubitkom unakrsne entropije izračunatim za svaki token, koristeći malu stopu učenja (oko `2e-5` do `5e-5`) tokom nekoliko epoha.
4. Procenite model pomoću metrika na nivou entiteta (pogledajte ispod) na izdvojenom skupu, a zatim ga pokrenite nad sopstvenim rečenicama.

### Podrečne jedinice i poravnanje oznaka

Postoji jedna praktična komplikacija. Transformerski modeli ne rade sa celim rečima, već sa **podrečnim tokenima**: retka reč se deli na nekoliko delova, a rečenici se dodaju specijalni tokeni, kao što su `[CLS]` i `[SEP]` . Zbog toga se broj tokena više ne podudara sa brojem oznaka na nivou reči! Na primer, BERT-ov tokenizator opšte namene deli reč `Tricuspid` na `Tri`, `##cus` i `##pid` (prefiks označava nastavak reči `##` , pa moramo da odlučimo šta da radimo sa jednom oznakom)koja pripada toj reči. `B-DIS` Tokenizator nam u tome pomaže: može da nam kaže od koje izvorne reči potiče svaki token

u (`word_ids()` Hugging Face tokenizers). Najčešća strategija je:

* dodelite oznaku reči **prvom** podrečnom tokenu;
* svim ostalim tokenima dodelite posebnu vrednost `-100` svim ostalim tokenima (specijalnim tokenima i nastavcima). To je vrednost koju PyTorch-ov gubitak unakrsne entropije podrazumevano ignoriše, pa ove pozicije ne doprinose gubitku tokom obuke i preskaču se tokom evaluacije.

Token | Reč | Oznaka korišćena za obuku
------|------|------------------------
[CLS] | *(specijalni)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(specijalni)* | -100

Druga mogućnost je da označite sve delove reči, tako što ćete promeniti oznaku `B-DIS` u `I-DIS` za nastavne delove. Šta god da izaberete, u trenutku predviđanja uzmite oznaku prvog podrečnog tokena kao oznaku cele reči. U [primeru u beležnici](NER-PyTorch.ipynb) prikazano je kako da ovo poravnanje primenite u praksi.

## Evaluacija NER modela

Kako da znamo да ли је NER модел добар? Прва идеја је да измеримо **тачност токена**: проценат токена са исправном ознаком. Нажалост, овај број је веома обмањујући, јер су у већини текстова далеко најбројнији токени `O` (у популарном скупу података CoNLL-2003 њихов удео је већи од 80%). „Модел“ који увек враћа `O` постигао би високу тачност, а да не пронађе ниједан ентитет!

Оно што нас заиста занима јесте да ли смо пронашли целе **ентитете**. У **евалуацији на нивоу ентитета** предвиђени ентитет се рачуна као исправан само ако се обе његове границе *и* његов тип тачно подударају са стварним (златним) ентитетом. Затим можемо да пребројимо:

* **Тачно позитивне резултате (TP)**: предвиђене ентитете који се тачно подударају са златним ентитетом;
* **Лажно позитивне резултате (FP)**: предвиђене ентитете који се не подударају ни са једним златним ентитетом;
* **Лажно негативне резултате (FN)**: златне ентитете које је модел пропустио.

На основу ових вредности израчунавамо **прецизност** = TP / (TP + FP) (колико је пронађених ентитета исправно), **одзив** = TP / (TP + FN) (колико је стварних ентитета пронађено), и **F1**, који представља њихову хармонијску средину: 2 * прецизност * одзив / (прецизност + одзив).

Погледајмо како ово функционише на краткој реченици:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Златна | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Предвиђена | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Модел тачно предвиђа 7 од 9 токена (78% тачности токена). Златни ентитети су `Barack Obama` (PER), `Honolulu` (LOC) и `Hawaii` (LOC). Модел је пронашао `Obama` (PER), `Honolulu` и `Hawaii`. Само последња два су тачна подударања, па је TP = 2, FP = 1 (`Obama`, погрешна граница), FN = 1 (`Barack Obama`), а прецизност = одзив = F1 = 2/3 ≈ 0,67. Мало одступање у граници рачуна се као потпуни промашај, због чега су резултати на нивоу ентитета обично нижи од тачности токена — и много реалнији.

Не морате сами да имплементирате ово: библиотека [`seqeval`](https://github.com/chakki-works/seqeval) израчунава прецизност, одзив и F1 на нивоу ентитета из листа BIO ознака, за сваки тип ентитета појединачно и укупно:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Ако имате више типова ентитета, резултате за појединачне типове можете усредњити на различите начине (*микро* усредњавање обједињује све ентитете; *макро* усредњавање даје исту тежину сваком типу). Који начин бисте изабрали ако је један редак тип ентитета посебно важан за вашу примену?

## ✍️ Примери у бележницама: NER

Наставите са учењем у следећим бележницама:

* [NER са TensorFlow-ом](NER-TF.ipynb)
* [NER помоћу PyTorch-а и Transformers-а](NER-PyTorch.ipynb) - фино подешавање малог унапред обученог трансформера (DistilBERT) на подскупу скупа података CoNLL-2003

За PyTorch бележницу користите Python 3.11 или 3.12 у засебном окружењу, одвојеном од лекција о TensorFlow-у. Из ове фасцикле направите окружење помоћу `python -m venv .venv` (проверите `python --version` прво). Инсталирајте пакете за лекцију командом за свој оперативни систем:

| Оперативни систем | Команда за инсталацију |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS или Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Отворите бележницу у VS Code-у или постојећој инсталацији Jupyter-а и изаберите језгро овог `.venv` окружења. Радни директоријум бележнице нека буде ова фасцикла лекције. Прва ћелија бележнице такође покреће `%pip install -r requirements.txt`; нема скривених инсталација са неприкованим верзијама. За почетно преузимање пакета, скупа података и модела потребан је приступ интернету. Подразумевани експеримент користи 2.000 реченица за обучавање током 3 епохе и по 500 реченица за валидацију и тестирање.

Ова лекција истовремено фиксира NumPy 2 и PyArrow јер су за тренутне PyArrow пакете потребни NumPy 2. Немојте инсталирати овај скуп пакета преко Gensim окружења курса, коме је потребан NumPy 1.

**EXECUTED-FULL, 2026-12-12:** свих 17 ћелија са кодом покренуто је са подразумеваним подешавањима у Linux Docker-у на CPU-у, користећи Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 и PyArrow 26.0.1. Покретање бележнице трајало је 630,29 секунди (око 10,5 минута), уз две нити за израчунавање и ограничење контејнера од четири CPU језгра. Прецизност ентитета на валидацији/одзив/F1 били су 0,860/0.868/0,864; F1 ентитета на тесту био је 0,829. Тачност токена на валидацији била је 97,7%, наспрам 83,6% када се увек предвиђа `O`. Ово су резултати једног покретања са фиксираним семеном, а не загарантовани резултати нити мерило перформанси хардвера. Пример са прилагођеном реченицом и даље погрешно класификује `Eiffel Tower` као организацију.

Из корена спремишта покрените регресионе тестове декодера командом `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** сва четири теста су прошла у истом окружењу, проверавајући и исечак кода из ове лекције и бележницу у односу на `seqeval`. Да бисте поновили целу бележницу са копијом у којој је код већ покренут и JSON извештајем, користите [окружење за тестирање бележница](../../../etc/notebook-tests/README.md); његове зависности за извршавање одвојене су од захтева ове лекције. Обука на изворном Windows-у, macOS-у и GPU-у **NOT RUN**: ова провера је обављена само на Linux Docker-у са CPU-ом. TensorFlow бележница и опционе варијанте изазова нису мењане нити поново покретане.

**Провера модела са отвореним тежинама, 2026-12-12.** Модел и токенизатор се учитавају `distilbert/distilbert-base-cased` на ревизији `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, користећи тежине safetensors. Документација [картице модела коју је објавио издавач](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) и [тренутна документација за Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) описују подршку за класификацију токена. Издавач није навео датуме застаревања нити повлачења, па датуми животног циклуса и доступност током шест месеци **UNVERIFIED**. Ово је локална вежба, а не одобрење животног циклуса хостованог модела. Ревизија скупа података је такође фиксирана на `3a0c0677d3177b6122fceed3239dda7a5de6a514`; преиспитајте његову [картицу скупа података и лиценцу](https://huggingface.co/datasets/tomaarsen/conll2003) пре других начина коришћења.

> **Скуп података.** `NER-TF.ipynb` за обучавање користи Kaggle скуп [означеног корпуса за препознавање именованих ентитета](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Датотека `ner_dataset.csv` није у овом спремишту: преузмите је са Kaggle-а и поставите је поред бележнице пре него што је покренете.

## Закључак

NER модел је модел за **класификацију токена**, што значи да се може користити за класификацију токена. Ово је веома чест задатак у NLP-у, који помаже у препознавању одређених ентитета у тексту, укључујући места, имена, датуме и друго.

## 🚀 Изазов

Урадите задатак на линку испод да бисте обучили модел за препознавање именованих ентитета за медицинске термине, а затим га испробајте на другом скупу података.

## [Квиз после предавања](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Понављање и самостално учење

Прочитајте блог [Изненађујућа делотворност рекурентних неуронских мрежа](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) и пратите одељак „Додатна литература“ у том чланку да бисте продубили своје знање.

## [Задатак](lab/README.md)

У задатку за ову лекцију треба да обучите модел за препознавање медицинских ентитета. Можете почети обуком LSTM модела, као што је описано у овој лекцији, а затим наставити са коришћењем BERT трансформер модела. Прочитајте [упутства](lab/README.md) да бисте сазнали све детаље.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->