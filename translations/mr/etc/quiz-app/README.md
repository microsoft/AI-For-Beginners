# क्विझ

येथील AI अभ्यासक्रमासाठीची व्याख्यानपूर्व आणि व्याख्यानोत्तर क्विझ https://aka.ms/ai-beginners

## भाषांतरित क्विझ संच जोडणे

मध्ये जुळणाऱ्या क्विझ रचना तयार करून क्विझचे भाषांतर जोडा `assets/translations` फोल्डरमध्ये. मूळ क्विझ येथे आहेत `assets/translations/en`. या अभ्यासक्रमात क्विझचे धड्यानुसार अनेक गट केले आहेत. क्रमांक योग्य क्विझ विभागाशी जुळतील याची खात्री करा. या अभ्यासक्रमात एकूण 48 क्विझ आहेत: 24 पैकी प्रत्येक धड्यासाठी एक व्याख्यानपूर्व आणि एक व्याख्यानोत्तर क्विझ.

भाषांतरांचे संपादन केल्यानंतर, सर्व फाइल्स आयात करण्यासाठी भाषांतर फोल्डरमधील index.js फाइलमध्ये खालील पद्धतींचे पालन करून बदल करा `en`.

मधील `index.js` फाइलचे संपादन करा `assets/translations` मध्ये नवीन भाषांतरित फाइल्स आयात करण्यासाठी.

त्यानंतर, या अॅपमधील `App.vue` मधील ड्रॉपडाउनमध्ये तुमची भाषा जोडा. तुमच्या भाषेसाठीचे स्थानिकीकरण केलेले संक्षिप्त रूप फोल्डरच्या नावाशी जुळवा.

शेवटी, भाषांतरित धड्यांमध्ये क्विझच्या लिंक्स असल्यास, त्यात हा स्थानिकीकरण पर्याय क्वेरी पॅरामीटर म्हणून जोडा: `?loc=fr` उदाहरणार्थ.

## प्रकल्प सेटअप

Node.js 24 LTS वापरा. हे अॅप Vue 3 आणि Vite वापरते. क्विझचा मजकूर
अस्तित्वात असलेल्या भाषांतर फाइल्समध्येच राहतो; या फाइल्स निवडण्यासाठी Vue I18n ची गरज नाही.

```
npm ci
```

### डेव्हलपमेंटसाठी कंपाइल करते आणि हॉट-रीलोड करते

```
npm run serve
```

### प्रॉडक्शनसाठी कंपाइल करते आणि मिनिफाय करते

```
npm run build
```

### कोड तपासते

```
npm run lint
```

उपलब्ध दुरुस्त्या लागू करण्यासाठी, चालवा `npm run lint -- --fix`.

### प्रॉडक्शन अॅपची चाचणी करते

```
npx playwright install chromium
npm run build
npm test
```

ब्राउझर चाचण्यांमध्ये क्विझ नेव्हिगेशन, गुणांकन, भाषा निवड आणि
असमर्थित भाषा पॅरामीटर्सचा समावेश आहे. तपासण्यासाठी चालवा `npm audit --audit-level=low` की
रनटाइम आणि डेव्हलपमेंट या दोन्ही अवलंबित्वांमध्ये ज्ञात असुरक्षा आहेत का.

### कॉन्फिगरेशन सानुकूलित करा

पहा [Vite कॉन्फिगरेशन संदर्भ](https://vite.dev/config/).

श्रेय: या क्विझ अॅपच्या मूळ आवृत्तीसाठी धन्यवाद: https://github.com/arpan45/simple-quiz-vue

## Azure वर डिप्लॉय करणे

सुरुवात करण्यासाठी हे टप्प्याटप्प्याने दिलेले मार्गदर्शन वापरा:

1. GitHub Repository फोर्क करा
तुमच्या स्थिर वेब अॅपचा कोड GitHub repository मध्ये असल्याची खात्री करा. हे repository फोर्क करा.

2. Azure Static Web App तयार करा
- तयार करा आणि [Azure खाते](http://azure.microsoft.com)
- येथे जा [Azure पोर्टल](https://portal.azure.com) 
- “Create a resource” वर क्लिक करा आणि “Static Web App” शोधा.
- “Create” वर क्लिक करा.

3. Static Web App कॉन्फिगर करा
- मूलभूत माहिती: सदस्यता: तुमची Azure सदस्यता निवडा.
- संसाधन गट: नवीन संसाधन गट तयार करा किंवा आधीचा वापरा.
- नाव: तुमच्या स्थिर वेब अॅपसाठी नाव द्या.
- प्रदेश: तुमच्या वापरकर्त्यांच्या सर्वात जवळचा प्रदेश निवडा.

- #### डिप्लॉयमेंट तपशील:
- स्रोत: “GitHub” निवडा.
- GitHub खाते: तुमच्या GitHub खात्याला प्रवेश देण्यासाठी Azure ला अधिकृत करा.
- संघटना: तुमची GitHub संघटना निवडा.
- Repository: तुमचे स्थिर वेब अॅप असलेले repository निवडा.
- शाखा: तुम्हाला ज्या शाखेतून डिप्लॉय करायचे आहे ती निवडा.

- #### बिल्ड तपशील:
- बिल्ड प्रीसेट्स: तुमचे अॅप ज्या फ्रेमवर्कमध्ये तयार केले आहे ते निवडा (उदा., React, Angular, Vue इ.).
- अॅपचे स्थान: तुमच्या अॅपचा कोड असलेले फोल्डर निर्दिष्ट करा (उदा., / ते रूटमध्ये असल्यास).
- API चे स्थान: तुमच्याकडे API असल्यास, त्याचे स्थान निर्दिष्ट करा (पर्यायी).
- आउटपुटचे स्थान: बिल्ड आउटपुट तयार होणारे फोल्डर निर्दिष्ट करा (उदा., build किंवा dist).

4. पुनरावलोकन करून तयार करा
तुमच्या सेटिंग्जचे पुनरावलोकन करा आणि “Create” वर क्लिक करा. Azure आवश्यक संसाधने सेट अप करेल आणि तुमच्या repository मध्ये GitHub Actions workflow तयार करेल.

5. GitHub Actions Workflow
Azure तुमच्या repository मध्ये GitHub Actions workflow फाइल आपोआप तयार करेल (.github/workflows/azure-static-web-apps-<name>.yml). हा workflow बिल्ड आणि डिप्लॉयमेंट प्रक्रिया हाताळेल.

6. डिप्लॉयमेंटचे निरीक्षण करा
तुमच्या GitHub repository मधील “Actions” टॅबवर जा.
तुम्हाला एक workflow चालू असल्याचे दिसेल. हा workflow तुमचे स्थिर वेब अॅप बिल्ड करून Azure वर डिप्लॉय करेल.
workflow पूर्ण झाल्यावर, दिलेल्या Azure URL वर तुमचे अॅप उपलब्ध होईल.

### उदाहरण workflow फाइल

GitHub Actions workflow फाइल कशी दिसू शकते याचे उदाहरण येथे आहे:
नाव: Azure Static Web Apps CI/CD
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

### अतिरिक्त संसाधने
- [Azure Static Web Apps दस्तऐवज](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions दस्तऐवज](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->