# Prepoznavanje imenovanih entiteta

Dosad smo se uglavnom usredotočili na jedan zadatak obrade prirodnog jezika — klasifikaciju. Međutim, postoje i drugi zadaci obrade prirodnog jezika koji se mogu obavljati neuronskim mrežama. Jedan od tih zadataka jest **[prepoznavanje imenovanih entiteta](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), koje se bavi prepoznavanjem određenih entiteta u tekstu, kao što su mjesta, imena osoba, vremenski intervali, kemijske formule i slično.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Primjer upotrebe NER-a

Pretpostavimo da želite razviti chatbota za prirodni jezik, sličnog glasovnom asistentu kao što je Amazon Alexa. Način rada inteligentnih chatbotova jest da *razumiju* što korisnik želi tako da klasificiraju tekst ulazne rečenice. Rezultat te klasifikacije naziva se **namjera**, koja određuje što chatbot treba učiniti.

<img alt="Bot NER" src="../../../../../translated_images/hr/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Slika autora

Međutim, korisnik može navesti neke parametre kao dio izraza. Primjerice, kada pita za vremensku prognozu, može odrediti lokaciju ili datum. Bot bi trebao moći razumjeti te entitete i u skladu s time popuniti mjesta za parametre prije izvršavanja radnje. Upravo tu dolazi do izražaja NER.

