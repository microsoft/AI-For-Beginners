# Pagkilala sa Pinangalanang Entidad

Hanggang ngayon, pangunahing nakatuon tayo sa isang gawain sa NLP—pag-uuri. Gayunman, mayroon ding iba pang gawain sa NLP na maisasagawa gamit ang mga neural network. Isa sa mga gawaing iyon ay **[Pagkilala sa Pinangalanang Entidad](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), na tumatalakay sa pagkilala ng mga partikular na entidad sa loob ng teksto, gaya ng mga lugar, pangalan ng tao, mga pagitan ng petsa at oras, mga pormulang kemikal, at iba pa.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Halimbawa ng Paggamit ng NER

Ipagpalagay na gusto mong bumuo ng isang chatbot sa natural na wika, na katulad ng isang voice assistant gaya ng Amazon Alexa. Ganito gumagana ang mga matalinong chatbot: *unawain* kung ano ang gusto ng user sa pamamagitan ng pag-uuri ng teksto sa input na pangungusap. Ang resulta ng pag-uuring ito ay tinatawag na **layunin**, na tumutukoy kung ano ang dapat gawin ng isang chatbot.

<img alt="Bot NER" src="../../../../../translated_images/tl/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Larawan ng may-akda

Gayunman, maaaring magsama ang user ng ilang parameter sa parirala. Halimbawa, kapag nagtatanong tungkol sa lagay ng panahon, maaari siyang tumukoy ng lokasyon o petsa. Dapat maunawaan ng bot ang mga entidad na iyon at punan nang naaayon ang mga puwang ng parameter bago isagawa ang aksiyon. Dito mismo pumapasok ang NER.

