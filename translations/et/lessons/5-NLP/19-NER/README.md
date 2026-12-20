# Nimeolemite tuvastamine

Seni oleme keskendunud peamiselt ühele NLP-ülesandele – klassifitseerimisele. Närvivõrkudega saab aga lahendada ka muid NLP-ülesandeid. Üks neist on **[nimeolemite tuvastamine](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), mille käigus tuvastatakse tekstis konkreetseid olemeid, näiteks kohti, inimeste nimesid, kuupäeva- ja ajavahemikke, keemilisi valemeid jne.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NER-i kasutamise näide

Oletame, et soovite luua loomuliku keele vestlusroboti, mis sarnaneb hääleassistendiga, näiteks Amazon Alexaga. Nutikad vestlusrobotid töötavad nii, et nad *mõistavad* teksti klassifitseerimise abil, mida kasutaja sisendlausega soovib. Selle klassifitseerimise tulemus on niinimetatud **kavatsus**, mis määrab, mida vestlusrobot peaks tegema.

<img alt="Bot NER" src="../../../../../translated_images/et/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Pildi autor on artikli autor

Kasutaja võib aga fraasis esitada ka mõne parameetri. Näiteks ilma kohta küsides võib ta täpsustada asukoha või kuupäeva. Robot peaks suutma need olemeid ära tunda ja vastavad parameetrikohad täita, enne kui toimingu sooritab. Just siin tulebki mängu NER.

