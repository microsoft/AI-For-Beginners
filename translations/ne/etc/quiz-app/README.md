# प्रश्नोत्तरीहरू

यी प्रश्नोत्तरीहरू AI पाठ्यक्रमका व्याख्यानअघिका र व्याख्यानपछिका प्रश्नोत्तरीहरू हुन्, जुन यहाँ उपलब्ध छन् https://aka.ms/ai-beginners

## अनुवादित प्रश्नोत्तरी सेट थप्ने

अनुवादित प्रश्नोत्तरी थप्न, यहाँका `assets/translations` फोल्डरहरूमा मेल खाने प्रश्नोत्तरी संरचनाहरू बनाउनुहोस्। मूल प्रश्नोत्तरीहरू यहाँ छन् `assets/translations/en`। प्रश्नोत्तरीहरू पाठअनुसार विभिन्न समूहमा विभाजित छन्। सही प्रश्नोत्तरी खण्डसँग सङ्ख्या मिलेको छ भनी सुनिश्चित गर्नुहोस्। यस पाठ्यक्रममा जम्मा ४० वटा प्रश्नोत्तरी छन्, जसको गणना ० बाट सुरु हुन्छ।

अनुवादहरू सम्पादन गरेपछि, अनुवाद फोल्डरमा रहेको index.js फाइल सम्पादन गरी यहाँका परम्पराअनुसार सबै फाइलहरू आयात गर्नुहोस् `en`.

यहाँको `index.js` फाइल सम्पादन गरी `assets/translations` नयाँ अनुवादित फाइलहरू आयात गर्नुहोस्।

त्यसपछि, `App.vue` यस एपमा रहेको ड्रपडाउन सम्पादन गरी आफ्नो भाषा थप्नुहोस्। स्थानीयकृत संक्षिप्त रूपलाई आफ्नो भाषाको फोल्डरको नामसँग मिलाउनुहोस्।

अन्त्यमा, अनुवादित पाठहरूमा भएका सबै प्रश्नोत्तरी लिङ्कहरूमा यो स्थानीयकरणलाई क्वेरी प्यारामिटरका रूपमा समावेश गर्न सम्पादन गर्नुहोस्: `?loc=fr` उदाहरणका लागि।

## परियोजना सेटअप

Node.js 24 LTS प्रयोग गर्नुहोस्। यो एप Vue 3 र Vite प्रयोग गर्छ। प्रश्नोत्तरीको पाठ
पहिलेदेखि रहेका अनुवाद फाइलहरूमा नै राखिन्छ; यी फाइलहरू चयन गर्न Vue I18n आवश्यक पर्दैन।

```
npm ci
```

### विकासका लागि कम्पाइल गर्छ र परिवर्तनहरू तुरुन्तै पुनः लोड गर्छ

```
npm run serve
```

### उत्पादनका लागि कम्पाइल गर्छ र मिनिफाइ गर्छ

```
npm run build
```

### कोड जाँच गर्छ

```
npm run lint
```

उपलब्ध सुधारहरू लागू गर्न, यो चलाउनुहोस् `npm run lint -- --fix`.

### उत्पादन एपको परीक्षण गर्छ

```
npx playwright install chromium
npm run build
npm test
```

ब्राउजर परीक्षणहरूले प्रश्नोत्तरी नेभिगेसन, अङ्क गणना, भाषा चयन र
असमर्थित भाषा प्यारामिटरहरू जाँच्छन्। चलाउनुहोस् `npm audit --audit-level=low` जाँच गर्न
रनटाइम र विकास दुवै निर्भरतामा ज्ञात सुरक्षा कमजोरीहरू छन् कि छैनन्।

### कन्फिगरेसन आफूअनुसार अनुकूलन गर्नुहोस्

