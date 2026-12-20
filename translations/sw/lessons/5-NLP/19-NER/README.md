# Utambuzi wa Huluki Zilizotajwa

Hadi sasa, tumekuwa tukijikita zaidi kwenye jukumu moja la NLP—uainishaji. Hata hivyo, kuna majukumu mengine ya NLP yanayoweza kutekelezwa kwa mitandao ya neva. Mojawapo ya majukumu hayo ni **[Utambuzi wa Huluki Zilizotajwa](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), unaohusu kutambua huluki mahususi ndani ya maandishi, kama vile maeneo, majina ya watu, vipindi vya tarehe na saa, fomula za kemikali na kadhalika.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Mfano wa Kutumia NER

Tuseme unataka kutengeneza roboti ya mazungumzo ya lugha asilia, inayofanana na msaidizi wa sauti kama Amazon Alexa. Jinsi roboti mahiri za mazungumzo zinavyofanya kazi ni *kuelewa* anavyotaka mtumiaji kwa kuainisha maandishi katika sentensi ya ingizo. Matokeo ya uainishaji huu huitwa **nia**, inayoamua kile ambacho roboti ya mazungumzo inapaswa kufanya.

<img alt="Bot NER" src="../../../../../translated_images/sw/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Picha na mwandishi

Hata hivyo, mtumiaji anaweza kutoa baadhi ya vigezo kama sehemu ya kauli. Kwa mfano, anapouliza kuhusu hali ya hewa, anaweza kutaja eneo au tarehe. Roboti inapaswa kuweza kuelewa huluki hizo na kujaza nafasi za vigezo ipasavyo kabla ya kutekeleza kitendo. Hapa ndipo NER hutumika.

