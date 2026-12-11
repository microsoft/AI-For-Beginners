# الاختبارات القصيرة

هذه الاختبارات القصيرة هي اختبارات ما قبل المحاضرة وما بعدها لمنهج الذكاء الاصطناعي في https://aka.ms/ai-beginners

## إضافة مجموعة اختبارات مترجمة

أضف ترجمة للاختبارات بإنشاء بنى اختبارات مطابقة في `assets/translations` المجلدات. توجد الاختبارات الأساسية في `assets/translations/en`. قُسّمت الاختبارات إلى مجموعات عدة بحسب الدرس. احرص على مطابقة الترقيم مع قسم الاختبارات الصحيح. يوجد 40 اختبارًا إجمالًا في هذا المنهج، ويبدأ العد من 0.

بعد تحرير الترجمات، حرّر ملف index.js في مجلد الترجمة لاستيراد جميع الملفات وفقًا للأنماط المتبعة في `en`.

حرّر ملف `index.js` في `assets/translations` لاستيراد الملفات المترجمة الجديدة.

بعد ذلك، حرّر القائمة المنسدلة في `App.vue` في هذا التطبيق لإضافة لغتك. طابق الاختصار المحلي مع اسم مجلد لغتك.

أخيرًا، حرّر جميع روابط الاختبارات في الدروس المترجمة، إن وُجدت، لتضمين إعدادات اللغة هذه كمعامل استعلام: `?loc=fr` على سبيل المثال.

## إعداد المشروع

استخدم Node.js 24 LTS. يستخدم التطبيق Vue 3 وVite. يظل نص الاختبارات في
ملفات الترجمة الحالية؛ ولا حاجة إلى Vue I18n لاختيار هذه الملفات.

```
npm ci
```

### للتجميع وإعادة التحميل تلقائيًا أثناء التطوير

```
npm run serve
```

### للتجميع والتصغير من أجل الإنتاج

```
npm run build
```

### للتحقق من الشيفرة

```
npm run lint
```

لتطبيق الإصلاحات المتاحة، شغّل `npm run lint -- --fix`.

### لاختبار تطبيق الإنتاج

```
npx playwright install chromium
npm run build
npm test
```

تغطي اختبارات المتصفح التنقل بين الاختبارات، واحتساب الدرجات، واختيار اللغة، ومعاملات اللغات غير المدعومة. شغّل
للتحقق من `npm audit --audit-level=low` كلا نوعَي التبعيات، تبعيات وقت التشغيل وتبعيات التطوير، بحثًا عن ثغرات أمنية معروفة.
تخصيص الإعدادات

### تخصيص الإعدادات

راجع [مرجع إعدادات Vite](https://vite.dev/config/).

شكر وتقدير: شكرًا للقائمين على الإصدار الأصلي من تطبيق الاختبارات هذا: https://github.com/arpan45/simple-quiz-vue

## النشر على Azure

إليك دليلًا خطوة بخطوة لمساعدتك على البدء:

1. أنشئ نسخة متفرعة من مستودع على GitHub
تأكد من وجود شيفرة تطبيق الويب الثابت في مستودعك على GitHub. أنشئ نسخة متفرعة من هذا المستودع.

2. إنشاء تطبيق Azure Static Web App
- أنشئ [حساب Azure](http://azure.microsoft.com)
- انتقل إلى [مدخل Azure](https://portal.azure.com) 
- انقر على «إنشاء مورد» وابحث عن «Static Web App».
- انقر على «إنشاء».

3. إعداد تطبيق Static Web App
- الأساسيات: الاشتراك: حدّد اشتراك Azure الخاص بك.
- مجموعة الموارد: أنشئ مجموعة موارد جديدة أو استخدم مجموعة موجودة.
- الاسم: أدخل اسمًا لتطبيق الويب الثابت.
- المنطقة: اختر المنطقة الأقرب إلى مستخدميك.

- #### تفاصيل النشر:
- المصدر: اختر «GitHub».
- حساب GitHub: فوّض Azure بالوصول إلى حسابك على GitHub.
- المؤسسة: حدّد مؤسسة GitHub الخاصة بك.
- المستودع: اختر المستودع الذي يحتوي على تطبيق الويب الثابت.
- الفرع: حدّد الفرع الذي تريد النشر منه.

- #### تفاصيل الإنشاء:
- إعدادات الإنشاء المسبقة: اختر إطار العمل الذي بُني به تطبيقك (مثل React أو Angular أو Vue وغيرها.).
- موقع التطبيق: حدّد المجلد الذي يحتوي على شيفرة تطبيقك (مثل / إذا كان في المجلد الجذر).
- موقع واجهة API: إذا كانت لديك واجهة API، فحدّد موقعها (اختياري).
- موقع المخرجات: حدّد المجلد الذي تُنشأ فيه مخرجات الإنشاء (مثل build أو dist).

4. المراجعة والإنشاء
راجع إعداداتك وانقر على «إنشاء». سيُعدّ Azure الموارد اللازمة وينشئ سير عمل GitHub Actions في مستودعك.

5. سير عمل GitHub Actions
سينشئ Azure تلقائيًا ملف سير عمل GitHub Actions في مستودعك (.github/workflows/azure-static-web-apps-<name>.yml). سيتولى سير العمل هذا عملية الإنشاء والنشر.

6. مراقبة النشر
انتقل إلى علامة التبويب «Actions» في مستودعك على GitHub.
من المفترض أن ترى سير عمل قيد التشغيل. سيُنشئ سير العمل تطبيق الويب الثابت وينشره على Azure.
عند اكتمال سير العمل، سيكون تطبيقك متاحًا على عنوان URL الذي وفره Azure.

### مثال على ملف سير عمل

إليك مثالًا على الشكل المحتمل لملف سير عمل GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### موارد إضافية
- [وثائق Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [وثائق GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->