हेर्नुहोस् [Vite कन्फिगरेसन सन्दर्भ](https://vite.dev/config/).

श्रेय: यस प्रश्नोत्तरी एपको मूल संस्करणका लागि धन्यवाद: https://github.com/arpan45/simple-quiz-vue

## Azure मा डिप्लोय गर्ने

सुरु गर्न मद्दत गर्ने चरणबद्ध मार्गदर्शिका यहाँ छ:

1. GitHub Repository फोर्क गर्नुहोस्
तपाईंको स्थिर वेब एपको कोड GitHub repository मा छ भनी सुनिश्चित गर्नुहोस्। यो repository फोर्क गर्नुहोस्।

2. Azure Static Web App सिर्जना गर्नुहोस्
- सिर्जना गर्नुहोस् र [Azure खाता](http://azure.microsoft.com)
- जानुहोस् [Azure पोर्टल](https://portal.azure.com) 
- “Create a resource” मा क्लिक गरी “Static Web App” खोज्नुहोस्।
- “Create” मा क्लिक गर्नुहोस्।

3. Static Web App कन्फिगर गर्नुहोस्
- आधारभूत विवरण: सदस्यता: आफ्नो Azure सदस्यता चयन गर्नुहोस्।
- स्रोत समूह: नयाँ स्रोत समूह बनाउनुहोस् वा पहिलेदेखि रहेको एउटा प्रयोग गर्नुहोस्।
- नाम: आफ्नो स्थिर वेब एपका लागि नाम दिनुहोस्।
- क्षेत्र: आफ्ना प्रयोगकर्ताहरूको सबैभन्दा नजिकको क्षेत्र छान्नुहोस्।

- #### डिप्लोयमेन्ट विवरण:
- स्रोत: “GitHub” चयन गर्नुहोस्।
- GitHub खाता: आफ्नो GitHub खातामा पहुँच दिन Azure लाई अनुमति दिनुहोस्।
- सङ्गठन: आफ्नो GitHub सङ्गठन चयन गर्नुहोस्।
- Repository: आफ्नो स्थिर वेब एप भएको repository छान्नुहोस्।
- शाखा: डिप्लोय गर्न चाहेको शाखा चयन गर्नुहोस्।

- #### बिल्ड विवरण:
- बिल्ड प्रिसेटहरू: तपाईंको एप बनाइएको फ्रेमवर्क छान्नुहोस् (जस्तै, React, Angular, Vue आदि।).
- एप स्थान: तपाईंको एपको कोड भएको फोल्डर निर्दिष्ट गर्नुहोस् (जस्तै, / यदि यो मूल फोल्डरमा छ भने).
- API स्थान: तपाईंसँग API छ भने, यसको स्थान निर्दिष्ट गर्नुहोस् (ऐच्छिक).
- आउटपुट स्थान: बिल्ड आउटपुट तयार हुने फोल्डर निर्दिष्ट गर्नुहोस् (जस्तै, build वा dist).

4. समीक्षा गरेर सिर्जना गर्नुहोस्
आफ्ना सेटिङहरू समीक्षा गरी “Create” मा क्लिक गर्नुहोस्। Azure ले आवश्यक स्रोतहरू सेटअप गर्नेछ र तपाईंको repository मा GitHub Actions workflow सिर्जना गर्नेछ।

5. GitHub Actions Workflow
Azure ले तपाईंको repository मा स्वचालित रूपमा GitHub Actions workflow फाइल सिर्जना गर्नेछ (.github/workflows/azure-static-web-apps-<name>.yml)। यो workflow ले बिल्ड र डिप्लोयमेन्ट प्रक्रिया सम्हाल्नेछ।

6. डिप्लोयमेन्टको निगरानी गर्नुहोस्
आफ्नो GitHub repository को “Actions” ट्याबमा जानुहोस्।
तपाईंले चलिरहेको workflow देख्नुपर्छ। यो workflow ले तपाईंको स्थिर वेब एप बिल्ड गरी Azure मा डिप्लोय गर्नेछ।
workflow पूरा भएपछि, तपाईंको एप प्रदान गरिएको Azure URL मा उपलब्ध हुनेछ।

### Workflow फाइलको उदाहरण

GitHub Actions workflow फाइलको उदाहरण यस्तो देखिन सक्छ:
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

### थप स्रोतहरू
- [Azure Static Web Apps कागजात](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions कागजात](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->