# Распознавание именованных сущностей (NER)

Лабораторное задание из учебной программы [«ИИ для начинающих»](https://github.com/microsoft/ai-for-beginners).

## Задание

В этой лабораторной работе вам нужно обучить модель распознавания именованных сущностей для медицинских терминов.

## Набор данных

Чтобы обучить модель NER, нам нужен правильно размеченный набор данных с медицинскими сущностями. [набор данных BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) содержит размеченные сущности, обозначающие заболевания и химические вещества, из более чем 1500 статей. Вы можете скачать набор данных после регистрации на их веб-сайте.

Набор данных BC5CDR выглядит так:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

В этом наборе данных первые две строки содержат заголовок и аннотацию статьи, а затем перечислены отдельные сущности с позициями начала и конца в блоке, состоящем из заголовка и аннотации. Помимо типа сущности, вы получаете ее идентификатор в онтологии из некоторой медицинской онтологии.

Вам нужно будет написать код на Python, чтобы преобразовать данные в формат BIO.

## Нейронная сеть

Первую попытку распознавания именованных сущностей можно предпринять с помощью сети LSTM, как в примере, который вы видели на уроке. Однако в задачах обработки естественного языка [архитектура трансформеров](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))и в частности [языковые модели BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) показывают гораздо лучшие результаты. Предварительно обученные модели BERT понимают общую структуру языка, и их можно дообучать для конкретных задач при относительно небольших наборах данных и вычислительных затратах.

Поскольку мы планируем применять распознавание именованных сущностей в медицинской области, имеет смысл использовать модель BERT, обученную на медицинских текстах. Microsoft Research выпустила предварительно обученную модель под названием [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (ранее она называлась *PubMedBERT*; см. [публикацию](https://arxiv.org/abs/2007.15779)). Она была предварительно обучена с нуля на аннотациях из репозитория [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Фактическим *де-факто* стандартом для обучения моделей-трансформеров является библиотека [Hugging Face Transformers](https://huggingface.co/) . В ней также есть репозиторий предварительно обученных моделей, поддерживаемых сообществом, включая BiomedBERT. Чтобы загрузить и использовать эту модель, нам понадобится всего пара строк кода:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Это дает нам `model` саму модель, созданную для задачи классификации токенов с использованием `classes` числа классов, а также `tokenizer` объект, который может разбивать входной текст на токены. Вам нужно будет преобразовать набор данных в формат BIO с учетом токенизации BiomedBERT. В качестве примера можно использовать [этот фрагмент кода на Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) .

## Итог

Эта задача очень похожа на ту, с которой вы, вероятно, столкнетесь, если захотите получить больше сведений из больших объемов текстов на естественном языке. В нашем случае мы можем применить обученную модель к [набору данных статей о COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) и посмотреть, какие сведения удастся получить. [В этой записи блога](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) и [этой статье](https://www.mdpi.com/2504-2289/6/1/4) описываются исследования, которые можно провести с помощью NER на этом корпусе статей.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->