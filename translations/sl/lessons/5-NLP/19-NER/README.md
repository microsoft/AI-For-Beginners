# Prepoznavanje imenovanih entitet

Do zdaj smo se večinoma osredotočali na eno nalogo NLP – klasifikacijo. Obstajajo pa tudi druge naloge NLP, ki jih je mogoče opraviti z nevronskimi mrežami. Ena od teh nalog je **[Prepoznavanje imenovanih entitet](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), ki se ukvarja s prepoznavanjem določenih entitet v besedilu, kot so kraji, imena oseb, časovni intervali, kemijske formule in podobno.

## [Kviz pred predavanjem](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Primer uporabe NER

Predstavljajte si, da želite razviti klepetalnega robota za naravni jezik, podobnega glasovnemu pomočniku, kot je Amazon Alexa. Način delovanja inteligentnih klepetalnih robotov je, da *razumejo* kaj želi uporabnik, tako da vhodni stavek klasificirajo kot besedilo. Rezultat te klasifikacije je tako imenovani **namen**, ki določa, kaj naj klepetalni robot naredi.

<img alt="Bot NER" src="../../../../../translated_images/sl/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Slika avtorja

Uporabnik pa lahko kot del fraze navede tudi nekatere parametre. Ko na primer vpraša za vreme, lahko določi kraj ali datum. Robot mora biti sposoben razumeti te entitete in ustrezno zapolniti parametre, preden izvede dejanje. Prav pri tem pride v poštev NER.