> ✅ Isa pang halimbawa ay ang [pagsusuri ng mga siyentipikong medikal na papel](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Isa sa mga pangunahing bagay na kailangan nating hanapin ay ang mga partikular na terminong medikal, gaya ng mga sakit at medikal na sangkap. Maaaring makuha ang kaunting sakit gamit ang paghahanap ng substring, pero nangangailangan ng mas masalimuot na paraan ang mas komplikadong entidad, gaya ng mga kemikal na compound at pangalan ng gamot.

## NER bilang Pag-uuri ng Token

Ang mga modelo ng NER ay mahalagang **mga modelo ng pag-uuri ng token**, dahil para sa bawat input token, kailangan nating tukuyin kung kabilang ito sa isang entidad o hindi, at kung kabilang nga—kung saang klase ng entidad ito kabilang.

Isaalang-alang ang sumusunod na pamagat ng papel:

**Tricuspid valve regurgitation** at **lithium carbonate** **toxicity** sa isang bagong silang na sanggol.

Ang mga entidad dito ay:

* Ang Tricuspid valve regurgitation ay isang sakit (`DIS`)
* Ang Lithium carbonate ay isang kemikal na sangkap (`CHEM`)
* Ang Toxicity ay isa ring sakit (`DIS`)

Pansinin na maaaring sumaklaw sa ilang token ang isang entidad. At, gaya sa kasong ito, kailangan nating pag-ibahin ang dalawang magkasunod na entidad. Kaya karaniwang gumagamit ng dalawang klase para sa bawat entidad—isa na tumutukoy sa unang token ng entidad (kadalasang `B-` ginagamit ang unlaping **b**eginning), at isa pa para sa pagpapatuloy ng isang entidad (`I-`, para sa **i**nner token). Ginagamit din natin ang `O` bilang klase na kumakatawan sa lahat ng **o**ther token. Tinatawag na [BIO tagging](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (o IOB)ang ganitong paglalagay ng tag sa mga token. Kapag nilagyan ng tag, magiging ganito ang pamagat natin:

Token | Tag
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

### Pagbasa at pagsulat ng mga BIO tag

Ang `B-` unlapi ang nagbibigay-daan para mapaghiwalay natin ang dalawang magkatabing entidad na magkapareho ang uri, dahil laging nagsisimula ng bagong entidad ang isang bagong `B-` tag. Tingnan natin ang isang halimbawang pangkalahatang gamit na may mga entidad na tao (`PER`)organisasyon (`ORG`) at lokasyon (`LOC`) :

Token | Tag | Puna
------|-----|--------
Angela | B-PER | dito nagsisimula ang bagong entidad ng tao
Merkel | I-PER | ...at nagpapatuloy
visited | O | hindi bahagi ng anumang entidad
the | O |
United | B-ORG | dito nagsisimula ang bagong entidad ng organisasyon
Nations | I-ORG | ...at nagpapatuloy
in | O |
New | B-LOC | dito nagsisimula ang bagong entidad ng lokasyon
York | I-LOC | ...at nagpapatuloy
. | O |

Isang simpleng loop lang ang kailangan para mula sa mga tag ay makabalik sa mga entidad: magsimula ng bagong entidad sa bawat `B-X`, at palawakin ito sa bawat `I-X` na kapareho ng uri, at isara ito sa `O` (o sa susunod na entidad). Maaaring maglabas ang isang modelo ng ulilang `I-X`: isang inside tag na walang nauunang entidad ng ganoong uri. Gaya ng default na pagsusuri ng `seqeval`, itinuturing natin ito bilang simula ng bagong entidad, pati na kapag nagbago ang uri ng entidad:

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

Kapag tinawag ito sa talahanayan sa itaas, ibinabalik nito ang `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Para sa `["met", "Angela", "Merkel", "."]` na may mga tag na `O I-PER I-PER O`, ibinabalik ng decoder ang `[("PER", "Angela Merkel")]`. Kung ihahambing sa mga gold tag, `O B-PER I-PER O`, `seqeval` nagbibigay ito ng F1 = 1.0: magkatugma ang ibinalik na entidad at ang entidad na sinukat. Kung `I-ORG` ang kasunod ay `I-PER`, magsisimula ito ng isang organisasyon sa halip na ipagpatuloy ang entidad ng tao.

Kung minsan, tinatawag na IOB2 ang pamamaraang inilarawan sa itaas. Maaari mo ring makita ang *IOB1* (kung saan `B-` ginagamit lamang ang) upang paghiwalayin ang dalawang magkatabing entidad na magkapareho ang uri *at ang* (BIOES `E-` na nagdaragdag ng **e**nd upang tukuyin ang dulo ng entidad at ng `S-` para sa **s**ingle-token na mga entidad). Pareho ang mga ideya; tiyakin lamang na iisang pamamaraan ang gamitin mo sa pagsasanay at pagsusuri.

Dahil kailangan nating bumuo ng ugnayang isa-sa-isa sa pagitan ng mga token at klase, maaari tayong magsanay ng **maramihang-input at maramihang-output** na modelo ng neural network mula sa larawang ito:

![Larawang nagpapakita ng mga karaniwang pattern ng recurrent neural network.](../../../../../translated_images/tl/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Larawan mula sa [blog post na ito](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ni [Andrej Karpathy](http://karpathy.github.io/). Tumutugma ang mga modelo ng pag-uuri ng token ng NER sa pinakakanang arkitektura ng network sa larawang ito.*

## Pagsasanay ng mga modelo ng NER

Dahil ang modelo ng NER ay mahalagang modelo ng pag-uuri ng token, maaari nating gamitin sa gawaing ito ang mga RNN na pamilyar na sa atin. Sa kasong ito, nagbabalik ng tag ID ang bawat bloke ng recurrent network. Ipinapakita ng [notebook ng TensorFlow](NER-TF.ipynb) kung paano magsanay ng LSTM para sa pag-uuri ng token.

### Pag-fine-tune ng isang pre-trained transformer

Magandang panimula ang mga LSTM, pero sa praktika, karamihan sa mga makabagong sistema ng NER ay nagfi-fine-tune ng isang pre-trained transformer gaya ng [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (tingnan ang [mga nakaraang aralin](../18-Transformers/README.md)). Marami nang “alam” ang pre-trained na modelo tungkol sa wika, kaya sapat na ang medyo maliit na naka-label na dataset at katamtamang dami ng pagsasanay. Ganito ang hakbang-hakbang na paraan:

1. Kumuha ng pre-trained na modelo at maglagay ng maliit na layer ng pag-uuri sa ibabaw ng **bawat** output vector ng token (sa [library na Hugging Face Transformers, ito ang](https://huggingface.co/docs/transformers/tasks/token_classification) ay `AutoModelForTokenClassification`). Ang bilang ng mga klase sa output ay `2 * (number of entity types) + 1`: isang `B-` at isang `I-` klase para sa bawat uri ng entidad, kasama ang `O`.
2. I-convert ang iyong dataset tungo sa mga salitang may BIO tag at i-tokenize ito gamit ang tokenizer ng pre-trained na modelo (higit pa tungkol dito sa susunod na seksiyon).
3. Magsanay gamit ang karaniwang cross-entropy loss na kinukuwenta para sa bawat token, gamit ang mababang learning rate (humigit-kumulang `2e-5` hanggang `5e-5`) sa loob ng ilang epoch.
4. Suriin ang modelo gamit ang mga sukatan sa antas ng entidad (tingnan sa ibaba) sa isang set na hindi ginamit sa pagsasanay, at patakbuhin ito sa sarili mong mga pangungusap.

### Mga sub-word token at pag-aayon ng label

May isang praktikal na komplikasyon. Hindi gumagana ang mga transformer model gamit ang buong salita kundi gamit ang **mga sub-word token**: nahahati sa ilang piraso ang isang bihirang salita, at idinaragdag sa pangungusap ang mga espesyal na token gaya ng `[CLS]` at `[SEP]` . Dahil dito, hindi na magkatugma ang bilang ng mga token at ang bilang ng mga tag sa antas ng salita! Halimbawa, hinahati ng isang pangkalahatang gamit na BERT tokenizer ang salitang `Tricuspid` sa `Tri`, `##cus` at `##pid` (ang `##` prefix ay nagpapahiwatig na pagpapatuloy ito ng isang salita), kaya kailangan nating magpasya kung ano ang gagawin sa nag-iisang tag `B-DIS` na para sa salitang iyon.

Tumutulong sa atin ang tokenizer dito: masasabi nito kung saang orihinal na salita nagmula ang bawat token (`word_ids()` sa Hugging Face tokenizers). Ito ang pinakakaraniwang paraan:

* ibigay ang label ng salita sa **unang** sub-word token;
* ibigay ang espesyal na halagang `-100` sa lahat ng iba pang token (mga espesyal na token at mga piraso ng pagpapatuloy). Ito ang halagang hindi pinapansin bilang default ng cross-entropy loss ng PyTorch, kaya hindi nakaaapekto sa training loss ang mga posisyong ito at nilalaktawan ang mga ito sa pagsusuri.

Token | Salita | Label na ginamit sa pagsasanay
------|------|------------------------
[CLS] | *(espesyal)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(espesyal)* | -100

Ang isa pang opsiyon ay lagyan ng label ang lahat ng piraso ng salita at palitan ang `B-DIS` ng `I-DIS` para sa mga piraso ng pagpapatuloy. Alinman ang piliin mo, sa oras ng prediksiyon, ituturing mong tag ng buong salita ang tag ng unang sub-word. Ipinapakita ng [halimbawang notebook](NER-PyTorch.ipynb) kung paano isagawa ang pag-aayong ito sa praktika.

## Pagsusuri ng mga modelo ng NER

Paano natin malalaman kung mahusay ang isang modelo ng NER? Ang unang ideya ay sukatin ang **katumpakan ng token**: , ang porsiyento ng mga token na may tamang tag. Sa kasamaang-palad, lubhang nakalilinlang ang bilang na ito, dahil sa karamihan ng mga teksto, ang napakalaking bahagi ng mga token ay `O` (sa tanyag na dataset na CoNLL-2003, mahigit 80% ito). Makakakuha ng mataas na katumpakan ang isang “modelo” na laging naglalabas ng `O` nang hindi nakakahanap ng kahit isang entidad!

Ang talagang mahalaga sa atin ay kung nahanap natin ang buong **mga entidad**. Sa **pagsusuri sa antas ng entidad** , ituturing lamang na tama ang isang hinulaang entidad kung eksaktong tumutugma sa tunay na entidad ang mga hangganan nito *at* ang uri nito, batay sa (gold) na entidad. Pagkatapos, mabibilang natin ang:

* **Mga tunay na positibo (TP)**: mga hinulaang entidad na eksaktong tumutugma sa isang gold na entidad;
* **Mga maling positibo (FP)**: mga hinulaang entidad na hindi tumutugma sa anumang gold na entidad;
* **Mga maling negatibo (FN)**: mga gold na entidad na hindi nahanap ng modelo.

Mula sa mga ito, kinukuwenta natin ang **precision** = TP / (TP + FP) (kung ilan sa mga nahanap na entidad ang tama), **recall** = TP / (TP + FN) (kung ilan sa mga tunay na entidad ang nahanap), at ang **F1**, , na siyang harmonic mean ng mga ito: 2 * precision * recall / (precision + recall).

Tingnan natin kung paano ito gumagana sa isang maikling pangungusap:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Gold | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Hinulaang | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Tama ang modelo sa 7 sa 9 na token (78% na katumpakan ng token). Ang mga gold na entidad ay `Barack Obama` (PER), `Honolulu` (LOC) at `Hawaii` (LOC). Nahanap ng modelo ang `Obama` (PER), `Honolulu` at `Hawaii`. Eksaktong tumutugma lamang ang huling dalawa, kaya TP = 2, FP = 1 (`Obama`, maling hangganan), FN = 1 (`Barack Obama`), at precision = recall = F1 = 2/3 ≈ 0.67. Itinuturing na ganap na hindi nahanap ang entidad kapag bahagyang mali ang hangganan nito, kaya karaniwang mas mababa ang mga score sa antas ng entidad kaysa sa katumpakan ng token—at mas makatotohanan ang mga ito.

Hindi mo kailangang ikaw mismo ang magpatupad nito: kinukuwenta ng [`seqeval`](https://github.com/chakki-works/seqeval) library ang precision, recall at F1 sa antas ng entidad mula sa mga listahan ng BIO tag, para sa bawat uri ng entidad at sa kabuuan:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Kung marami kang uri ng entidad, maaari mong kunin ang average ng mga score ng bawat uri sa iba’t ibang paraan (*micro* average; pinagsasama nito ang lahat ng entidad *macro* average; binibigyan nito ng pantay na bigat ang bawat uri). Alin dito ang titingnan mo kung partikular na mahalaga sa iyong aplikasyon ang isang bihirang uri ng entidad?

## ✍️ Mga Halimbawang Notebook: NER

Ipagpatuloy ang pag-aaral gamit ang mga sumusunod na notebook:

* [NER gamit ang TensorFlow](NER-TF.ipynb)
* [NER gamit ang PyTorch at Transformers](NER-PyTorch.ipynb) - pag-fine-tune ng maliit na paunang sinanay na transformer (DistilBERT) sa isang subset ng CoNLL-2003

Para sa PyTorch notebook, gamitin ang Python 3.11 o 3.12 sa isang hiwalay na environment mula sa mga aralin sa TensorFlow. Mula sa folder na ito, gumawa ng environment gamit ang `python -m venv .venv` (suriin `python --version` muna). I-install ang mga package ng aralin gamit ang command para sa iyong operating system:

| Operating system | Command sa pag-install |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS o Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Buksan ang notebook sa VS Code o sa dati mo nang Jupyter installation at piliin ang kernel ng `.venv` environment na ito. Panatilihin ang working directory ng notebook sa folder ng araling ito. Pinapatakbo rin ng unang cell ng notebook ang `%pip install -r requirements.txt`; walang nakatagong pag-install na walang naka-pin na bersyon. Kailangan ng internet access para sa paunang pag-download ng mga package, dataset, at modelo. Gumagamit ang default na eksperimento ng 2,000 pangungusap para sa pagsasanay sa loob ng 3 epoch at tig-500 pangungusap para sa validation at testing.

Magkasamang naka-pin sa araling ito ang NumPy 2 at PyArrow dahil kailangan ng kasalukuyang PyArrow wheels ang NumPy 2. Huwag i-install ang stack na ito sa Gensim environment ng kurso, na nangangailangan ng NumPy 1.

**EXECUTED-FULL, 2026-12-12:** Tumakbo ang lahat ng 17 code cell gamit ang mga default na setting sa Linux Docker sa CPU, gamit ang Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 at PyArrow 26.0.1. Tumagal ng 630.29 segundo ang notebook (humigit-kumulang 10.5 minuto), gamit ang dalawang computation thread at limitasyong apat na CPU para sa container. Ang precision ng entity sa validation/recall/F1 ay 0.860/0.868/0.864; 0.829 ang entity F1 sa test. 97.7% ang katumpakan ng token sa validation, kumpara sa 83.6% kapag palaging hinuhulaan ang `O`. Mga resulta ito ng isang run na may nakapirming seed, at hindi garantisadong mga score o benchmark ng hardware. Mali pa rin ang pagkakaklasipika sa halimbawa ng custom na pangungusap bilang `Eiffel Tower` isang organisasyon.

Mula sa root ng repository, patakbuhin ang mga regression test ng decoder gamit ang `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** pumasa ang lahat ng apat na test sa parehong environment, na sumusuri kapwa sa snippet ng araling ito at sa notebook laban sa `seqeval`. Para ulitin ang buong notebook gamit ang kinopyang bersyong na-execute at isang JSON report, gamitin ang [notebook harness](../../../etc/notebook-tests/README.md); hiwalay sa mga requirement ng araling ito ang mga dependency nito para sa execution. HINDI **PINATAKBO**: ang pagsuring ito ay gumamit lamang ng Linux Docker CPU. Hindi binago o muling pinatakbo ang TensorFlow notebook at ang mga opsyonal na variant ng hamon.

**Pagsusuri ng open-weight na modelo, 2026-12-12.** Parehong naglo-load ang modelo at tokenizer `distilbert/distilbert-base-cased` sa revision `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, gamit ang mga timbang na safetensors. Inilalarawan ng [naka-pin na model card ng publisher](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) at ng [kasalukuyang dokumentasyon ng Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) ang suporta para sa token classification. Walang ibinigay na petsa ng paghinto o pagretiro ang publisher, kaya **HINDI BERIPIKADO**. Isa itong lokal na pagsasanay, hindi pag-apruba sa lifecycle ng naka-host na modelo. Naka-pin din ang dataset sa revision `3a0c0677d3177b6122fceed3239dda7a5de6a514`; suriin ang [dataset card at lisensya nito](https://huggingface.co/datasets/tomaarsen/conll2003) bago ito gamitin sa ibang paraan.

> **Dataset.** `NER-TF.ipynb` nagsasanay gamit ang Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Wala sa repository na ito ang file `ner_dataset.csv` : i-download ito mula sa Kaggle at ilagay sa tabi ng notebook bago ito patakbuhin.

## Konklusyon

Ang modelong NER ay isang **modelo ng pag-uuri ng token**, na nangangahulugang magagamit ito para magsagawa ng pag-uuri ng token. Karaniwan itong gawain sa NLP na tumutulong kumilala ng mga partikular na entity sa teksto, gaya ng mga lugar, pangalan, petsa, at iba pa.

## 🚀 Hamon

Kumpletuhin ang takdang-araling naka-link sa ibaba para magsanay ng modelo ng pagkilala ng pinangalanang entity para sa mga terminong medikal, pagkatapos ay subukan ito sa ibang dataset.

## [Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Pagrepaso at Sariling Pag-aaral

Basahin ang blog na [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) at sundan ang seksyong Further Reading ng artikulong iyon para mapalalim ang iyong kaalaman.

## [Takdang-aralin](lab/README.md)

Sa takdang-aralin para sa araling ito, magsasanay ka ng modelo para sa pagkilala ng medikal na entity. Maaari kang magsimula sa pagsasanay ng modelong LSTM gaya ng inilalarawan sa araling ito, at magpatuloy sa paggamit ng BERT transformer model. Basahin ang [mga tagubilin](lab/README.md) para malaman ang lahat ng detalye.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->