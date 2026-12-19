# مقدمة إلى الشبكات العصبية: بيرسيبترون

## [اختبار ما قبل المحاضرة](https://ff-quizzes.netlify.app/en/ai/quiz/5)

أُجريت إحدى أولى المحاولات لتنفيذ شيء يشبه الشبكة العصبية الحديثة على يد فرانك روزنبلات من مختبر كورنيل للطيران عام 1957. وكان التنفيذ عتاديًا أُطلق عليه اسم "Mark-1"، وصُمم للتعرّف على الأشكال الهندسية الأولية، مثل المثلثات والمربعات والدوائر.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/ar/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/ar/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> الصور [من ويكيبيديا](https://en.wikipedia.org/wiki/Perceptron)

مُثّلت صورة الإدخال بمصفوفة من 20×20 خلية ضوئية، لذا كان للشبكة العصبية 400 مُدخل ومخرج ثنائي واحد. وتتألف الشبكة البسيطة من عصبون واحد، يُسمّى أيضًا **وحدة منطق العتبة**. عملت أوزان الشبكة العصبية مثل مقاييس الجهد التي تتطلب ضبطًا يدويًا أثناء مرحلة التدريب.

> ✅ مقياس الجهد جهاز يتيح للمستخدم ضبط مقاومة الدائرة الكهربائية.

> كتبت صحيفة نيويورك تايمز عن البيرسيبترون في ذلك الوقت: *جنين حاسوب إلكتروني [the Navy] يُتوقع أن يكون قادرًا على المشي والتحدث والرؤية والكتابة والتكاثر والوعي بوجوده.*

## نموذج البيرسيبترون

لنفترض أن لدينا N من السمات في نموذجنا، وفي هذه الحالة سيكون متجه الإدخال متجهًا حجمه N. والبيرسيبترون نموذج **للتصنيف الثنائي** أي إنه يستطيع التمييز بين فئتين من بيانات الإدخال. سنفترض أن خرج البيرسيبترون لكل متجه إدخال x سيكون إما +1 أو -1، اعتمادًا على الفئة. ويُحسب الخرج باستخدام الصيغة:

y(x) = f(w<sup>T</sup>x)

حيث إن f دالة تنشيط درجية

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/ar/activation-func.b4924007c7ce7764.webp"/>

## تدريب البيرسيبترون

لتدريب البيرسيبترون، نحتاج إلى إيجاد متجه أوزان w يصنّف معظم القيم تصنيفًا صحيحًا، أي يحقق أصغر **خطأ**. يُعرَّف هذا الخطأ E وفقًا لـ **معيار البيرسيبترون** على النحو الآتي:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

حيث:

* يُجرى الجمع على نقاط بيانات التدريب i التي يؤدي تصنيفها إلى نتيجة خاطئة
* x<sub>i</sub> هي بيانات الإدخال، وt<sub>i</sub> تساوي إما -1 أو +1 للأمثلة السلبية والإيجابية على التوالي.

يُنظر إلى هذا المعيار على أنه دالة للأوزان w، ونحتاج إلى تصغير قيمته. وغالبًا ما تُستخدم طريقة تُسمّى **الانحدار المتدرج** حيث نبدأ ببعض الأوزان الابتدائية w<sup>(0)</sup>، ثم نحدّث الأوزان في كل خطوة وفقًا للصيغة:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

هنا &eta; هو ما يُسمّى **معدل التعلّم**, و &nabla;E(w) يمثل **تدرّج** E. وبعد حساب التدرّج، نحصل على

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

تبدو الخوارزمية في Python على النحو الآتي:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## الخلاصة

تعرّفت في هذا الدرس على البيرسيبترون، وهو نموذج للتصنيف الثنائي، وعلى كيفية تدريبه باستخدام متجه للأوزان.

## 🚀 تحدٍّ

إذا كنت ترغب في تجربة إنشاء بيرسيبترون خاص بك، فجرّب [مرجع مكوّن بيرسيبترون متوسط لفئتين](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) في [مصمم Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [اختبار ما بعد المحاضرة](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## مراجعة ودراسة ذاتية

لمعرفة كيفية استخدام البيرسيبترون لحل مسألة مبسطة وكذلك مسائل من الحياة الواقعية، ومواصلة التعلّم، انتقل إلى [دفتر البيرسيبترون](Perceptron.ipynb) دفتر الملاحظات.

إليك [مقالة شيّقة عن البيرسيبترونات](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) أيضًا.

## [الواجب](lab/README.md)

نفّذنا في هذا الدرس بيرسيبترونًا لمهمة تصنيف ثنائي، واستخدمناه للتمييز بين رقمين مكتوبين بخط اليد. في هذا المختبر، يُطلب منك حل مشكلة تصنيف الأرقام بالكامل، أي تحديد الرقم الأرجح الذي تمثله صورة معينة.

* [التعليمات](lab/README.md)
* [دفتر الملاحظات](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->