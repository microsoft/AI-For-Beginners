# NER

Лабораторијски задатак из [курикулума AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Задатак

У овој лабораторијској вежби треба да обучите модел за препознавање именованих ентитета за медицинске термине.

## Скуп података

Да бисмо обучили NER модел, потребан нам је правилно означен скуп података са медицинским ентитетима. [скуп података BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) садржи означене ентитете болести и хемијских супстанци из више од 1500 радова. Скуп података можете преузети након регистрације на њиховој веб-страници.

Скуп података BC5CDR изгледа овако:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

У овом скупу података, у прва два реда налазе се наслов и сажетак рада, а затим појединачни ентитети са почетним и завршним позицијама унутар блока наслов+сажетак. Поред типа ентитета, добијате и ИД ентитета у оквиру одређене медицинске онтологије.

Треба да напишете нешто Python кода да бисте ово конвертовали у BIO кодирање.

## Мрежа

Први покушај препознавања именованих ентитета можете да изведете помоћу LSTM мреже, као у примеру који сте видели током лекције. Међутим, у задацима обраде природног језика, [архитектура трансформера](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), а нарочито [језички модели BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) дају знатно боље резултате. Унапред обучени BERT модели разумеју општу структуру језика и могу да се дообуче за конкретне задатке уз релативно мале скупове података и ниске рачунарске трошкове.

Пошто планирамо да применимо NER у медицинском контексту, има смисла да користимо BERT модел обучен на медицинским текстовима. Microsoft Research је објавио унапред обучени модел под називом [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (раније се звао *PubMedBERT*; погледајте [публикацију](https://arxiv.org/abs/2007.15779)). Обучен је од нуле на сажецима из [PubMed](https://pubmed.ncbi.nlm.nih.gov/) репозиторијума.

Практично *de facto* стандард за обучавање модела трансформера је библиотека [Hugging Face Transformers](https://huggingface.co/) . Она такође садржи репозиторијум унапред обучених модела које одржава заједница, укључујући BiomedBERT. Да бисмо учитали и користили овај модел, потребно нам је свега неколико редова кода:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Ово нам даје `model` сам модел, направљен за задатак класификације токена помоћу `classes` броја класа, као и `tokenizer` објекат који може да подели улазни текст на токене. Треба да конвертујете скуп података у BIO формат, узимајући у обзир токенизацију модела BiomedBERT. Можете да користите [овај део Python кода](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) као инспирацију.

## Закључак

Овај задатак је веома сличан стварном задатку који ћете вероватно имати ако желите да стекнете бољи увид у велике количине текстова на природном језику. У нашем случају, обучени модел можемо да применимо на [скуп података радова о COVID-у](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) и видимо до каквих увида можемо да дођемо. [Овај блог-пост](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) и [овај рад](https://www.mdpi.com/2504-2289/6/1/4) описују истраживања која се могу спровести над овим корпусом радова помоћу NER-а.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->