> ✅ Drugi bi primjer bio [analiziranje znanstvenih medicinskih radova](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Jedna od glavnih stvari koje trebamo tražiti jesu određeni medicinski pojmovi, kao što su bolesti i medicinske tvari. Iako se manji broj bolesti vjerojatno može izdvojiti pretraživanjem podnizova, složeniji entiteti, kao što su kemijski spojevi i nazivi lijekova, zahtijevaju složeniji pristup.

## NER kao klasifikacija tokena

NER modeli su u osnovi **modeli za klasifikaciju tokena**, jer za svaki ulazni token moramo odlučiti pripada li entitetu ili ne, a ako pripada — kojoj klasi entiteta.

Razmotrimo naslov sljedećeg rada:

**Regurgitacija trikuspidalnog zaliska** i **litijev karbonat** **toksičnost** u novorođenčeta.

Entiteti su ovdje:

* Regurgitacija trikuspidalnog zaliska jest bolest (`DIS`)
* Litijev karbonat kemijska je tvar (`CHEM`)
* Toksičnost je također bolest (`DIS`)

Primijetite da se jedan entitet može protezati preko nekoliko tokena. Osim toga, kao u ovom slučaju, moramo razlikovati dva uzastopna entiteta. Stoga je uobičajeno upotrebljavati dvije klase za svaki entitet — jednu koja označava prvi token entiteta (često se upotrebljava prefiks `B-` za **B**početak), a drugu za nastavak entiteta (`I-`, za **I**unutarnji token). Također upotrebljavamo `O` kao klasu za predstavljanje svih **ostalih**tokena. Takvo označavanje tokena naziva se [BIO označavanje](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (ili IOB). Nakon označavanja, naš bi naslov izgledao ovako:

Token | Oznaka
------|-----
Trikuspidalni | B-DIS
zalistak | I-DIS
regurgitacija | I-DIS
i | O
litijev | B-CHEM
karbonat | I-CHEM
toksičnost | B-DIS
u | O
jednog | O
novorođenog | O
djeteta | O
. | O

### Čitanje i pisanje BIO oznaka

Prefiks `B-` omogućuje nam da razdvojimo dva entiteta istog tipa koji su jedan do drugoga jer nova `B-` oznaka uvijek započinje novi entitet. Pogledajmo primjer opće namjene s entitetima osobe (`PER`), organizacije (`ORG`) i lokacije (`LOC`) :

Token | Oznaka | Komentar
------|-----|--------
Angela | B-PER | ovdje počinje novi entitet osobe
Merkel | I-PER | ...i nastavlja se
posjetila je | O | nije dio nijednog entiteta
Ujedinjene | O |
Nacije | B-ORG | ovdje počinje nova organizacija
Nacije | I-ORG | ...i nastavlja se
u | O |
New | B-LOC | ovdje počinje nova lokacija
York | I-LOC | ...i nastavlja se
. | O |

Povratak od oznaka do entiteta jednostavna je petlja: započnite novi entitet na svakom `B-X`, proširite ga na svakom `I-X` istog tipa i zatvorite ga na `O` (ili na sljedećem entitetu). Model može proizvesti usamljenu oznaku `I-X`: unutarnju oznaku bez prethodnog entiteta tog tipa. Kao i u zadanim postavkama `seqeval`a, tretiramo je kao početak novog entiteta, uključujući i slučaj promjene tipa entiteta:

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

Pozivanje funkcije na gornjoj tablici vraća `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Za `["met", "Angela", "Merkel", "."]` s oznakama `O I-PER I-PER O`, dekoder vraća `[("PER", "Angela Merkel")]`. U usporedbi sa zlatnim oznakama `O B-PER I-PER O`, `seqeval` daje F1 = 1.0: vraćeni entitet i bodovani entitet podudaraju se. Ako `I-ORG` slijedi `I-PER`, započinje organizaciju umjesto da proširi osobu.

Gore opisani sustav ponekad se naziva IOB2. Možete naići i na *IOB1* (gdje se `B-` upotrebljava samo za razdvajanje dvaju susjednih entiteta istog tipa) te na *BIOES* (koji dodaje `E-` za **e**nd na kraju entiteta i `S-` za **s**jednotokenske entitete). Ideje su iste; samo pazite da dosljedno upotrebljavate isti sustav tijekom treniranja i evaluacije.

Budući da moramo uspostaviti korespondenciju jedan-na-jedan između tokena i klasa, iz ove slike možemo trenirati desno prikazani **višestruki-ulaz-višestruki-izlaz** model neuronske mreže:

![Slika koja prikazuje uobičajene obrasce rekurentnih neuronskih mreža.](../../../../../translated_images/hr/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Slika preuzeta iz [ovog bloga](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autora [Andreja Karpathyja](http://karpathy.github.io/). Modeli za klasifikaciju NER tokena odgovaraju krajnjoj desnoj arhitekturi neuronske mreže na ovoj slici.*

## Treniranje NER modela

Budući da je NER model u osnovi model za klasifikaciju tokena, za taj zadatak možemo upotrijebiti RNN-ove koji su nam već poznati. U ovom slučaju svaki blok rekurentne mreže vraća ID oznake. Bilježnica [TensorFlowa](NER-TF.ipynb) pokazuje kako trenirati LSTM za klasifikaciju tokena.

### Dodatno treniranje unaprijed treniranog transformera

LSTM-ovi su dobro polazište, no u praksi se većina suvremenih NER sustava dodatno trenira na unaprijed treniranom transformeru kao što je [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (pogledajte [prethodne lekcije](../18-Transformers/README.md)). Unaprijed trenirani model već mnogo toga „zna” o jeziku pa su dovoljni razmjerno malen označeni skup podataka i umjerena količina treniranja. Postupak je sljedeći:

1. Uzmite unaprijed trenirani model i na vrh dodajte mali klasifikacijski sloj za **svaki** izlazni vektor tokena (u biblioteci [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) to je `AutoModelForTokenClassification`). Broj izlaznih klasa iznosi `2 * (number of entity types) + 1`: jedna klasa za `B-` svaki entitet i jedna `I-` klasa za svaki tip entiteta, uz `O`.
2. Pretvorite skup podataka u riječi s BIO oznakama i tokenizirajte ga tokenizerom unaprijed treniranog modela (više o tome u sljedećem odjeljku).
3. Trenirajte uobičajenim gubitkom unakrsne entropije izračunatim za svaki token, uz malu stopu učenja (oko `2e-5` do `5e-5`) tijekom nekoliko epoha.
4. Evaluirajte model pomoću metrika na razini entiteta (pogledajte u nastavku) na izdvojenom skupu podataka i pokrenite ga na vlastitim rečenicama.

### Podriječni tokeni i poravnanje oznaka

Postoji jedna praktična komplikacija. Transformerski modeli ne rade s cijelim riječima, nego s **podriječnim tokenima**: rijetka se riječ dijeli na nekoliko dijelova, a rečenici se dodaju posebni tokeni kao što su `[CLS]` i `[SEP]` . Zbog toga se broj tokena više ne podudara s brojem oznaka na razini riječi! Primjerice, tokenizer opće namjene za BERT dijeli riječ `Tricuspid` na `Tri`, `##cus` i `##pid` (. Prefiks označava nastavak riječi `##` pa moramo odlučiti što učiniti s jednom oznakom)koja pripada toj riječi. `B-DIS` Tokenizer nam u tome pomaže: može nam reći od koje izvorne riječi potječe svaki token

u (`word_ids()` Hugging Face tokenizers). Najčešća je strategija:

* dodijeliti oznaku riječi **prvom** podriječnom tokenu;
* dodijeliti posebnu vrijednost `-100` svim ostalim tokenima (posebnim tokenima i dijelovima koji nastavljaju riječ). To je vrijednost koju PyTorchov gubitak unakrsne entropije prema zadanim postavkama zanemaruje, pa te pozicije ne pridonose gubitku treniranja i preskaču se tijekom evaluacije.

Token | Riječ | Oznaka za treniranje
------|------|------------------------
[CLS] | *(posebni)* | -100
Tri | Trikuspidalni | B-DIS
##kus | Trikuspidalni | -100
##pid | Trikuspidalni | -100
zalistak | zalistak | I-DIS
[SEP] | *(posebni)* | -100

Druga je mogućnost označiti sve dijelove riječi i promijeniti `B-DIS` u `I-DIS` za dijelove koji nastavljaju riječ. Koju god mogućnost odaberete, tijekom predviđanja oznaku prvog podriječnog tokena uzmite kao oznaku cijele riječi. Primjerna [bilježnica](NER-PyTorch.ipynb) pokazuje kako to poravnanje praktično implementirati.

## Evaluacija NER modela

Kako možemo znati je li NER model dobar? Prva je ideja izmjeriti **točnost tokena**: , odnosno postotak tokena s ispravnom oznakom. Nažalost, taj broj može jako zavarati jer su u većini tekstova daleko najbrojniji tokeni `O` (u popularnom skupu podataka CoNLL-2003 njihov je udio veći od 80 %). „Model” koji uvijek daje izlaz `O` postigao bi visoku točnost, a da pritom ne pronađe nijedan entitet!

Ono do čega nam je zapravo stalo jest jesmo li pronašli cijele **entitete**. Pri **evaluaciji na razini entiteta** predviđeni se entitet smatra točnim samo ako se njegove granice *i* tip točno podudaraju sa stvarnim (zlatnim) entitetom. Zatim možemo prebrojiti:

* **istinski pozitivne rezultate (TP)**: predviđene entitete koji se točno podudaraju sa zlatnim entitetom;
* **lažno pozitivne rezultate (FP)**: predviđene entitete koji se ne podudaraju ni s jednim zlatnim entitetom;
* **lažno negativne rezultate (FN)**: zlatne entitete koje je model propustio.

Na temelju toga izračunavamo **preciznost** = TP / (TP + FP) (koliko je pronađenih entiteta ispravno), **odziv** = TP / (TP + FN) (koliko je stvarnih entiteta pronađeno), i **F1**, , njihovu harmonijsku sredinu: 2 * preciznost * odziv / (preciznost + odziv).

Pogledajmo kako to funkcionira na kratkoj rečenici:

Token | Barack | Obama | je | rođen | u | Honoluluu | , | na Havajima | .
------|--------|-------|-----|------|----|----------|---|--------|---
Zlatna oznaka | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Predviđena oznaka | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Model ispravno označi 7 od 9 tokena (78 % točnosti tokena). Zlatni entiteti su `Barack Obama` (PER), `Honolulu` (LOC) i `Hawaii` (LOC). Model je pronašao `Obama` (PER), `Honolulu` i `Hawaii`. Samo se posljednja dva potpuno podudaraju pa je TP = 2, FP = 1 (`Obama`, pogrešna granica), FN = 1 (`Barack Obama`), a preciznost = odziv = F1 = 2/3 ≈ 0.67. Pogrešno određivanje granice, čak i za malo, računa se kao potpuni promašaj. Zato su rezultati na razini entiteta obično niži od točnosti tokena — i mnogo realističniji.

Ne morate to sami implementirati: biblioteka [`seqeval`](https://github.com/chakki-works/seqeval) izračunava preciznost, odziv i F1 na razini entiteta iz popisa BIO oznaka, zasebno za svaki tip entiteta i ukupno:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Ako imate više tipova entiteta, rezultate za pojedine tipove možete prosječiti na različite načine (*mikro* prosjek objedinjuje sve entitete; *makro* prosjek daje jednaku težinu svakom tipu). Koji biste odabrali kad je jedan rijetki tip entiteta osobito važan za vašu primjenu?

## ✍️ Primjerne bilježnice: NER

Nastavite učiti u sljedećim bilježnicama:

* [NER uz TensorFlow](NER-TF.ipynb)
* [NER uz PyTorch i Transformers](NER-PyTorch.ipynb) – fino podešavanje malog unaprijed istreniranog transformera (DistilBERT) na podskupu skupa CoNLL-2003

Za bilježnicu za PyTorch upotrijebite Python 3.11 ili 3.12 u zasebnom okruženju, odvojenom od lekcija za TensorFlow. U ovoj mapi izradite okruženje pomoću `python -m venv .venv` (provjerite `python --version` najprije). Instalirajte pakete za lekciju naredbom za svoj operacijski sustav:

| Operacijski sustav | Naredba za instalaciju |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS ili Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Otvorite bilježnicu u VS Codeu ili postojećoj instalaciji Jupytera i odaberite jezgru ovog `.venv` okruženja. Radni direktorij bilježnice neka bude ova mapa lekcije. U prvoj ćeliji bilježnice pokreće se i `%pip install -r requirements.txt`; nema skrivenih instalacija s neprikvačenim verzijama. Za početno preuzimanje paketa, skupa podataka i modela potreban je pristup internetu. Zadani eksperiment upotrebljava 2.000 rečenica za učenje tijekom 3 epohe te po 500 rečenica za validaciju i testiranje.

U ovoj su lekciji NumPy 2 i PyArrow prikvačeni zajedno jer aktualni paketi PyArrowa zahtijevaju NumPy 2. Nemojte instalirati ovaj skup paketa povrh okruženja Gensim za tečaj, kojemu je potreban NumPy 1.

**EXECUTED-FULL, 2026-12-12:** svih 17 ćelija koda pokrenuto je sa zadanim postavkama u Linux Dockeru na procesoru, uz Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 i PyArrow 26.0.1. Bilježnica se izvodila 630.29 sekundi (oko 10,5 minuta), uz dvije računalne dretve i ograničenje spremnika na četiri procesorske jezgre. Preciznost entiteta na validaciji/odziv/i F1 iznosili su 0.860/0.868/0.864; F1 entiteta na testnom skupu bio je 0.829. Točnost tokena na validaciji iznosila je 97,7 %, naspram 83,6 % kada se uvijek predviđa `O`. Ovo su rezultati jednog pokretanja s unaprijed zadanim sjemenom, a ne zajamčene ocjene ni mjerilo performansi hardvera. Primjer s prilagođenom rečenicom i dalje je pogrešno klasificirao `Eiffel Tower` kao organizaciju.

U korijenu repozitorija pokrenite regresijske testove dekodera naredbom `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** sva četiri testa prošla su u istom okruženju; provjerili su isječak iz ove lekcije i bilježnicu u odnosu na `seqeval`. Za ponavljanje cijele bilježnice s izvedenom kopijom i JSON izvješćem upotrijebite [alat za izvođenje bilježnice](../../../etc/notebook-tests/README.md); ovisnosti za njegovo izvođenje odvojene su od zahtjeva ove lekcije. U izvornom okruženju Windowsa, macOS-a i na GPU-u treniranje je **NOT RUN**: ova je provjera provedena samo na procesoru u Linux Dockeru. Bilježnica za TensorFlow i neobavezne inačice izazova nisu mijenjane ni ponovno pokretane.

**Provjera modela s otvorenim težinama, 2026-12-12.** Model i tokenizer učitavaju se `distilbert/distilbert-base-cased` na reviziji `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, uz težine u safetensors formatu. Na [kartici modela izdavača](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) i [aktualnoj dokumentaciji Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) opisuje se podrška za klasifikaciju tokena. Izdavač ne navodi datume zastarijevanja ni povlačenja, pa datumi životnog ciklusa i dostupnost tijekom šest mjeseci ostaju **UNVERIFIED**. Ovo je lokalna vježba, a ne odobrenje životnog ciklusa za model koji se poslužuje na mreži. Skup podataka također je prikvačen na reviziju `3a0c0677d3177b6122fceed3239dda7a5de6a514`; prije drugih upotreba pregledajte njegovu [karticu skupa podataka i licencu](https://huggingface.co/datasets/tomaarsen/conll2003) .

> **Skup podataka.** `NER-TF.ipynb` upotrebljava Kaggleov [označeni korpus za prepoznavanje imenovanih entiteta](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Datoteka `ner_dataset.csv` nije u ovom repozitoriju: preuzmite je s Kagglea i stavite pokraj bilježnice prije nego što je pokrenete.

## Zaključak

Model NER-a je **model za klasifikaciju tokena**, što znači da se može upotrijebiti za klasifikaciju tokena. To je vrlo čest zadatak u obradi prirodnog jezika koji pomaže prepoznati određene entitete u tekstu, uključujući mjesta, imena, datume i drugo.

## 🚀 Izazov

Riješite zadatak povezan u nastavku i istrenirajte model za prepoznavanje imenovanih entiteta u medicinskim pojmovima, a zatim ga isprobajte na drugom skupu podataka.

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Ponavljanje i samostalno učenje

Pročitajte blog [Izvanredna učinkovitost rekurentnih neuronskih mreža](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) i proučite odjeljak Daljnje čitanje u tom članku kako biste produbili svoje znanje.

## [Zadatak](lab/README.md)

U zadatku za ovu lekciju morat ćete istrenirati model za prepoznavanje medicinskih entiteta. Možete početi treniranjem modela LSTM kako je opisano u ovoj lekciji, a zatim nastaviti s upotrebom transformera BERT. Pročitajte [upute](lab/README.md) za sve pojedinosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->