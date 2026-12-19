# NER

Лабораторно задание от [Учебната програма „ИИ за начинаещи“](https://github.com/microsoft/ai-for-beginners).

## Задача

В тази лабораторна работа трябва да обучите модел за разпознаване на именувани същности за медицински термини.

## Наборът от данни

За да обучим модел за NER, ни е необходим правилно анотиран набор от данни с медицински същности. [наборът от данни BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) съдържа анотирани същности от тип заболявания и химични вещества, извлечени от над 1500 научни статии. Можете да изтеглите набора от данни, след като се регистрирате на уебсайта им.

Наборът от данни BC5CDR изглежда така:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

В този набор от данни първите два реда съдържат заглавието и резюмето на статията, а след това са изброени отделните същности с начална и крайна позиция в блока със заглавието и резюмето. Освен типа на същността получавате и нейния идентификатор в онтологията в рамките на някаква медицинска онтология.

Ще трябва да напишете код на Python, който да преобразува данните в кодиране BIO.

## Мрежата

Първият опит за NER може да се направи с помощта на LSTM мрежа, както в примера, който видяхте по време на урока. Въпреки това при задачите за NLP, [архитектурата на трансформърите](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), и по-конкретно [езиковите модели BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) дават много по-добри резултати. Предварително обучените модели BERT разбират общата структура на даден език и могат да бъдат фино настроени за конкретни задачи с относително малки набори от данни и изчислителни разходи.

Тъй като планираме да приложим NER в медицинска област, има смисъл да използваме модел BERT, обучен върху медицински текстове. Microsoft Research пусна предварително обучен модел, наречен [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (преди това носел името *PubMedBERT*; вижте [публикацията](https://arxiv.org/abs/2007.15779)). Той е предварително обучен от нулата върху резюмета от хранилището [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Де факто *де факто* стандартът за обучение на модели с трансформъри е библиотеката [Hugging Face Transformers](https://huggingface.co/) . Тя съдържа и хранилище с предварително обучени модели, поддържани от общността, включително BiomedBERT. За да заредим и използваме този модел, са ни нужни само няколко реда код:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Това ни предоставя `model` самия модел, създаден за задачата за класификация на токени с помощта на `classes` брой класове, както и `tokenizer` обект, който може да разделя входния текст на токени. Ще трябва да преобразувате набора от данни във формат BIO, като вземете предвид токенизацията на BiomedBERT. Можете да използвате [този откъс от код на Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) за вдъхновение.

## Изводи

Тази задача е много близка до реалната задача, с която вероятно ще се сблъскате, ако искате да извлечете повече информация от големи обеми текст на естествен език. В нашия случай можем да приложим обучения модел към [набора от данни с научни статии, свързани с COVID-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) и да видим какви изводи ще можем да направим. [Тази публикация в блога](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) и [тази научна статия](https://www.mdpi.com/2504-2289/6/1/4) описват изследванията, които могат да бъдат проведени върху този корпус от статии с помощта на NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->