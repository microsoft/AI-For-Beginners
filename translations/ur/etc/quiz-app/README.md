# کوئز

یہ کوئز AI نصاب کے لیکچرز سے پہلے اور بعد میں لیے جانے والے کوئز ہیں، جو یہاں دستیاب ہیں: https://aka.ms/ai-beginners

## ترجمہ شدہ کوئز سیٹ شامل کرنا

کوئز کا ترجمہ شامل کرنے کے لیے، میں موجود کوئز کے مماثل ڈھانچے بنائیں `assets/translations` فولڈرز میں۔ اصل کوئز `assets/translations/en`میں ہیں۔ اس نصاب میں 48 کوئز ہیں، ہر ایک 24 اسباق کے لیے ایک لیکچر سے پہلے اور ایک لیکچر کے بعد کا کوئز۔

ترجمے میں ترمیم کرنے کے بعد، ترجمہ والے فولڈر میں موجود index.js فائل میں ترمیم کریں تاکہ تمام فائلیں ان روایات کے مطابق درآمد کی جائیں جو `en`.

میں موجود `index.js` فائل میں ترمیم کریں `assets/translations` تاکہ نئی ترجمہ شدہ فائلیں درآمد کی جا سکیں۔

پھر، اس ایپ میں موجود `App.vue` ڈراپ ڈاؤن میں ترمیم کریں تاکہ اپنی زبان شامل کر سکیں۔ اپنی زبان کے مقامی مخفف کو اس کے فولڈر کے نام سے مطابقت دیں۔

آخر میں، ترجمہ شدہ اسباق میں موجود تمام کوئز لنکس میں، اگر وہ موجود ہوں، یہ لوکلائزیشن بطور کوئری پیرامیٹر شامل کریں: `?loc=fr` مثال کے طور پر۔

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

دستیاب اصلاحات نافذ کرنے کے لیے، چلائیں `npm run lint -- --fix`.

### پروڈکشن ایپ کی جانچ کرتا ہے

```
npx playwright install chromium
npm run build
npm test
```

براؤزر ٹیسٹس میں کوئز نیویگیشن، اسکورنگ، زبان کا انتخاب، اور
غیر معاون زبان کے پیرامیٹرز شامل ہیں۔ چلائیں `npm audit --audit-level=low` تاکہ جانچ کی جا سکے
رن ٹائم اور ڈیولپمنٹ، دونوں انحصاروں میں معلوم کمزوریوں کی۔

### ترتیب کو حسب ضرورت بنائیں

ملاحظہ کریں [Vite کی ترتیب کے حوالے کا صفحہ](https://vite.dev/config/).

اعتراف: اس کوئز ایپ کے اصل ورژن کا شکریہ: https://github.com/arpan45/simple-quiz-vue

## Azure پر تعینات کرنا

شروع کرنے میں مدد کے لیے مرحلہ وار رہنما یہ ہے:

1. GitHub Repository کو فورک کریں
یقینی بنائیں کہ آپ کی اسٹیٹک ویب ایپ کا کوڈ GitHub repository میں موجود ہے۔ اس repository کو فورک کریں۔

2. Azure Static Web App بنائیں
- بنائیں اور [Azure اکاؤنٹ](http://azure.microsoft.com)
- جائیں [Azure پورٹل](https://portal.azure.com) 
- “Create a resource” پر کلک کریں اور “Static Web App” تلاش کریں۔
- “Create” پر کلک کریں۔

3. Static Web App کی ترتیب کریں
- بنیادی معلومات: سبسکرپشن: اپنی Azure سبسکرپشن منتخب کریں۔
- Resource Group: ایک نیا ریسورس گروپ بنائیں یا پہلے سے موجود گروپ استعمال کریں۔
- نام: اپنی اسٹیٹک ویب ایپ کے لیے ایک نام فراہم کریں۔
- علاقہ: اپنے صارفین کے قریب ترین علاقہ منتخب کریں۔

- #### تعیناتی کی تفصیلات:
- ماخذ: “GitHub” منتخب کریں۔
- GitHub اکاؤنٹ: Azure کو اپنے GitHub اکاؤنٹ تک رسائی کی اجازت دیں۔
- تنظیم: اپنی GitHub تنظیم منتخب کریں۔
- Repository: وہ repository منتخب کریں جس میں آپ کی اسٹیٹک ویب ایپ موجود ہے۔
- Branch: وہ برانچ منتخب کریں جس سے آپ تعینات کرنا چاہتے ہیں۔

- #### بلڈ کی تفصیلات:
- بلڈ پری سیٹس: وہ فریم ورک منتخب کریں جس سے آپ کی ایپ بنائی گئی ہے (مثلاً React، Angular، Vue وغیرہ۔).
- ایپ کا مقام: وہ فولڈر بتائیں جس میں آپ کی ایپ کا کوڈ موجود ہے (مثلاً / اگر یہ روٹ میں ہے).
- API کا مقام: اگر آپ کے پاس API ہے تو اس کا مقام بتائیں (اختیاری).
- آؤٹ پٹ کا مقام: وہ فولڈر بتائیں جہاں بلڈ آؤٹ پٹ تیار ہوتا ہے (مثلاً build یا dist).

4. جائزہ لیں اور بنائیں
اپنی ترتیبات کا جائزہ لیں اور “Create” پر کلک کریں۔ Azure ضروری وسائل ترتیب دے گا اور آپ کی repository میں GitHub Actions کا ورک فلو بنائے گا۔

5. GitHub Actions ورک فلو
Azure آپ کی repository میں خودکار طور پر GitHub Actions کی ورک فلو فائل بنائے گا (.github/workflows/azure-static-web-apps-<name>.yml)۔ یہ ورک فلو بلڈ اور تعیناتی کے عمل کو سنبھالے گا۔

6. تعیناتی کی نگرانی کریں
اپنی GitHub repository میں “Actions” ٹیب پر جائیں۔
آپ کو ایک ورک فلو چلتا ہوا نظر آنا چاہیے۔ یہ ورک فلو آپ کی اسٹیٹک ویب ایپ کو بلڈ کرکے Azure پر تعینات کرے گا۔
ورک فلو مکمل ہونے کے بعد، آپ کی ایپ فراہم کردہ Azure URL پر فعال ہو جائے گی۔

### ورک فلو فائل کی مثال

GitHub Actions ورک فلو فائل کچھ اس طرح دکھائی دے سکتی ہے:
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