# NER

تکلیف آزمایشگاهی از [برنامهٔ درسی هوش مصنوعی برای مبتدیان](https://github.com/microsoft/ai-for-beginners).

## وظیفه

در این آزمایشگاه باید یک مدل تشخیص موجودیت‌های نام‌دار را برای اصطلاحات پزشکی آموزش دهید.

## مجموعه‌داده

برای آموزش مدل NER، به مجموعه‌داده‌ای با برچسب‌گذاری مناسب برای موجودیت‌های پزشکی نیاز داریم. [مجموعه‌دادهٔ BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) شامل موجودیت‌های بیماری و مواد شیمیاییِ برچسب‌گذاری‌شده از بیش از ۱۵۰۰ مقاله است. پس از ثبت‌نام در وب‌سایت آن‌ها می‌توانید این مجموعه‌داده را دانلود کنید.

مجموعه‌دادهٔ BC5CDR به این شکل است:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

در این مجموعه‌داده، دو خط نخست شامل عنوان و چکیدهٔ مقاله هستند و پس از آن، موجودیت‌های جداگانه با موقعیت آغاز و پایانشان در بخش عنوان و چکیده آمده‌اند. علاوه بر نوع موجودیت، شناسهٔ هستی‌شناسی آن را نیز در یک هستی‌شناسی پزشکی دریافت می‌کنید.

باید کدی به زبان پایتون بنویسید تا این داده‌ها را به قالب BIO تبدیل کند.

## شبکه

نخستین تلاش برای تشخیص موجودیت‌های نام‌دار را می‌توان با استفاده از شبکهٔ LSTM انجام داد؛ همان‌طور که در نمونه‌ای که در طول درس دیدید. بااین‌حال، در وظایف پردازش زبان طبیعی، [معماری ترنسفورمر](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))، و به‌طور خاص [مدل‌های زبانی BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) نتایج بسیار بهتری نشان می‌دهند. مدل‌های ازپیش‌آموزش‌دیدهٔ BERT ساختار کلی زبان را درک می‌کنند و می‌توان آن‌ها را با مجموعه‌داده‌ها و هزینهٔ محاسباتی نسبتاً اندک، برای وظایف خاص تنظیم دقیق کرد.

ازآنجاکه قصد داریم NER را در حوزهٔ پزشکی به کار ببریم، منطقی است از مدل BERT آموزش‌دیده با متن‌های پزشکی استفاده کنیم. مؤسسهٔ پژوهشی مایکروسافت مدلی ازپیش‌آموزش‌دیده با نام [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (که پیش‌تر نامیده می‌شد *PubMedBERT*; به [مقاله](https://arxiv.org/abs/2007.15779))مراجعه کنید. این مدل از ابتدا با چکیده‌های برگرفته از مخزن [PubMed](https://pubmed.ncbi.nlm.nih.gov/) آموزش داده شد.

«» *عملاً پذیرفته‌شده* استاندارد آموزش مدل‌های ترنسفورمر، کتابخانهٔ [Hugging Face Transformers](https://huggingface.co/) است. این کتابخانه همچنین مخزنی از مدل‌های ازپیش‌آموزش‌دیده‌ای را در بر دارد که جامعهٔ کاربری نگهداری می‌کند؛ ازجمله BiomedBERT. برای بارگیری و استفاده از این مدل، فقط به چند خط کد نیاز داریم:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

این کار مدل `model` را در اختیارمان می‌گذارد؛ مدلی که برای وظیفهٔ طبقه‌بندی توکن با استفاده از `classes` تعداد کلاس‌ها، و نیز شیء `tokenizer` ساخته شده است که می‌تواند متن ورودی را به توکن‌ها تقسیم کند. باید مجموعه‌داده را با در نظر گرفتن توکن‌سازی BiomedBERT به قالب BIO تبدیل کنید. می‌توانید از [این قطعه کد پایتون](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) به‌عنوان الهام استفاده کنید.

## جمع‌بندی

این وظیفه بسیار به کاری نزدیک است که احتمالاً اگر بخواهید از حجم زیادی از متن‌های زبان طبیعی بینش بیشتری به دست آورید، با آن روبه‌رو خواهید شد. در این مورد، می‌توانیم مدل آموزش‌دیده‌مان را روی مجموعهٔ [مقاله‌های مرتبط با کووید](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) به کار ببریم و ببینیم به چه بینش‌هایی می‌توانیم دست پیدا کنیم. [این پست وبلاگی](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) و [این مقاله](https://www.mdpi.com/2504-2289/6/1/4) پژوهشی را توصیف می‌کنند که می‌توان با استفاده از NER روی این پیکرهٔ مقاله‌ها انجام داد.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->