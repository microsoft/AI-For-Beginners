# NER

Лабораторне завдання з курсу [Навчальна програма «ШІ для початківців»](https://github.com/microsoft/ai-for-beginners).

## Завдання

У цій лабораторній роботі потрібно навчити модель розпізнавання іменованих сутностей для медичних термінів.

## Набір даних

Щоб навчити модель NER, нам потрібен належно розмічений набір даних із медичними сутностями. [Набір даних BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) містить розмічені сутності хвороб і хімічних сполук із понад 1500 статей. Ви можете завантажити набір даних, зареєструвавшись на їхньому вебсайті.

Набір даних BC5CDR має такий вигляд:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

У цьому наборі даних у перших двох рядках наведено назву та анотацію статті, а далі — окремі сутності з позиціями початку й кінця в блоці назви й анотації. Окрім типу сутності, ви отримуєте її ідентифікатор в онтології з певної медичної онтології.

Вам потрібно буде написати код Python, щоб перетворити ці дані на кодування BIO.

## Мережа

Першу модель NER можна створити за допомогою мережі LSTM, як у прикладі, який ви бачили на уроці. Однак у завданнях NLP [архітектура трансформера](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), а особливо [мовні моделі BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) дають значно кращі результати. Попередньо навчені моделі BERT розуміють загальну структуру мови й можуть бути донавчені для конкретних завдань із відносно невеликими наборами даних і обчислювальними витратами.

Оскільки ми плануємо застосувати NER у медичній галузі, доцільно використовувати модель BERT, навчену на медичних текстах. Microsoft Research випустила попередньо навчену модель під назвою [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (раніше вона мала назву *PubMedBERT*; дивіться [публікацію](https://arxiv.org/abs/2007.15779)). Її було попередньо навчено з нуля на анотаціях із репозиторію [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Фактичним *де-факто* стандартом для навчання моделей-трансформерів є бібліотека [Hugging Face Transformers](https://huggingface.co/) . Вона також містить репозиторій попередньо навчених моделей, які підтримує спільнота, зокрема BiomedBERT. Щоб завантажити й використовувати цю модель, нам знадобиться лише кілька рядків коду:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Це дає нам `model` , створену для завдання класифікації токенів із використанням `classes` кількості класів, а також `tokenizer` об’єкт, який може розбивати вхідний текст на токени. Вам потрібно буде перетворити набір даних у формат BIO з урахуванням токенізації BiomedBERT. Як зразок можна використати [цей фрагмент коду Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) .

## Підсумок

Це завдання дуже близьке до тих, з якими ви, ймовірно, зіткнетеся, якщо захочете отримати більше інформації з великих обсягів текстів природною мовою. У нашому випадку ми можемо застосувати навчену модель до [набору даних статей, пов’язаних із COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) і подивитися, які висновки зможемо зробити. [У цій публікації блогу](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) та [цій статті](https://www.mdpi.com/2504-2289/6/1/4) описано дослідження, яке можна провести на цьому корпусі статей за допомогою NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->