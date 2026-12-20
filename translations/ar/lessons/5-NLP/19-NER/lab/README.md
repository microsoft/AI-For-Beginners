# التعرّف على الكيانات المسماة (NER)

تكليف المختبر من [منهج الذكاء الاصطناعي للمبتدئين](https://github.com/microsoft/ai-for-beginners).

## المهمة

في هذا المختبر، عليك تدريب نموذج للتعرّف على الكيانات المسماة للمصطلحات الطبية.

## مجموعة البيانات

لتدريب نموذج للتعرّف على الكيانات المسماة، نحتاج إلى مجموعة بيانات موسومة على نحو صحيح بالكيانات الطبية. [مجموعة بيانات BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) تحتوي على كيانات موسومة للأمراض والمواد الكيميائية من أكثر من 1500 ورقة بحثية. يمكنك تنزيل مجموعة البيانات بعد التسجيل على موقعهم الإلكتروني.

تبدو مجموعة بيانات BC5CDR على النحو التالي:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

تتضمن مجموعة البيانات هذه عنوان الورقة البحثية وملخصها في السطرين الأولين، ثم تتضمن الكيانات الفردية مع مواضع بدايتها ونهايتها ضمن كتلة العنوان والملخص. وإلى جانب نوع الكيان، تحصل على معرّف الأنطولوجيا الخاص بهذا الكيان ضمن إحدى الأنطولوجيات الطبية.

ستحتاج إلى كتابة بعض التعليمات البرمجية بلغة Python لتحويل ذلك إلى ترميز BIO.

## الشبكة

يمكن إجراء المحاولة الأولى للتعرّف على الكيانات المسماة باستخدام شبكة LSTM، كما في المثال الذي شاهدته أثناء الدرس. ومع ذلك، ففي مهام معالجة اللغة الطبيعية، تُظهر بنية [المحوّلات](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))وتحديدًا [نماذج اللغة BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) نتائج أفضل بكثير. تفهم نماذج BERT المدرّبة مسبقًا البنية العامة للغة، ويمكن ضبطها بدقة لمهام محددة باستخدام مجموعات بيانات صغيرة نسبيًا وتكلفة حوسبة منخفضة.

بما أننا نخطط لتطبيق التعرّف على الكيانات المسماة في المجال الطبي، فمن المنطقي استخدام نموذج BERT مُدرّب على نصوص طبية. أصدرت Microsoft Research نموذجًا مُدرّبًا مسبقًا يُسمى [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (وكان اسمه سابقًا *PubMedBERT*; راجع [المنشور](https://arxiv.org/abs/2007.15779)). وقد دُرّب مسبقًا من الصفر على الملخصات من مستودع [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

إن *الفعلي* المعيار لتدريب نماذج المحوّلات هو مكتبة [Hugging Face Transformers](https://huggingface.co/) . كما تضم مستودعًا للنماذج المدرّبة مسبقًا التي يساهم المجتمع في صيانتها، بما في ذلك BiomedBERT. لتحميل هذا النموذج واستخدامه، لا نحتاج إلا إلى بضعة أسطر من التعليمات البرمجية:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

وهذا يمنحنا `model` نفسه، المُهيأ لمهمة تصنيف الرموز باستخدام `classes` عدد الفئات، بالإضافة إلى كائن `tokenizer` يمكنه تقسيم النص المدخل إلى رموز. ستحتاج إلى تحويل مجموعة البيانات إلى تنسيق BIO، مع مراعاة تقسيم BiomedBERT إلى رموز. يمكنك الاستعانة بـ [هذا المقتطف البرمجي بلغة Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) كمصدر إلهام.

## الخلاصة

هذه المهمة قريبة جدًا من مهمة فعلية قد تواجهها إذا أردت استخلاص مزيد من الرؤى من كميات كبيرة من النصوص باللغة الطبيعية. في حالتنا، يمكننا تطبيق النموذج الذي درّبناه على [مجموعة بيانات الأوراق البحثية المرتبطة بكوفيد-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ومعرفة الرؤى التي يمكننا استخلاصها. [منشور المدونة هذا](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) و [هذه الورقة البحثية](https://www.mdpi.com/2504-2289/6/1/4) يصفان الأبحاث التي يمكن إجراؤها على هذه المجموعة من الأوراق باستخدام التعرّف على الكيانات المسماة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->