> ✅ Drug primer bi bila [analiza znanstvenih medicinskih člankov](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Ena glavnih stvari, ki jih moramo iskati, so določeni medicinski izrazi, kot so bolezni in zdravilne učinkovine. Majhno število bolezni bi verjetno lahko izluščili z iskanjem podnizov, za kompleksnejše entitete, kot so kemične spojine in imena zdravil, pa je potreben zahtevnejši pristop.

## NER kot klasifikacija žetonov

Modeli NER so v bistvu **modeli za klasifikacijo žetonov**, saj se moramo pri vsakem vhodnem žetonu odločiti, ali pripada entiteti ali ne, in če ji pripada, kateremu razredu entitet pripada.

Oglejmo si naslednji naslov članka:

**Regurgitacija trikuspidalne zaklopke** in **litijev karbonat** **toksičnost** pri novorojenčku.

Entitete so:

* Regurgitacija trikuspidalne zaklopke je bolezen (`DIS`)
* Litijev karbonat je kemična snov (`CHEM`)
* Toksičnost je prav tako bolezen (`DIS`)

Upoštevajte, da lahko entiteta obsega več žetonov. Kot v tem primeru moramo razlikovati tudi med dvema zaporednima entitetama. Zato je običajno, da za vsako entiteto uporabimo dva razreda – enega za prvi žeton entitete (pogosto se uporablja `B-` predpona, na primer **z**ačetek), drugega pa za nadaljevanje entitete (`I-`, za **n**otranji žeton). Uporabimo tudi `O` kot razred za predstavitev vseh **d**rugih žetonov. Takšno označevanje žetonov se imenuje [označevanje BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (oziroma IOB). Ko naslov označimo, je videti takole:

Žeton | Oznaka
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

### Branje in pisanje oznak BIO

Predpona `B-` nam omogoča, da ločimo dve sosednji entiteti iste vrste, saj se z novo `B-` oznako vedno začne nova entiteta. Oglejmo si primer splošne rabe z entitetami oseb (`PER`), organizacij (`ORG`) in krajev (`LOC`) :

Žeton | Oznaka | Opomba
------|-----|--------
Angela | B-PER | tu se začne nova entiteta osebe
Merkel | I-PER | ... in se nadaljuje
visited | O | ni del nobene entitete
the | O |
United | B-ORG | tu se začne nova entiteta organizacije
Nations | I-ORG | ... in se nadaljuje
in | O |
New | B-LOC | tu se začne nova krajevna entiteta
York | I-LOC | ... in se nadaljuje
. | O |

Pretvorba oznak nazaj v entitete je preprosta zanka: začnite novo entiteto pri vsaki oznaki `B-X`, razširite jo pri vsaki oznaki `I-X` iste vrste in jo zaključite pri oznaki `O` (ali ob naslednji entiteti). Model lahko ustvari osirotelo oznako `I-X`: notranjo oznako brez predhodne entitete te vrste. Tako kot pri privzetem vrednotenju v `seqeval`obravnavamo to kot začetek nove entitete, tudi kadar se vrsta entitete spremeni:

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

Klic te funkcije za zgornjo tabelo vrne `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Pri `["met", "Angela", "Merkel", "."]` z oznakami `O I-PER I-PER O`dekoder vrne `[("PER", "Angela Merkel")]`. V primerjavi z zlatimi oznakami `O B-PER I-PER O`, `seqeval` dobimo F1 = 1.0: vrnjena entiteta in ocenjena entiteta se ujemata. Če `I-ORG` sledi `I-PER`, se začne entiteta organizacije, namesto da bi se nadaljevala entiteta osebe.

Zgoraj opisani način se včasih imenuje IOB2. Lahko naletite tudi na *IOB1* (pri katerem `B-` uporabimo samo za ločevanje dveh sosednjih entitet iste vrste) ter na *BIOES* (ki doda oznako `E-` za **k**onec entitete in oznako `S-` za **e**nožetonske entitete). Zamisli so enake; pazite le, da za učenje in vrednotenje dosledno uporabljate isti način označevanja.

Ker moramo vzpostaviti preslikavo ena proti ena med žetoni in razredi, lahko na podlagi te slike učimo desni **mnoge proti mnogim** model nevronske mreže:

![Slika, ki prikazuje pogoste vzorce ponavljajočih se nevronskih mrež.](../../../../../translated_images/sl/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Slika iz [tega zapisa na blogu](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) avtorja [Andreja Karpathyja](http://karpathy.github.io/). Modeli za klasifikacijo žetonov NER ustrezajo skrajno desni arhitekturi nevronske mreže na tej sliki.*

## Učenje modelov NER

Ker je model NER v bistvu model za klasifikacijo žetonov, lahko pri tej nalogi uporabimo že znane RNN. V tem primeru vsak blok ponavljajoče se mreže vrne ID oznake. V [zvezku TensorFlow](NER-TF.ipynb) je prikazano, kako učiti LSTM za klasifikacijo žetonov.

### Natančno prilagajanje vnaprej naučenega transformatorja

LSTM so dobro izhodišče, v praksi pa večina sodobnih sistemov NER natančno prilagodi vnaprej naučen transformator, kot je [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (glejte [prejšnje lekcije](../18-Transformers/README.md)). Vnaprej naučen model o jeziku že veliko »ve«, zato zadostujeta razmeroma majhen označen nabor podatkov in zmerno število učnih korakov. Postopek je naslednji:

1. Vzemite vnaprej naučen model in na vrh dodajte majhen klasifikacijski sloj za **vsak** izhodni vektor žetona (v knjižnici [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) je to `AutoModelForTokenClassification`). Število izhodnih razredov je `2 * (number of entity types) + 1`: en `B-` in po en `I-` razred za vsako vrsto entitete ter `O`.
2. Pretvorite nabor podatkov v besede z oznakami BIO in jih tokenizirajte s tokenizatorjem vnaprej naučenega modela (več o tem v naslednjem razdelku).
3. Učite z običajno funkcijo izgube navzkrižne entropije, izračunano za vsak žeton, pri čemer uporabite majhno stopnjo učenja (okoli `2e-5` do `5e-5`) nekaj epoh.
4. Ocenite model z metrikami na ravni entitet (glejte spodaj) na zadržanem naboru in ga preizkusite na lastnih stavkih.

### Podbesedni žetoni in poravnava oznak

V praksi nastane ena težava. Modeli transformatorjev ne obdelujejo celih besed, temveč **podbesedne žetone**: redka beseda se razdeli na več delov, stavku pa se dodajo posebni žetoni, kot sta `[CLS]` in `[SEP]` . Zato se število žetonov ne ujema več s številom oznak na ravni besed! Splošni tokenizator BERT na primer besedo `Tricuspid` razdeli na `Tri`, `##cus` in `##pid` (predpona označuje nadaljevanje besede `##` , zato se moramo odločiti, kaj narediti z eno samo oznako)ki pripada tej besedi. `B-DIS` Pri tem nam pomaga tokenizator: pove nam lahko, iz katere izvorne besede izhaja posamezen žeton

V tokenizatorjih Hugging Face (`word_ids()` je najpogostejša strategija:)dodeliti oznako besede

* prvemu **podbesednemu žetonu;** vsem drugim žetonom dodeliti posebno vrednost
* drugim žetonom `-100` posebnim žetonom in nadaljevalnim delom (. To je vrednost, ki jo funkcija izgube navzkrižne entropije v PyTorchu privzeto prezre, zato ti položaji ne prispevajo k učni izgubi in so med vrednotenjem izpuščeni.)Žeton

Beseda | Oznaka za učenje | poseben
------|------|------------------------
[CLS] | *(Tri)* | -100
Tricuspid | B-DIS | cus
##Tricuspid | pid | -100
##Tricuspid | valve | -100
valve | I-DIS | poseben
[SEP] | *(Druga možnost je označiti vse dele besede, pri čemer oznako)* | -100

spremenimo v `B-DIS` za nadaljevalne dele. Ne glede na izbrano možnost pri napovedovanju oznako prvega podbesednega žetona uporabimo kot oznako celotne besede. V `I-DIS` primeru zvezka [je prikazano, kako to poravnavo praktično izvedemo.](NER-PyTorch.ipynb) Vrednotenje modelov NER

## Kako vemo, ali je model NER dober? Najprej lahko izmerimo

natančnost žetonov **: odstotek žetonov s pravilno oznako. Žal je ta številka zelo zavajajoča, saj je v večini besedil velika večina žetonov**: v priljubljenem naboru podatkov CoNLL-2003 jih je več kot 80 % `O` (. »Model«, ki vedno vrne oznako)bi dosegel visoko natančnost, ne da bi našel eno samo entiteto `O` V resnici nas zanima, ali smo našli cele!

entitete **Pri**. vrednotenju na ravni entitet **se napovedana entiteta šteje za pravilno le, če se njeni meji** in *vrsta natančno ujemajo z resnično* zlato (entiteto. Nato lahko preštejemo:) Prave pozitivne primere

* **TP (: napovedane entitete, ki se natančno ujemajo z zlato entiteto;)**: Lažne pozitivne primere
* **FP (: napovedane entitete, ki se ne ujemajo z nobeno zlato entiteto;)**: Lažne negativne primere
* **FN (: zlate entitete, ki jih je model spregledal.)**: Na podlagi tega izračunamo

natančnost **= TP** TP + FP / (koliko najdenih entitet je pravilnih) (priklic), **= TP** TP + FN / (koliko resničnih entitet smo našli) (, in)F1 **, ki je njuno harmonično povprečje: 2**, natančnost * priklic * natančnost + priklic / (Oglejmo si, kako to deluje na kratkem stavku:).

Žeton

Barack | Obama | was | born | in | Honolulu | Hawaii | , | Zlato | .
------|--------|-------|-----|------|----|----------|---|--------|---
B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O | Napovedano
O | B-PER | O | O | O | B-LOC | O | B-LOC | O | Model pravilno označi 7 od 9 žetonov

78-odstotno natančnost žetonov (. Zlate entitete so)PER `Barack Obama` (LOC), `Honolulu` (in) LOC `Hawaii` (. Model je našel)PER `Obama` (in), `Honolulu` . Natančno se ujemata samo zadnji dve, zato je TP = 2, FP = 1 `Hawaii`, napačna meja (`Obama`, FN = 1), natančnost = priklic = F1 = 2 (`Barack Obama`)3 ≈ 0,67. Že majhna napaka pri meji se šteje kot popoln zgrešen zadetek, zato so rezultati na ravni entitet običajno nižji od natančnosti žetonov – in precej bolj pošteni./Tega vam ni treba implementirati sami: knjižnica

izračuna natančnost, priklic in F1 na ravni entitet iz seznamov oznak BIO, tako za posamezno vrsto entitete kot skupaj: [`seqeval`](https://github.com/chakki-works/seqeval) ✅ Če imate več vrst entitet, lahko povprečite rezultate za posamezne vrste na različne načine

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> mikro (*povprečje združi vse entitete;* makro *povprečje vsem vrstam dodeli enako težo* . Katero bi izbrali, če je ena redka vrsta entitete za vašo aplikacijo posebej pomembna?)✍️ Primeri zvezkov: NER

## Nadaljujte z učenjem v naslednjih zvezkih:

NER s TensorFlow

* [NER s TensorFlow](NER-TF.ipynb)
* [Prepoznavanje poimenovanih entitet s PyTorchom in Transformers](NER-PyTorch.ipynb) – prilagajanje manjšega vnaprej naučenega transformatorja (DistilBERT) na podmnožici CoNLL-2003

Za zvezek PyTorch uporabite Python 3.11 ali 3.12 v ločenem okolju od lekcij TensorFlow. V tej mapi ustvarite okolje z ukazom `python -m venv .venv` (preverite `python --version` najprej). Namestite pakete za lekcijo z ukazom za svoj operacijski sistem:

| Operacijski sistem | Ukaz za namestitev |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS ali Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Odprite zvezek v VS Code ali obstoječi namestitvi Jupyter ter izberite jedro tega `.venv` okolja. Delovni imenik zvezka naj ostane v mapi te lekcije. Prva celica zvezka zažene tudi `%pip install -r requirements.txt`; namestitve niso skrite in nimajo nepripetih različic. Za začetni prenos paketov, nabora podatkov in modela potrebujete dostop do interneta. Privzeti poskus uporablja 2.000 učnih stavkov za 3 epohe ter po 500 stavkov za validacijo in testiranje.

Ta lekcija hkrati pripne NumPy 2 in PyArrow, ker trenutni paketi PyArrow potrebujejo NumPy 2. Tega sklada ne nameščajte v okolje Gensim za tečaj, ki potrebuje NumPy 1.

**EXECUTED-FULL, 2026-12-12:** Vseh 17 celic s kodo se je zagnalo s privzetimi nastavitvami v Linux Dockerju na procesorju, s Pythonom 3.12.16, PyTorchom 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 in PyArrow 26.0.1. Zvezek se je izvajal 630,29 sekunde (približno 10,5 minute), z dvema računskima nitma in omejitvijo vsebnika na štiri procesorje. Natančnost entitet pri validaciji/priklic/F1 je znašal 0,860/0.868/0,864; F1 entitet pri testiranju je znašal 0,829. Natančnost žetonov pri validaciji je bila 97,7 %, v primerjavi z 83,6 % pri vedno napovedanem `O`. To so rezultati enega zagona z določeno vrednostjo semena, ne pa zagotovljeni rezultati ali primerjalno merilo strojne opreme. Primer s stavkom po meri je še vedno napačno razvrstil `Eiffel Tower` kot organizacijo.

V korenu repozitorija zaženite regresijske teste dekoderja z ukazom `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** Vsi štirje testi so bili uspešni v istem okolju; preverili so tako izsek te lekcije kot tudi zvezek glede na `seqeval`. Za ponovni zagon celotnega zvezka z izvedeno kopijo in poročilom JSON uporabite [orodje za zagon zvezka](../../../etc/notebook-tests/README.md); njegove odvisnosti za izvajanje so ločene od zahtev za to lekcijo. Izvajanje na izvirnih sistemih Windows in macOS ter učenje na grafičnem procesorju **NOT RUN**: to preverjanje je bilo izvedeno samo v Linux Dockerju na procesorju. Zvezek TensorFlow in izbirne različice izziva niso bili spremenjeni ali ponovno zagnani.

**Preverjanje modela z odprtimi utežmi, 2026-12-12.** Model in tokenizer se oba uspešno naložita `distilbert/distilbert-base-cased` pri reviziji `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, z utežmi safetensors. Objaviteljeva [pripeta kartica modela](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) in [trenutna dokumentacija za Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) opisujeta podporo za razvrščanje žetonov. Objavitelj ni navedel datumov opustitve ali umika, zato datumi življenjskega cikla in razpoložljivost v naslednjih šestih mesecih niso **PREVERJENI**. To je lokalna vaja, ne odobritev življenjskega cikla gostovanega modela. Tudi nabor podatkov je pripet na revizijo `3a0c0677d3177b6122fceed3239dda7a5de6a514`; pred drugo uporabo preglejte njegovo [kartico nabora podatkov in licenco](https://huggingface.co/datasets/tomaarsen/conll2003) .

> **Nabor podatkov.** `NER-TF.ipynb` se uči na Kagglovem [označenem korpusu za prepoznavanje poimenovanih entitet](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Datoteke `ner_dataset.csv` ni v tem repozitoriju: prenesite jo s Kaggle in jo pred zagonom postavite poleg zvezka.

## Zaključek

Model NER je **model za razvrščanje žetonov**, kar pomeni, da ga je mogoče uporabiti za razvrščanje žetonov. To je zelo pogosto opravilo pri obdelavi naravnega jezika, ki pomaga prepoznati določene entitete v besedilu, vključno s kraji, imeni, datumi in drugim.

## 🚀 Izziv

Izvedite spodnjo nalogo: naučite model za prepoznavanje poimenovanih entitet za medicinske izraze, nato pa ga preizkusite na drugem naboru podatkov.

## [Kviz po predavanju](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Pregled in samostojno učenje

Preberite objavo v spletnem dnevniku [Presenetljiva učinkovitost rekurentnih nevronskih mrež](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) in sledite razdelku »Dodatno branje« v članku, da poglobite svoje znanje.

## [Naloga](lab/README.md)

V nalogi za to lekcijo boste morali naučiti model za prepoznavanje medicinskih entitet. Začnete lahko z učenjem modela LSTM, kot je opisano v tej lekciji, nato pa nadaljujete z uporabo transformatorja BERT. Preberite [navodila](lab/README.md) za vse podrobnosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->