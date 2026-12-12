# کوئز

یہ کوئز AI نصاب کے لیکچر سے پہلے اور بعد میں لیے جانے والے کوئز ہیں، جو یہاں دستیاب ہے https://aka.ms/ai-beginners

## ترجمہ شدہ کوئز سیٹ شامل کرنا

مماثل کوئز ساختیں بنا کر کوئز کا ترجمہ شامل کریں، `assets/translations` فولڈرز میں۔ اصل کوئز موجود ہیں `assets/translations/en`۔ کوئز کو اسباق کے لحاظ سے کئی گروپس میں تقسیم کیا گیا ہے۔ نمبرنگ کو کوئز کے درست حصے کے مطابق رکھیں۔ اس نصاب میں کل 40 کوئز ہیں، جن کی گنتی 0 سے شروع ہوتی ہے۔

ترجمے میں ترمیم کرنے کے بعد، ترجمے کے فولڈر میں موجود index.js فائل میں ترمیم کرکے تمام فائلیں ان روایات کے مطابق درآمد کریں جو `en`.

ترمیم کریں `index.js` فائل میں `assets/translations` نئی ترجمہ شدہ فائلیں درآمد کرنے کے لیے۔

پھر، `App.vue` میں موجود ڈراپ ڈاؤن میں اس ایپ کے لیے اپنی زبان شامل کریں۔ مقامی اختصار کو اپنی زبان کے فولڈر کے نام سے مطابقت دیں۔

آخر میں، ترجمہ شدہ اسباق میں موجود تمام کوئز لنکس میں، اگر ہوں، اس لوکلائزیشن کو بطور query parameter شامل کریں: `?loc=fr` مثال کے طور پر۔

## پروجیکٹ کی ترتیب

Node.js 24 LTS استعمال کریں۔ ایپ Vue 3 اور Vite استعمال کرتی ہے۔ کوئز کا متن
موجودہ ترجمہ فائلوں میں رہتا ہے؛ ان فائلوں کو منتخب کرنے کے لیے Vue I18n کی ضرورت نہیں ہے۔

```
npm ci
```

### ترقی کے لیے کمپائل اور ہاٹ ری لوڈ کرتا ہے

```
npm run serve
```

### پروڈکشن کے لیے کمپائل اور منیفائی کرتا ہے

```
npm run build
```

### کوڈ کی جانچ کرتا ہے

```
npm run lint
```

دستیاب اصلاحات لاگو کرنے کے لیے چلائیں `npm run lint -- --fix`.

### پروڈکشن ایپ کی جانچ کرتا ہے

```
npx playwright install chromium
npm run build
npm test
```

براؤزر ٹیسٹ کوئز نیویگیشن، اسکورنگ، زبان کے انتخاب اور غیر معاون زبان کے
پیرامیٹرز کا احاطہ کرتے ہیں۔ جانچنے کے لیے چلائیں `npm audit --audit-level=low` معلوم کمزوریوں کے لیے رن ٹائم اور ترقی، دونوں قسم کے انحصارات
کو

### ترتیب کو حسب ضرورت بنائیں

ملاحظہ کریں [Vite کی ترتیب سے متعلق حوالہ](https://vite.dev/config/).

اعتراف: اس کوئز ایپ کے اصل ورژن کے لیے شکریہ: https://github.com/arpan45/simple-quiz-vue

## Azure پر تعینات کرنا

شروع کرنے میں مدد کے لیے مرحلہ وار رہنما یہ ہے:

1. GitHub ریپوزٹری کا فورک بنائیں
یقینی بنائیں کہ آپ کے جامد ویب ایپ کا کوڈ آپ کی GitHub ریپوزٹری میں موجود ہے۔ اس ریپوزٹری کا فورک بنائیں۔

2. Azure Static Web App بنائیں
- بنائیں اور [Azure اکاؤنٹ](http://azure.microsoft.com)
- جائیں [Azure پورٹل](https://portal.azure.com) 
- “Create a resource” پر کلک کریں اور “Static Web App” تلاش کریں۔
- “Create” پر کلک کریں۔

3. Static Web App ترتیب دیں
- بنیادی معلومات: سبسکرپشن: اپنی Azure سبسکرپشن منتخب کریں۔
- وسائل کا گروپ: نیا وسائل گروپ بنائیں یا پہلے سے موجود گروپ استعمال کریں۔
- نام: اپنی جامد ویب ایپ کے لیے نام فراہم کریں۔
- علاقہ: اپنے صارفین کے قریب ترین علاقہ منتخب کریں۔

- #### تعیناتی کی تفصیلات:
- ماخذ: “GitHub” منتخب کریں۔
- GitHub اکاؤنٹ: Azure کو اپنے GitHub اکاؤنٹ تک رسائی کی اجازت دیں۔
- تنظیم: اپنی GitHub تنظیم منتخب کریں۔
- ریپوزٹری: وہ ریپوزٹری منتخب کریں جس میں آپ کی جامد ویب ایپ موجود ہے۔
- برانچ: وہ برانچ منتخب کریں جس سے آپ تعینات کرنا چاہتے ہیں۔

- #### بلڈ کی تفصیلات:
- بلڈ پری سیٹس: وہ فریم ورک منتخب کریں جس سے آپ کی ایپ بنائی گئی ہے (مثلاً React، Angular، Vue وغیرہ۔).
- ایپ کا مقام: وہ فولڈر بتائیں جس میں آپ کے ایپ کا کوڈ موجود ہے (مثلاً، / اگر یہ روٹ میں ہو).
- API کا مقام: اگر آپ کے پاس API ہے تو اس کا مقام بتائیں (اختیاری).
- آؤٹ پٹ کا مقام: وہ فولڈر بتائیں جہاں بلڈ کا آؤٹ پٹ تیار ہوتا ہے (مثلاً build یا dist).

4. جائزہ لیں اور بنائیں
اپنی ترتیبات کا جائزہ لیں اور “Create” پر کلک کریں۔ Azure ضروری وسائل ترتیب دے گا اور آپ کی ریپوزٹری میں GitHub Actions ورک فلو بنائے گا۔

5. GitHub Actions ورک فلو
Azure خودکار طور پر آپ کی ریپوزٹری میں GitHub Actions ورک فلو فائل بنائے گا (.github/workflows/azure-static-web-apps-<name>.yml)۔ یہ ورک فلو بلڈ اور تعیناتی کے عمل کو سنبھالے گا۔

6. تعیناتی کی نگرانی کریں
اپنی GitHub ریپوزٹری میں “Actions” ٹیب پر جائیں۔
آپ کو ایک ورک فلو چلتا ہوا نظر آنا چاہیے۔ یہ ورک فلو آپ کی جامد ویب ایپ کو بلڈ کرکے Azure پر تعینات کرے گا۔
ورک فلو مکمل ہونے کے بعد، آپ کی ایپ فراہم کردہ Azure URL پر دستیاب ہوگی۔

### ورک فلو فائل کی مثال

GitHub Actions ورک فلو فائل کی ایک مثال یہ ہے:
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

### مزید وسائل
- [Azure Static Web Apps کی دستاویزات](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions کی دستاویزات](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->