> ✅ Mfano mwingine ni [kuchanganua makala za kisayansi za tiba](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Miongoni mwa mambo makuu tunayohitaji kutafuta ni istilahi mahususi za tiba, kama vile magonjwa na dutu za kimatibabu. Huenda magonjwa machache yakatolewa kwa kutumia utafutaji wa sehemu ya neno, lakini huluki changamano zaidi, kama vile misombo ya kemikali na majina ya dawa, huhitaji mbinu changamano zaidi.

## NER kama Uainishaji wa Tokeni

Miundo ya NER kimsingi ni **miundo ya uainishaji wa tokeni**, kwa sababu kwa kila tokeni ya ingizo tunahitaji kuamua ikiwa ni ya huluki au la, na ikiwa ni ya huluki, ni ya aina gani ya huluki.

Fikiria kichwa cha makala kifuatacho:

**Kurudi kwa damu kupitia vali ya trikuspid** na **lithiamu kabonati** **sumu** kwa mtoto mchanga.

Huluki zilizopo hapa ni:

* Kurudi kwa damu kupitia vali ya trikuspid ni ugonjwa (`DIS`)
* Lithiamu kabonati ni dutu ya kemikali (`CHEM`)
* Sumu pia ni ugonjwa (`DIS`)

Kumbuka kwamba huluki moja inaweza kuenea katika tokeni kadhaa. Na, kama ilivyo katika hali hii, tunahitaji kutofautisha huluki mbili zinazofuatana. Kwa hiyo, ni kawaida kutumia aina mbili kwa kila huluki—moja inayoonyesha tokeni ya kwanza ya huluki (mara nyingi kiambishi `B-` hutumika kuonyesha, kwa **b**eginnings (mwanzo)), na nyingine inayoonyesha mwendelezo wa huluki (`I-`, kwa **i**nner token (tokeni ya ndani)). Pia tunatumia `O` kama aina inayowakilisha tokeni nyingine zote **o**ther tokens. Uwekaji tagi wa tokeni wa aina hii huitwa [uwekaji tagi wa BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (au IOB). Zikiwekewa tagi, kichwa chetu kitaonekana hivi:

Tokeni | Tagi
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

### Kusoma na kuandika tagi za BIO

Kiambishi `B-` ndicho kinachotuwezesha kutenganisha huluki mbili za aina moja zilizo karibu, kwa sababu tagi mpya `B-` huanza huluki mpya kila mara. Hebu tuangalie mfano wa jumla wenye huluki za mtu (`PER`), shirika (`ORG`) na eneo (`LOC`) :

Tokeni | Tagi | Maoni
------|-----|--------
Angela | B-PER | huluki mpya ya mtu inaanzia hapa
Merkel | I-PER | ...na inaendelea
visited | O | si sehemu ya huluki yoyote
the | O |
United | B-ORG | shirika jipya linaanzia hapa
Nations | I-ORG | ...na inaendelea
in | O |
New | B-LOC | eneo jipya linaanzia hapa
York | I-LOC | ...na inaendelea
. | O |

Kubadilisha tagi zirudi kuwa huluki ni mzunguko rahisi: anzisha huluki mpya kwa kila `B-X`, iendeleze kwa kila `I-X` ya aina hiyo hiyo, na ifunge kwa `O` (au kwenye huluki inayofuata). Muundo unaweza kutoa tagi iliyotelekezwa `I-X`: tagi ya ndani isiyo na huluki ya aina hiyo iliyotangulia. Kama ilivyo kwa tathmini chaguomsingi ya `seqeval`, tunaichukulia kama mwanzo wa huluki mpya, hata aina ya huluki inapobadilika:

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

Kuiita kwenye jedwali lililo hapo juu hurejesha `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Kwa `["met", "Angela", "Merkel", "."]` zenye tagi `O I-PER I-PER O`, dekoda hurejesha `[("PER", "Angela Merkel")]`. Ikilinganishwa na tagi sahihi `O B-PER I-PER O`, `seqeval` hutoa F1 = 1.0: huluki iliyorejeshwa na huluki iliyopimwa zinaafikiana. Ikiwa `I-ORG` inafuata `I-PER`, huanzisha shirika badala ya kuendeleza mtu.

Mpangilio ulioelezwa hapo juu wakati mwingine huitwa IOB2. Unaweza pia kukutana na *IOB1* (ambapo `B-` hutumika tu kutenganisha huluki mbili za aina moja zilizo karibu) na *BIOES* (ambayo huongeza `E-` kwa ajili ya **e**nd (mwisho) wa huluki na `S-` kwa ajili ya **s**ingle-token entities (huluki za tokeni moja)). Mawazo ni yaleyale; hakikisha tu kuwa unatumia mpangilio mmoja kwa uthabiti wakati wa mafunzo na tathmini.

Kwa kuwa tunahitaji kujenga ulinganifu wa moja kwa moja kati ya tokeni na aina, tunaweza kufunza mtandao wa neva wa **mengi-kwa-mengi** wa kulia kutoka kwenye picha hii:

![Picha inayoonyesha miundo ya kawaida ya mtandao wa neva unaojirudia.](../../../../../translated_images/sw/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Picha kutoka [makala hii ya blogu](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) iliyoandikwa na [Andrej Karpathy](http://karpathy.github.io/). Miundo ya uainishaji wa tokeni ya NER inalingana na usanifu wa mtandao ulio upande wa kulia kabisa kwenye picha hii.*

## Kufunza miundo ya NER

Kwa kuwa muundo wa NER kimsingi ni muundo wa uainishaji wa tokeni, tunaweza kutumia RNN ambazo tayari tunazifahamu kwa jukumu hili. Katika hali hii, kila kizuizi cha mtandao unaojirudia hurejesha kitambulisho cha tagi. Daftari la [TensorFlow](NER-TF.ipynb) linaonyesha jinsi ya kufunza LSTM kwa uainishaji wa tokeni.

### Kurekebisha vizuri transfoma iliyofunzwa awali

LSTM ni mwanzo mzuri, lakini kwa vitendo mifumo mingi ya kisasa ya NER hurekebisha vizuri transfoma iliyofunzwa awali kama vile [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (tazama [masomo yaliyotangulia](../18-Transformers/README.md)). Muundo uliofunzwa awali tayari “unajua” mengi kuhusu lugha, kwa hiyo seti ndogo kiasi ya data iliyowekewa lebo na kiasi cha wastani cha mafunzo vinatosha. Utaratibu ni huu:

1. Chukua muundo uliofunzwa awali na uweke safu ndogo ya uainishaji juu ya **kila** vekta ya matokeo ya tokeni (katika [maktaba ya Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) hii ni `AutoModelForTokenClassification`). Idadi ya aina za matokeo ni `2 * (number of entity types) + 1`: aina ya `B-` na aina ya `I-` kwa kila aina ya huluki, pamoja na `O`.
2. Badilisha seti yako ya data iwe maneno yenye tagi za BIO na uyagawanye kuwa tokeni kwa kutumia kitenganishi cha tokeni cha muundo uliofunzwa awali (zaidi kuhusu hili katika sehemu inayofuata).
3. Funza kwa kutumia hasara ya kawaida ya cross-entropy inayokokotolewa kwa kila tokeni, huku ukitumia kiwango kidogo cha ujifunzaji (karibu `2e-5` hadi `5e-5`) kwa enzi chache.
4. Tathmini muundo kwa kutumia vipimo vya kiwango cha huluki (tazama hapa chini) kwenye seti iliyotengwa, kisha utumie muundo huo kwenye sentensi zako mwenyewe.

### Tokeni za sehemu ndogo na ulinganifu wa lebo

Kuna changamoto moja ya kiutendaji. Miundo ya transfoma haifanyi kazi na maneno mazima, bali hutumia **tokeni za sehemu za maneno**: neno lisilo la kawaida hugawanywa katika vipande kadhaa, na tokeni maalum kama vile `[CLS]` na `[SEP]` huongezwa kwenye sentensi. Kwa hiyo, idadi ya tokeni hailingani tena na idadi ya tagi za kiwango cha neno! Kwa mfano, kitenganishi cha tokeni cha BERT cha matumizi ya jumla hugawanya neno `Tricuspid` kuwa `Tri`, `##cus` na `##pid` (kiambishi `##` huashiria mwendelezo wa neno), kwa hiyo tunapaswa kuamua cha kufanya na tagi moja `B-DIS` inayohusiana na neno hilo.

Kitenganishi cha tokeni hutusaidia katika hili: kinaweza kutuambia kila tokeni ilitoka katika neno gani la awali (`word_ids()` katika Hugging Face tokenizers). Mkakati unaotumika sana ni:

* kupa tokeni **ya kwanza** ya sehemu ndogo ya neno lebo ya neno hilo;
* kupa thamani maalum `-100` tokeni nyingine zote (tokeni maalum na vipande vya mwendelezo). Hii ndiyo thamani ambayo hasara ya cross-entropy ya PyTorch hupuuza kwa chaguomsingi, kwa hiyo nafasi hizi hazichangii kwenye hasara ya mafunzo na hurukwa wakati wa tathmini.

Tokeni | Neno | Lebo inayotumika kufunza
------|------|------------------------
[CLS] | *(maalum)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(maalum)* | -100

Chaguo jingine ni kuweka lebo kwenye vipande vyote vya neno, na kubadilisha `B-DIS` kuwa `I-DIS` kwa vipande vya mwendelezo. Chaguo lolote utakalochagua, wakati wa utabiri unasoma tagi ya sehemu ndogo ya kwanza ya neno kama tagi ya neno zima. Daftari la [mfano](NER-PyTorch.ipynb) linaonyesha jinsi ya kutekeleza ulinganifu huu kwa vitendo.

## Kutathmini miundo ya NER

Tutajuaje kama muundo wa NER ni mzuri? Wazo la kwanza ni kupima **usahihi wa tokeni**: asilimia ya tokeni zilizo na tagi sahihi. Kwa bahati mbaya, nambari hii inapotosha sana, kwa sababu katika maandishi mengi tokeni nyingi sana ni `O` (katika seti maarufu ya data ya CoNLL-2003, ni zaidi ya 80%). “Muundo” ambao kila mara hutoa `O` ungepata usahihi wa juu bila kutambua huluki hata moja!

Jambo tunalojali hasa ni kama tulipata **huluki nzima**. Katika **tathmini ya kiwango cha huluki** , huluki iliyotabiriwa huhesabiwa kuwa sahihi ikiwa tu mipaka yake yote miwili *na* aina yake vinalingana kabisa na huluki (sahihi) . Kisha tunaweza kuhesabu:

* **Chanya za kweli (TP)**: huluki zilizotabiriwa zinazolingana kabisa na huluki sahihi;
* **Chanya za uongo (FP)**: huluki zilizotabiriwa ambazo hazilingani na huluki yoyote sahihi;
* **Hasi za uongo (FN)**: huluki sahihi ambazo muundo haukuzipata.

Kutokana na hivi tunakokotoa **usahihi** = TP / (TP + FP) (ni huluki ngapi zilizopatikana ambazo ni sahihi), **ukumbukaji** = TP / (TP + FN) (ni huluki ngapi za kweli zilizopatikana), na **F1**, ambayo ni wastani wao wa kiharmoniki: 2 * usahihi * ukumbukaji / (usahihi + ukumbukaji).

Hebu tuone jinsi hii inavyofanya kazi kwenye sentensi fupi:

Tokeni | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Sahihi | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Iliyotabiriwa | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Muundo umepata tokeni 7 kati ya 9 kwa usahihi (usahihi wa tokeni wa 78%). Huluki sahihi ni `Barack Obama` (PER), `Honolulu` (LOC) na `Hawaii` (LOC). Muundo umepata `Obama` (PER), `Honolulu` na `Hawaii`. Ni zile mbili za mwisho tu zinazolingana kikamilifu, kwa hiyo TP = 2, FP = 1 (`Obama`, mpaka usio sahihi), FN = 1 (`Barack Obama`), na usahihi = ukumbukaji = F1 = 2/3 ≈ 0.67. Kukosea mpaka kwa kiasi kidogo huhesabiwa kama kukosa kabisa, ndiyo maana alama za kiwango cha huluki kwa kawaida huwa chini kuliko usahihi wa tokeni—na ni za kuaminika zaidi.

Huhitaji kutekeleza hili mwenyewe: maktaba ya [`seqeval`](https://github.com/chakki-works/seqeval) hukokotoa usahihi, ukumbukaji na F1 za kiwango cha huluki kutoka kwenye orodha za tagi za BIO, kwa kila aina ya huluki na kwa ujumla:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Ikiwa una aina kadhaa za huluki, unaweza kukokotoa wastani wa alama za kila aina kwa njia tofauti (*micro* wastani huhesabu huluki zote pamoja; *macro* wastani huipa kila aina uzito sawa). Ni ipi ungechagua ikiwa aina moja ya huluki adimu ni muhimu hasa kwa programu yako?

## ✍️ Daftari za Mifano: NER

Endelea kujifunza katika daftari zifuatazo:

* [NER kwa kutumia TensorFlow](NER-TF.ipynb)
* [NER kwa kutumia PyTorch na Transformers](NER-PyTorch.ipynb) - kurekebisha modeli ndogo ya transformer iliyofunzwa awali (DistilBERT) kwenye sehemu ndogo ya CoNLL-2003

Kwa daftari la PyTorch, tumia Python 3.11 au 3.12 katika mazingira tofauti na masomo ya TensorFlow. Kutoka kwenye folda hii, unda mazingira kwa kutumia `python -m venv .venv` (kagua `python --version` kwanza). Sakinisha vifurushi vya somo kwa kutumia amri ya mfumo wako wa uendeshaji:

| Mfumo wa uendeshaji | Amri ya kusakinisha |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS au Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Fungua daftari katika VS Code au usakinishaji wako uliopo wa Jupyter, kisha uchague kernel ya `.venv` mazingira haya. Weka saraka ya kufanya kazi ya daftari ndani ya folda hii ya somo. Seli ya kwanza ya daftari pia huendesha `%pip install -r requirements.txt`; hakuna usakinishaji uliofichwa au ambao matoleo yake hayajabainishwa. Ufikiaji wa intaneti unahitajika ili kupakua vifurushi, seti ya data na modeli mara ya kwanza. Jaribio chaguomsingi hutumia sentensi 2,000 za mafunzo kwa vipindi 3 vya mafunzo na sentensi 500 kila moja kwa uthibitishaji na majaribio.

Somo hili hubainisha NumPy 2 na PyArrow kwa pamoja kwa sababu vifurushi vya sasa vya PyArrow vinahitaji NumPy 2. Usisakinishe mkusanyiko huu juu ya mazingira ya Gensim ya kozi, ambayo yanahitaji NumPy 1.

**EXECUTED-FULL, 2026-12-12:** seli zote 17 za msimbo ziliendeshwa kwa mipangilio chaguomsingi katika Linux Docker kwenye CPU, kwa kutumia Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 na PyArrow 26.0.1. Daftari lilichukua sekunde 630.29 (takriban dakika 10.5), kwa kutumia nyuzi mbili za ukokotoaji na kikomo cha kontena cha CPU nne. Usahihi wa utambuzi wa huluki kwenye uthibitishaji/ukumbukaji/F1 ulikuwa 0.860/0.868/0.864; F1 ya huluki kwenye jaribio ilikuwa 0.829. Usahihi wa tokeni kwenye uthibitishaji ulikuwa 97.7%, ikilinganishwa na 83.6% kwa kutabiri kila mara `O`. Haya ni matokeo ya jaribio moja lililoanzishwa kwa mbegu maalum, si alama zilizohakikishwa wala kipimo cha utendaji wa maunzi. Mfano wa sentensi maalum bado uliainisha vibaya `Eiffel Tower` kama shirika.

Kutoka kwenye mzizi wa hazina, endesha majaribio ya urejeshaji wa decoder kwa kutumia `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** majaribio yote manne yalifaulu katika mazingira hayo hayo, yakikagua kijisehemu cha somo hili na daftari dhidi ya `seqeval`. Ili kurudia daftari lote ukiwa na nakala iliyotekelezwa na ripoti ya JSON, tumia [zana ya kuendesha daftari](../../../etc/notebook-tests/README.md); vitegemezi vyake vya utekelezaji ni tofauti na mahitaji ya somo hili. Mafunzo kwenye Windows ya kawaida, macOS na GPU **HAKUJARIBIWA**: ukaguzi huu ulitumia Linux Docker kwenye CPU pekee. Daftari la TensorFlow na matoleo ya hiari ya changamoto hayakubadilishwa wala kuendeshwa tena.

**Ukaguzi wa modeli yenye uzani unaopatikana, 2026-12-12.** Modeli na tokenizeta zote zinapakia `distilbert/distilbert-base-cased` katika marekebisho `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, kwa kutumia uzani wa safetensors. Kadi ya modeli ya [mchapishaji iliyobainishwa](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) na [nyaraka za sasa za Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) zinaeleza utumiaji wa uainishaji wa tokeni. Mchapishaji hajatoa tarehe za kusitishwa kwa matumizi au kustaafu, kwa hivyo tarehe za mzunguko wa maisha na upatikanaji kwa miezi sita **HAJATHIBITISHWA**. Hili ni zoezi la ndani, si idhini ya mzunguko wa maisha wa modeli inayopangishwa. Seti ya data pia imebainishwa kwa marekebisho `3a0c0677d3177b6122fceed3239dda7a5de6a514`; kagua [kadi ya seti ya data na leseni yake](https://huggingface.co/datasets/tomaarsen/conll2003) kabla ya matumizi mengine.

> **Seti ya data.** `NER-TF.ipynb` hutumia Kaggle kwa mafunzo: [Korpasi Iliyofafanuliwa ya Utambuzi wa Huluki Zenye Majina](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Faili `ner_dataset.csv` haipo kwenye hazina hii: ipakue kutoka Kaggle na uiweke karibu na daftari kabla ya kuliendesha.

## Hitimisho

Modeli ya NER ni modeli ya **uainishaji wa tokeni**, ambayo ina maana kwamba inaweza kutumiwa kufanya uainishaji wa tokeni. Hili ni jukumu la kawaida sana katika NLP, linalosaidia kutambua huluki maalum ndani ya maandishi, zikiwemo maeneo, majina, tarehe na mengineyo.

## 🚀 Changamoto

Kamilisha kazi iliyounganishwa hapa chini ili kufunza modeli ya utambuzi wa huluki zenye majina kwa istilahi za tiba, kisha ijaribu kwenye seti tofauti ya data.

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Pitia na ujisomee

Soma makala ya blogu [Ufanisi wa Ajabu wa Mitandao ya Neuroni Inayojirudia](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) na fuatilia sehemu ya Usomaji Zaidi katika makala hiyo ili kupanua maarifa yako.

## [Kazi](lab/README.md)

Katika kazi ya somo hili, utahitaji kufunza modeli ya utambuzi wa huluki za tiba. Unaweza kuanza kwa kufunza modeli ya LSTM kama ilivyoelezwa katika somo hili, kisha uendelee kutumia modeli ya transformer ya BERT. Soma [maelekezo](lab/README.md) ili upate maelezo yote.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->