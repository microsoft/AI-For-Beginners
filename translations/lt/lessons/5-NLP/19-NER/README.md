# Pavadintų esybių atpažinimas

Iki šiol daugiausia dėmesio skyrėme vienai NLP užduočiai – klasifikavimui. Tačiau yra ir kitų NLP užduočių, kurias galima atlikti naudojant neuroninius tinklus. Viena iš jų yra **[Pavadintų esybių atpažinimas](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), kai tekste atpažįstamos konkrečios esybės, pavyzdžiui, vietovės, žmonių vardai, datos ir laiko intervalai, cheminės formulės ir pan.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NER naudojimo pavyzdys

Tarkime, norite sukurti natūralios kalbos pokalbių robotą, panašų į balso asistentą, pavyzdžiui, „Amazon Alexa“. Išmanieji pokalbių robotai veikia taip: jie *supranta* ko nori naudotojas, atlikdami įvesties sakinio teksto klasifikavimą. Šios klasifikacijos rezultatas vadinamas **ketinimu**, kuris nulemia, ką turėtų daryti pokalbių robotas.

<img alt="Bot NER" src="../../../../../translated_images/lt/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Vaizdas – autoriaus

Tačiau naudotojas frazėje gali pateikti ir tam tikrus parametrus. Pavyzdžiui, klausdama apie orus, ji gali nurodyti vietą arba datą. Robotas turėtų gebėti atpažinti šias esybes ir atitinkamai užpildyti parametrų laukus prieš atlikdamas veiksmą. Būtent čia praverčia NER.