> ✅ Teine näide on [teaduslike meditsiiniartiklite analüüsimine](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Üks peamisi otsitavaid asju on konkreetsed meditsiiniterminid, näiteks haigused ja raviained. Väikese hulga haigusi saab ilmselt leida alamstringiotsinguga, kuid keerukamate olemite, näiteks keemiliste ühendite ja ravimite nimetuste jaoks on vaja keerukamat lähenemist.

## NER tokenite klassifitseerimisena

NER-mudelid on sisuliselt **tokenite klassifitseerimise mudelid**, sest iga sisendtokeni puhul peame otsustama, kas see kuulub olemisse või mitte, ning kui kuulub, siis millisesse olemiklassi.

Vaatleme järgmise artikli pealkirja:

**Tricuspid valve regurgitation** ja **lithium carbonate** **toxicity** vastsündinud imikul.

Siinsed olemid on järgmised:

* Tricuspid valve regurgitation on haigus (`DIS`)
* Lithium carbonate on keemiline aine (`CHEM`)
* Toxicity on samuti haigus (`DIS`)

Pange tähele, et üks olem võib hõlmata mitut tokenit. Nagu siin, peame eristama kaht järjestikust olemit. Seetõttu kasutatakse sageli iga olemi jaoks kahte klassi – üks määrab olemi esimese tokeni (sageli kasutatakse selleks `B-` eesliidet, mis tähistab **b**algust)ja teine olemi jätku (`I-`mida tähistab **i**sisemise tokeni puhul). Samuti kasutame klassi `O` kõigi teiste tokenite tähistamiseks. Sellist tokenite märgendamist nimetatakse **o**teisteks tokeniteks. Sellist märgendamist nimetatakse [BIO-märgendamiseks](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (või IOB-märgendamiseks). Märgendatuna näeks pealkiri välja nii:

Token | Märgend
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

### BIO-märgendite lugemine ja kirjutamine

Eesliide `B-` võimaldab meil eraldada kaks kõrvuti asuvat sama tüüpi olemit, sest uus `B-` märgend alustab alati uut olemit. Vaatame üldotstarbelist näidet, kus esinevad isiku- (`PER`), organisatsiooni- (`ORG`) ja asukoh (`LOC`) aolemid:

Token | Märgend | Kommentaar
------|-----|--------
Angela | B-PER | siit algab uus isikuolemi märgend
Merkel | I-PER | ...ja jätkub
külastas | O | ei kuulu ühegi olemi hulka
the | O |
United | B-ORG | siit algab uus organisatsiooni märgend
Nations | I-ORG | ...ja jätkub
in | O |
New | B-LOC | siit algab uus asukohamärgend
York | I-LOC | ...ja jätkub
. | O |

Märgenditelt tagasi olemite juurde jõudmine on lihtne tsükkel: alusta uut olemit iga `B-X`juures ja pikenda seda iga `I-X` sama tüüpi märgendi korral; sulge olem märgendi `O` (või järgmise olemi alguses). Mudel võib väljastada üksiku märgendi `I-X`: sisemise märgendi, millele ei eelne sama tüüpi olemi algust. Nagu `seqeval`vaikimisi hindamisel, käsitleme seda uue olemi algusena, sealhulgas juhul, kui olemi tüüp muutub:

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

Ülaltoodud tabeli puhul tagastab selle käivitamine `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Kui `["met", "Angela", "Merkel", "."]` märgenditega `O I-PER I-PER O`tagastab dekooder `[("PER", "Angela Merkel")]`. Kuldmärgendite `O B-PER I-PER O`, `seqeval` põhjal on F1 = 1,0: tagastatud olem ja hinnatav olem kattuvad. Kui `I-ORG` järgneb `I-PER`, alustab see isikuolemi jätkamise asemel organisatsiooni olemit.

Eespool kirjeldatud skeemi nimetatakse mõnikord IOB2-ks. Võite kohata ka skeemi *IOB1* (kus `B-` kasutatakse ainult kahe kõrvuti asuva sama tüüpi olemi eristamiseks) ning *BIOES-i* (mis lisab märgendi `E-` olemi **e**lõpu jaoks ja märgendi `S-` olemi **s**ühe tokeniga olemite jaoks). Põhimõtted on samad; veenduge lihtsalt, et kasutate treenimisel ja hindamisel järjekindlalt üht skeemi.

Kuna peame looma tokenite ja klasside vahel üks-ühele vastavuse, saame selle pildi põhjal treenida parempoolset **mitmelt mitmele** närvivõrgu mudelit:

![Pilt, millel on kujutatud levinud rekurrentsete närvivõrkude mustreid.](../../../../../translated_images/et/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Pilt allikast [see blogipostitus](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autorilt [Andrej Karpathy](http://karpathy.github.io/). NER-i tokenite klassifitseerimise mudelid vastavad sellel pildil kõige parempoolsemale võrgustruktuurile.*

## NER-mudelite treenimine

Kuna NER-mudel on sisuliselt tokenite klassifitseerimise mudel, saame selle ülesande jaoks kasutada RNN-e, mida juba tunneme. Sel juhul tagastab rekurrentse võrgu iga plokk märgendi ID. Järgmine [TensorFlow märkmik](NER-TF.ipynb) näitab, kuidas treenida tokenite klassifitseerimiseks LSTM-i.

### Eeltreenitud transformaatori peenhäälestamine

LSTM-id on hea lähtekoht, kuid praktikas peenhäälestatakse enamikus tänapäevastes NER-süsteemides eeltreenitud transformaatorit, näiteks [BERT-i](https://wikipedia.org/wiki/BERT_(language_model)) (vt [eelmisi õppetunde](../18-Transformers/README.md)). Eeltreenitud mudel „teab“ keelest juba palju, nii et piisab suhteliselt väikesest märgendatud andmestikust ja mõõdukast treenimismahust. Toimimisviis on järgmine:

1. Võta eeltreenitud mudel ja lisa selle peale väike klassifitseerimiskiht **iga** tokeni väljundvektori jaoks (teegis [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) on see `AutoModelForTokenClassification`). Väljundklasside arv on `2 * (number of entity types) + 1`: üks klass `B-` ja üks `I-` klass iga olemityybi jaoks, lisaks `O`.
2. Teisenda andmestik BIO-märgenditega sõnadeks ja tokeniseeri see eeltreenitud mudeli tokeniseerijaga (sellest lähemalt järgmises jaotises).
3. Treenimisel kasuta tavalist ristentroopiakadu, mis arvutatakse iga tokeni kohta, ning väikest õppimiskiirust (umbes `2e-5` kuni `5e-5`) mõne epohhi vältel.
4. Hinda mudelit olemite taseme mõõdikutega (vt allpool) eraldatud testandmestikul ja käivita seda enda lausetel.

### Alamsõna tokenid ja siltide joondamine

Praktikas on üks keerukus. Transformermudelid ei tööta tervete sõnadega, vaid **alamsõna tokenitega**: haruldane sõna jagatakse mitmeks osaks ning lausele lisatakse eritokenid, näiteks `[CLS]` ja `[SEP]` . Seetõttu ei vasta tokenite arv enam sõnataseme märgendite arvule! Näiteks tükeldab üldotstarbeline BERT-i tokeniseerija sõna `Tricuspid` osadeks `Tri`, `##cus` ja `##pid` (eesliide tähistab sõna jätku `##` nii et peame otsustama, mida teha sellele sõnale kuuluva ühe märgendiga). `B-DIS` mis sellele sõnale kuulub.

Tokeniseerija aitab siin: see oskab öelda, millisest algsest sõnast iga token pärineb (`word_ids()` Hugging Face tokeniseerijates). Kõige levinum strateegia on järgmine:

* anna sõna märgend **esimesele** alamsõna tokenile;
* anna eriväärtus `-100` kõigile teistele tokenitele (eritokenitele ja jätkuosadele). See on väärtus, mida PyTorchi ristentroopiakadu vaikimisi eirab, mistõttu need positsioonid ei mõjuta treeningukadu ja jäetakse hindamisel vahele.

Token | Sõna | Treenimisel kasutatav märgend
------|------|------------------------
[CLS] | *(eritoken)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(eritoken)* | -100

Teine võimalus on märgendada sõna kõik osad, muutes märgendi `B-DIS` väärtuseks `I-DIS` jätkuosade puhul. Ükskõik kumma variandi valid, loe ennustamise ajal esimese alamsõna märgendit kogu sõna märgendina. Järgmine [näidismärkmik](NER-PyTorch.ipynb) näitab, kuidas seda joondamist praktikas rakendada.

## NER-mudelite hindamine

Kuidas teada, kas NER-mudel on hea? Esimene mõte on mõõta **tokenite täpsust**: ehk õigesti märgendatud tokenite protsenti. Kahjuks on see näitaja väga eksitav, sest enamikus tekstides on valdav enamik tokeneid `O` (populaarses CoNLL-2003 andmestikus on neid üle 80%). „Mudel“, mis väljastab alati `O` saavutaks suure täpsuse, leidmata seejuures ühtegi olemit!

Tegelikult huvitab meid see, kas leidsime terved **olemid**. Olemi **taseme** hindamisel loetakse ennustatud olem õigeks ainult siis, kui nii selle piirid *kui ka* tüüp kattuvad täpselt tegeliku (kuldmärgendiga) olemiga. Seejärel saame loendada järgmist:

* **Õiged positiivsed (TP)**: ennustatud olemid, mis kattuvad täpselt kuldolemiga;
* **Valed positiivsed (FP)**: ennustatud olemid, mis ei kattu ühegi kuldolemiga;
* **Valed negatiivsed (FN)**: kuldolemid, mis jäid mudelil leidmata.

Nende põhjal arvutame **täpsuse** = TP / (TP + FP) (ehk kui palju leitud olemite seas on õigeid), **saagise** = TP / (TP + FN) (ehk kui palju tegelikest olemidest leiti)ning **F1-skoori**, ehk nende harmoonilise keskmise: 2 × * täpsus * saagis / (täpsus + saagis).

Vaatame, kuidas see toimib lühikese lause puhul:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Kuldmärgend | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Ennustus | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Mudel märgendab 9 tokenist õigesti 7 (78% tokenite täpsus). Kuldolemid on `Barack Obama` (PER), `Honolulu` (LOC) ja `Hawaii` (LOC). Mudel leidis `Obama` (PER), `Honolulu` ja `Hawaii`. Ainult kaks viimast kattuvad täpselt, seega TP = 2, FP = 1 (`Obama`, vale piir), FN = 1 (`Barack Obama`), ning täpsus = saagis = F1 = 2/3 ≈ 0,67. Piiri väike eksimus loetakse täielikuks möödalaskmiseks. Seetõttu on olemite taseme skoorid tavaliselt tokenite täpsusest madalamad, kuid palju ausamad.

Seda pole vaja ise rakendada: [`seqeval`](https://github.com/chakki-works/seqeval) teek arvutab BIO-märgendite loendite põhjal olemite tasemel täpsuse, saagise ja F1-skoori nii iga olemityybi kohta kui ka üldiselt:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Kui teil on mitu olemityypi, saate eri viisidel arvutada tüübipõhiste skooride keskmise (*mikro* keskmine liidab kõik olemid kokku; *makro* keskmine annab igale tüübile võrdse kaalu). Kumma valiksite, kui üks haruldane olemityyp on teie rakenduse jaoks eriti oluline?

## ✍️ Näidismärkmikud: NER

Jätkake õppimist järgmistes märkmikes:

* [NER TensorFlow abil](NER-TF.ipynb)
* [Nimeüksuste tuvastamine PyTorchi ja Transformersiga](NER-PyTorch.ipynb) - väikese eeltreenitud transformaatori peenhäälestamine (DistilBERT) CoNLL-2003 alamhulgal

PyTorchi märkmiku jaoks kasutage TensorFlow õppetundidest eraldatud keskkonnas Pythonit 3.11 või 3.12. Looge selles kaustas keskkond käsuga `python -m venv .venv` (kontrollige `python --version` esmalt). Installige õppetunni paketid oma operatsioonisüsteemile vastava käsuga:

| Operatsioonisüsteem | Installimiskäsk |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS või Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Avage märkmik VS Code'is või olemasolevas Jupyteri paigalduses ja valige selle `.venv` keskkonna kernel. Hoidke märkmiku töökataloogina selle õppetunni kausta. Märkmiku esimene lahter käivitab ka `%pip install -r requirements.txt`; peidetud ega versioonipiiranguta installimisi ei ole. Pakettide, andmestiku ja mudeli esmakordseks allalaadimiseks on vaja internetiühendust. Vaikekatse kasutab 2 000 treeninglauset 3 epohhi vältel ning 500 lauset valideerimiseks ja testimiseks.

Selles õppetunnis määratakse NumPy 2 ja PyArrow versioonid koos, sest praegused PyArrow rattad vajavad NumPy 2. Ärge installige seda komplekti kursuse Gensimi keskkonna peale, sest see vajab NumPy 1.

**TÄIELIKULT KÄIVITATUD, 2026-12-12:** Kõik 17 koodilahtrit käivitati Linuxi Dockeris protsessoriga ja vaikesätetega, kasutades Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 ja PyArrow 26.0.1. Märkmiku käivitamine võttis 630,29 sekundit (umbes 10,5 minutit), kahe arvutuslõime ja nelja protsessoriga konteineripiirangu korral. Valideerimise üksuste täpsus/saagis/F1-skoor oli 0,860/0.868/0,864; testimise üksuste F1-skoor oli 0,829. Valideerimise tokenitäpsus oli 97,7%, samas kui alati `O`ennustamise korral oli see 83,6%. Need on ühe seemnega käivituse tulemused, mitte garanteeritud skoorid ega riistvara jõudlustest. Kohandatud lause näites liigitati ekslikult `Eiffel Tower` organisatsiooniks.

Käivitage dekoodri regressioonitestid hoidla juurkataloogist käsuga `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **TÄIELIKULT KÄIVITATUD:** Kõik neli testi läbisid kontrolli samas keskkonnas, kontrollides nii selle õppetunni koodinäidet kui ka märkmikku `seqeval`. Märkmiku uuesti täielikuks käivitamiseks koos käivitatud koopia ja JSON-aruandega kasutage [märkmiku testimisraamistikku](../../../etc/notebook-tests/README.md); selle käivitamiseks vajalikud sõltuvused erinevad selle õppetunni nõuetest. Algupärast Windowsi ja macOS-i keskkonda ega GPU-ga treenimist **EI KÄIVITATUD**: kontroll kasutab ainult Linuxi Dockerit protsessoriga. TensorFlow märkmikku ega valikulisi väljakutse variante ei muudetud ega käivitatud uuesti.

**Avatud kaaludega mudeli kontroll, 2026-12-12.** Mudel ja tokeniseerija laaditakse mõlemad `distilbert/distilbert-base-cased` versioonilt `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, kasutades safetensors-kaale. Mudeli avaldaja [fikseeritud versiooniga mudelikaart](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) ja [praegune Transformersi dokumentatsioon](https://huggingface.co/docs/transformers/model_doc/distilbert) kirjeldavad tokenite klassifitseerimise tuge. Avaldaja ei esita kasutuselt kõrvaldamise ega toe lõppemise kuupäevi, seega pole elutsükli kuupäevad ega kuue kuu pärast kättesaadavus **KINNITATUD**. See on kohalik harjutus, mitte heakskiit majutatud mudeli elutsükli kohta. Andmestiku versioon on samuti fikseeritud `3a0c0677d3177b6122fceed3239dda7a5de6a514`; vaadake üle selle [andmestiku kaart ja litsents](https://huggingface.co/datasets/tomaarsen/conll2003) enne muud kasutust.

> **Andmestik.** `NER-TF.ipynb` treenib Kaggle'i [märgendatud nimeüksuste tuvastamise korpuse peal](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Fail `ner_dataset.csv` ei asu selles hoidlas: laadige see Kaggle'ist alla ja asetage enne käivitamist märkmiku kõrvale.

## Kokkuvõte

NER-mudel on **tokenite klassifitseerimise mudel**, ehk seda saab kasutada tokenite klassifitseerimiseks. See on NLP-s väga levinud ülesanne, mis aitab tekstist tuvastada konkreetseid üksusi, näiteks kohti, nimesid, kuupäevi ja muud.

## 🚀 Väljakutse

Täitke alloleval lingil olev ülesanne, et treenida meditsiiniliste terminite nimeüksuste tuvastamise mudel, ja proovige seda seejärel mõne teise andmestikuga.

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Kordamine ja iseseisev õppimine

Lugege läbi blogipostitus [Recurrent Neural Networks'i põhjendamatu tõhusus](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ja tutvuge teadmiste süvendamiseks selle artikli jaotisega „Lisalugemist“.

## [Ülesanne](lab/README.md)

Selle õppetunni ülesandes tuleb teil treenida meditsiiniliste üksuste tuvastamise mudel. Alustuseks võite treenida selles õppetunnis kirjeldatud LSTM-mudeli ning seejärel jätkata BERT-transformeriga. Lugege [juhiseid](lab/README.md) kõigi üksikasjade saamiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->