> ✅ Kitas pavyzdys – [mokslinių medicinos straipsnių analizė](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Vienas pagrindinių dalykų, kurių ieškome, yra konkretūs medicininiai terminai, pavyzdžiui, ligos ir vaistinės medžiagos. Nedidelį ligų skaičių tikriausiai galima išgauti ieškant poeilutės, tačiau sudėtingesnėms esybėms, tokioms kaip cheminiai junginiai ir vaistų pavadinimai, reikia sudėtingesnio metodo.

## NER kaip žetonų klasifikavimas

NER modeliai iš esmės yra **žetonų klasifikavimo modeliai**, nes kiekvienam įvesties žetonui turime nustatyti, ar jis priklauso esybei, o jei priklauso – kuriai esybės klasei.

Panagrinėkime šį straipsnio pavadinimą:

**Triburio vožtuvo regurgitacija** ir **ličio karbonato** **toksiškumas** naujagimiui.

Čia esančios esybės:

* Triburio vožtuvo regurgitacija yra liga (`DIS`)
* Ličio karbonatas yra cheminė medžiaga (`CHEM`)
* Toksiškumas taip pat yra liga (`DIS`)

Atkreipkite dėmesį, kad viena esybė gali apimti kelis žetonus. Be to, kaip šiuo atveju, turime atskirti dvi viena po kitos einančias esybes. Todėl kiekvienai esybei įprasta naudoti dvi klases: viena nurodo pirmąjį esybės žetoną (dažnai vartojamas `B-` priešdėlis, žymintis **p**radžią), o kita – esybės tęsinį (`I-`, žymimas **i**nner žetonu). Taip pat naudojame `O` visiems kitiems žetonams žymėti skirtą klasę **o**ther. Toks žetonų žymėjimas vadinamas [BIO žymėjimu](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (arba IOB). Pažymėtas pavadinimas atrodys taip:

Žetonas | Žyma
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

### BIO žymų skaitymas ir rašymas

Priešdėlis `B-` leidžia atskirti dvi greta esančias to paties tipo esybes, nes kiekviena nauja `B-` žyma visada pradeda naują esybę. Panagrinėkime bendro pobūdžio pavyzdį su asmens (`PER`)ir organizacijos (`ORG`) bei vietovės (`LOC`) esybėmis:

Žetonas | Žyma | Komentaras
------|-----|--------
Angela | B-PER | čia prasideda nauja asmens esybė
Merkel | I-PER | ...ir tęsiama
visited | O | nepriklauso jokiai esybei
the | O |
United | B-ORG | čia prasideda nauja organizacijos esybė
Nations | I-ORG | ...ir tęsiama
in | O |
New | B-LOC | čia prasideda nauja vietovės esybė
York | I-LOC | ...ir tęsiama
. | O |

Žymų pavertimas esybėmis yra paprastas ciklas: pradėkite naują esybę ties kiekviena `B-X`, išplėskite ją ties kiekviena tokio paties tipo `I-X` ir užbaikite ties `O` (arba ties kita esybe). Modelis gali pateikti našlaitę žymą `I-X`: vidinę žymą, prieš kurią nėra tos rūšies esybės. Kaip ir `seqeval`numatytajame vertinime, laikome ją naujos esybės pradžia, taip pat ir pasikeitus esybės tipui:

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

Pritaikius tai pirmiau pateiktai lentelei, gaunama `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Žymoms `["met", "Angela", "Merkel", "."]` esant `O I-PER I-PER O`, dekoderis pateikia `[("PER", "Angela Merkel")]`. Palyginus su etaloninėmis žymomis `O B-PER I-PER O`, `seqeval` gaunamas F1 = 1.0: grąžinta esybė ir įvertinta esybė sutampa. Jei `I-ORG` eina `I-PER`, pradedama organizacijos esybė, o ne tęsiama asmens esybė.

Pirmiau aprašyta schema kartais vadinama IOB2. Taip pat galite sutikti *IOB1* (kur `B-` naudojama tik dviem gretimoms to paties tipo esybėms atskirti) ir *BIOES* (kuri prideda žymas `E-` esybės **p**abaigai ir `S-` žymą **s**vieno žetono esybėms). Principai tie patys; tiesiog įsitikinkite, kad mokydami ir vertindami nuosekliai naudojate tą pačią schemą.

Kadangi turime sukurti vienas su vienu atitiktį tarp žetonų ir klasių, galime mokyti dešinėje pavaizduotą **daugiamatį** neuroninio tinklo modelį:

![Vaizdas, kuriame pavaizduotos įprastos pasikartojančiųjų neuroninių tinklų struktūros.](../../../../../translated_images/lt/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Vaizdas iš [šio tinklaraščio įrašo](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autorius – [Andrej Karpathy](http://karpathy.github.io/). NER žetonų klasifikavimo modeliai šiame paveikslėlyje atitinka dešinėje esančią tinklo architektūrą.*

## NER modelių mokymas

Kadangi NER modelis iš esmės yra žetonų klasifikavimo modelis, šiai užduočiai galime naudoti mums jau pažįstamus RNN. Šiuo atveju kiekvienas pasikartojančiojo tinklo blokas grąžina žymos ID. Šiame [TensorFlow užrašinėje](NER-TF.ipynb) parodyta, kaip mokyti LSTM žetonams klasifikuoti.

### Iš anksto išmokyto transformatoriaus tikslinimas

LSTM yra geras atspirties taškas, tačiau praktiškai daugumoje šiuolaikinių NER sistemų tikslinamas iš anksto išmokytas transformatorius, pavyzdžiui, [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (žr. [ankstesnes pamokas](../18-Transformers/README.md)). Iš anksto išmokytas modelis jau daug „žino“ apie kalbą, todėl pakanka palyginti nedidelio pažymėto duomenų rinkinio ir nedaug mokymo. Veiksmai:

1. Paimkite iš anksto išmokytą modelį ir ant jo uždėkite nedidelį klasifikavimo sluoksnį, skirtą **kiekvieno** žetono išvesties vektoriui („ [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) bibliotekoje tai yra `AutoModelForTokenClassification`). Išvesties klasių skaičius yra `2 * (number of entity types) + 1`: viena `B-` ir po vieną `I-` klasę kiekvienam esybės tipui, taip pat `O`.
2. Paverskite duomenų rinkinį žodžiais su BIO žymomis ir suskaidykite juos į žetonus naudodami iš anksto išmokyto modelio žetonų skaidiklį (apie tai daugiau – kitame skyriuje).
3. Mokykite naudodami įprastą kryžminės entropijos nuostolį, apskaičiuojamą kiekvienam žetonui, ir nedidelį mokymosi greitį (maždaug `2e-5` iki `5e-5`) kelias epochas.
4. Įvertinkite modelį naudodami esybių lygmens metrikas (žr. toliau) atskirame testavimo rinkinyje ir pritaikykite jį savo sakiniams.

### Požodžių žetonai ir žymų sulygiavimas

Yra viena praktinė komplikacija. Transformatorių modeliai apdoroja ne ištisus žodžius, o **požodžių žetonus**: retas žodis suskaidomas į kelias dalis, o į sakinį įterpiami specialieji žetonai, pavyzdžiui, `[CLS]` ir `[SEP]` . Todėl žetonų skaičius nebeatitinka žodžių lygmens žymų skaičiaus! Pavyzdžiui, bendrosios paskirties BERT žetonų skaidiklis žodį `Tricuspid` suskaido į `Tri`, `##cus` ir `##pid` (žymą `##` priešdėlis nurodo, kad žodis tęsiamas), todėl turime nuspręsti, ką daryti su viena žyma, `B-DIS` priklausančia tam žodžiui.

Žetonų skaidiklis mums padeda: jis gali nurodyti, iš kurio pradinio žodžio kilo kiekvienas žetonas (`word_ids()` Hugging Face žetonų skaidikliuose). Dažniausiai taikoma tokia strategija:

* priskirti žodžio žymą **pirmajam** požodžio žetonui;
* visiems kitiems žetonams priskirti specialią reikšmę `-100` visiems kitiems žetonams (specialieji žetonai ir tęsinio dalys). Tai reikšmė, kurią PyTorch kryžminės entropijos nuostolio funkcija pagal numatytuosius nustatymus ignoruoja, todėl šios pozicijos neprisideda prie mokymo nuostolio ir vertinant praleidžiamos.

Žetonas | Žodis | Mokymui naudojama žyma
------|------|------------------------
[CLS] | *(specialusis)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(specialusis)* | -100

Kita galimybė – pažymėti visas žodžio dalis, pakeičiant `B-DIS` į `I-DIS` tęsinio dalių žymą. Kad ir kurį variantą pasirinktumėte, prognozavimo metu pirmojo požodžio žetono žymą laikykite viso žodžio žyma. Šioje [pavyzdžio užrašinėje](NER-PyTorch.ipynb) parodyta, kaip praktiškai įgyvendinti šį sulygiavimą.

## NER modelių vertinimas

Kaip sužinoti, ar NER modelis geras? Pirmiausia galima išmatuoti **žetonų tikslumą**: – teisingą žymą turinčių žetonų procentinę dalį. Deja, šis skaičius labai klaidina, nes daugumoje tekstų didžioji dauguma žetonų yra `O` (populiariajame CoNLL-2003 duomenų rinkinyje jų yra daugiau nei 80 %). „Modelis“, kuris visada pateikia `O` pasiektų didelį tikslumą, nors nerastų nė vienos esybės!

Mums iš tikrųjų svarbu, ar radome ištisas **esybes**. Vertinant **esybių lygmeniu** prognozuota esybė laikoma teisinga tik tada, kai tiksliai sutampa ir jos ribos *ir* tipas su tikrosios (etaloninės) esybės tipu. Tada galime suskaičiuoti:

* **Teisingai aptiktas esybes (TP)**: prognozuotas esybes, kurios tiksliai sutampa su etalonine esybe;
* **Klaidingai aptiktas esybes (FP)**: prognozuotas esybes, kurios nesutampa su jokia etalonine esybe;
* **Neaptiktas esybes (FN)**: etalonines esybes, kurių modelis nerado.

Pagal šiuos skaičius apskaičiuojame **tikslumą** = TP / (TP + FP) (kiek rastų esybių yra teisingos), **atkūrimo pilnumą** = TP / (TP + FN) (kiek tikrųjų esybių buvo rasta), ir **F1 įvertį**, – jų harmoninį vidurkį: 2 * tikslumas * atkūrimo pilnumas / (tikslumas + atkūrimo pilnumas).

Pažiūrėkime, kaip tai veikia trumpame sakinyje:

Žetonas | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Etaloninė | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Prognozuota | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Modelis teisingai klasifikuoja 7 iš 9 žetonų (78 % žetonų tikslumas). Etaloninės esybės yra `Barack Obama` (PER), `Honolulu` (LOC) ir `Hawaii` (LOC). Modelis rado `Obama` (PER), `Honolulu` ir `Hawaii`. Tik dvi paskutinės esybės tiksliai sutampa, todėl TP = 2, FP = 1 (`Obama`, neteisingos ribos), FN = 1 (`Barack Obama`), o tikslumas = atkūrimo pilnumas = F1 = 2/3 ≈ 0.67. Net ir šiek tiek neteisingai nustatytos ribos laikomos visiškai praleista esybe, todėl esybių lygmens įverčiai paprastai būna mažesni už žetonų tikslumą, bet daug sąžiningesni.

Nereikia to įgyvendinti patiems: [`seqeval`](https://github.com/chakki-works/seqeval) biblioteka apskaičiuoja esybių lygmens tikslumą, atkūrimo pilnumą ir F1 iš BIO žymų sąrašų – tiek kiekvienam esybės tipui, tiek bendrai:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Jei turite kelis esybių tipus, kiekvieno tipo įverčius galite apskaičiuoti įvairiais būdais (*mikro* vidurkinant visos esybės skaičiuojamos kartu; *makro* vidurkinant visiems tipams suteikiamas vienodas svoris). Kurį būdą pasirinktumėte, jei jūsų programai ypač svarbus vienas retas esybės tipas?

## ✍️ Pavyzdinės užrašinės: NER

Toliau mokykitės naudodami šias užrašines:

* [NER su TensorFlow](NER-TF.ipynb)
* [NER su PyTorch ir Transformers](NER-PyTorch.ipynb) – mažo iš anksto apmokyto transformatoriaus tikslinimas (DistilBERT) su CoNLL-2003 poaibiu

PyTorch užrašinei naudokite Python 3.11 arba 3.12 aplinkoje, atskiroje nuo TensorFlow pamokų aplinkos. Šiame aplanke sukurkite aplinką naudodami `python -m venv .venv` (patikrinkite `python --version` pirmiausia). Įdiekite pamokos paketus naudodami komandą, skirtą jūsų operacinei sistemai:

| Operacinė sistema | Diegimo komanda |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS arba Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Atidarykite užrašinę VS Code arba savo turimoje Jupyter aplinkoje ir pasirinkite šios `.venv` aplinkos branduolį. Užrašinės darbinį katalogą palikite šiame pamokos aplanke. Pirmame užrašinės langelyje taip pat vykdoma `%pip install -r requirements.txt`; nėra jokių paslėptų, versijomis neapribotų diegimų. Pradiniam paketų, duomenų rinkinio ir modelio atsisiuntimui reikalinga interneto prieiga. Pagal numatytąją konfigūraciją eksperimentui naudojami 2 000 mokymo sakinių, 3 epochos ir po 500 sakinių validavimui bei testavimui.

Šioje pamokoje NumPy 2 ir PyArrow versijos apribotos kartu, nes dabartinėms PyArrow versijoms reikia NumPy 2. Neįdiekite šio rinkinio į kurso Gensim aplinką, kuriai reikia NumPy 1.

**VYKDYTA VISKAS, 2026-12-12:** visuose 17 kodo langelių Linux Docker aplinkoje, naudojant CPU ir numatytuosius nustatymus, buvo sėkmingai įvykdytas kodas su Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 ir PyArrow 26.0.1. Užrašinė vykdyta 630.29 sekundės (apie 10,5 minutės), naudojant dvi skaičiavimo gijas ir keturių CPU branduolių konteinerio apribojimą. Validavimo objektų tikslumas/jautrumas/ir F1 buvo 0.860/0.868/0.864; testavimo objektų F1 buvo 0.829. Validavimo žetonų tikslumas buvo 97.7 %, palyginti su 83.6 %, jei visada prognozuojama `O`. Tai vieno paleidimo su nustatyta atsitiktine pradine verte rezultatai, o ne garantuoti įverčiai ar aparatinės įrangos etalonas. Tinkinto sakinio pavyzdyje vis dar klaidingai priskirta `Eiffel Tower` organizacijos žyma.

Iš saugyklos šakninio katalogo paleiskite dekoderio regresijos testus naudodami `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **VYKDYTA VISKAS:** toje pačioje aplinkoje sėkmingai išlaikyti visi keturi testai, tikrinantys ir šios pamokos kodo fragmentą, ir užrašinę su `seqeval`. Norėdami pakartoti visą užrašinės vykdymą ir gauti įvykdytą kopiją bei JSON ataskaitą, naudokite [užrašinės testavimo įrankį](../../../etc/notebook-tests/README.md); jo vykdymo priklausomybės skiriasi nuo šios pamokos reikalavimų. Mokymas įprastoje Windows, macOS aplinkoje ir GPU naudojant **NEVYKDYTA**: šis patikrinimas atliktas tik Linux Docker aplinkoje naudojant CPU. TensorFlow užrašinė ir pasirenkami iššūkio variantai nebuvo keisti ar vykdyti iš naujo.

**Atviro svorių modelio patikra, 2026-12-12.** Modelis ir tokenizatorius įkeliami `distilbert/distilbert-base-cased` versijoje `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, naudojant safetensors svorius. [Leidėjo prisegtoje modelio kortelėje](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) ir [dabartinėje Transformers dokumentacijoje](https://huggingface.co/docs/transformers/model_doc/distilbert) aprašytas žetonų klasifikavimo palaikymas. Leidėjas nenurodo, kada modelis bus nebenaudojamas ar panaikintas, todėl jo gyvavimo ciklo datos ir prieinamumas po šešių mėnesių yra **NEPATVIRTINTI**. Tai vietinis pratimas, o ne patvirtinimas, kad priglobto modelio gyvavimo ciklas yra tinkamas. Duomenų rinkinys taip pat prisegtas prie versijos `3a0c0677d3177b6122fceed3239dda7a5de6a514`; prieš naudodami jį kitais tikslais, peržiūrėkite jo [duomenų rinkinio kortelę ir licenciją](https://huggingface.co/datasets/tomaarsen/conll2003) .

> **Duomenų rinkinys.** `NER-TF.ipynb` mokomas naudojant Kaggle [anotuotą vardinių esybių atpažinimo korpusą](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Failo `ner_dataset.csv` šioje saugykloje nėra: atsisiųskite jį iš Kaggle ir prieš paleisdami užrašinę įdėkite šalia jos.

## Išvada

NER modelis yra **žetonų klasifikavimo modelis**, tai reiškia, kad jį galima naudoti žetonams klasifikuoti. Tai labai dažna NLP užduotis, padedanti tekste atpažinti konkrečias esybes, įskaitant vietoves, vardus, datas ir kt.

## 🚀 Iššūkis

Atlikite toliau pateiktą užduotį: išmokykite vardinių esybių atpažinimo modelį atpažinti medicininius terminus, tada išbandykite jį su kitu duomenų rinkiniu.

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Apžvalga ir savarankiškas mokymasis

Perskaitykite tinklaraščio įrašą [Nepaprastas pasikartojančių neuroninių tinklų veiksmingumas](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ir gilinkite žinias atlikdami tame straipsnyje pateiktus papildomo skaitymo pasiūlymus.

## [Užduotis](lab/README.md)

Šios pamokos užduotyje turėsite išmokyti medicininių esybių atpažinimo modelį. Galite pradėti mokydami LSTM modelį, kaip aprašyta šioje pamokoje, o tada išbandyti BERT transformatoriaus modelį. Perskaitykite [instrukcijas](lab/README.md) ir sužinokite visą informaciją.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->