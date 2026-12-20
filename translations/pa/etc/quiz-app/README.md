# ਕਵਿਜ਼

ਇਹ ਕਵਿਜ਼ https://aka.ms/ai-beginners

## ਅਨੁਵਾਦਿਤ ਕਵਿਜ਼ਾਂ ਦਾ ਸੈੱਟ ਜੋੜਨਾ

ਕਵਿਜ਼ ਦਾ ਅਨੁਵਾਦ ਜੋੜਨ ਲਈ, ਇਸ ਵਿੱਚ ਮੇਲ ਖਾਂਦੇ ਕਵਿਜ਼ ਢਾਂਚੇ ਬਣਾਓ `assets/translations` ਫੋਲਡਰਾਂ ਵਿੱਚ। ਮੂਲ ਕਵਿਜ਼ ਇੱਥੇ ਹਨ `assets/translations/en`. ਕਵਿਜ਼ਾਂ ਨੂੰ ਪਾਠਾਂ ਅਨੁਸਾਰ ਕਈ ਸਮੂਹਾਂ ਵਿੱਚ ਵੰਡਿਆ ਗਿਆ ਹੈ। ਨੰਬਰਾਂ ਨੂੰ ਸਹੀ ਕਵਿਜ਼ ਭਾਗ ਨਾਲ ਮਿਲਾਉਣਾ ਯਕੀਨੀ ਬਣਾਓ। ਇਸ ਪਾਠਕ੍ਰਮ ਵਿੱਚ 48 ਕਵਿਜ਼ ਹਨ: 24 ਪਾਠਾਂ ਵਿੱਚੋਂ ਹਰ ਇੱਕ ਲਈ ਪਾਠ ਤੋਂ ਪਹਿਲਾਂ ਅਤੇ ਪਾਠ ਤੋਂ ਬਾਅਦ ਇੱਕ-ਇੱਕ ਕਵਿਜ਼।

ਅਨੁਵਾਦਾਂ ਨੂੰ ਸੰਪਾਦਿਤ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਅਨੁਵਾਦ ਫੋਲਡਰ ਵਿੱਚ index.js ਫਾਈਲ ਸੰਪਾਦਿਤ ਕਰੋ ਤਾਂ ਜੋ ਇੱਥੇ ਦਿੱਤੇ ਨਿਯਮਾਂ ਅਨੁਸਾਰ ਸਾਰੀਆਂ ਫਾਈਲਾਂ ਇੰਪੋਰਟ ਹੋਣ `en`.

ਇਸ ਵਿੱਚ `index.js` ਫਾਈਲ ਸੰਪਾਦਿਤ ਕਰੋ `assets/translations` ਨਵੀਆਂ ਅਨੁਵਾਦਿਤ ਫਾਈਲਾਂ ਇੰਪੋਰਟ ਕਰਨ ਲਈ।

ਫਿਰ, ਇਸ ਐਪ ਵਿੱਚ `App.vue` ਡ੍ਰੌਪਡਾਊਨ ਸੰਪਾਦਿਤ ਕਰਕੇ ਆਪਣੀ ਭਾਸ਼ਾ ਜੋੜੋ। ਸਥਾਨਕੀਕ੍ਰਿਤ ਸੰਖੇਪ ਰੂਪ ਨੂੰ ਆਪਣੀ ਭਾਸ਼ਾ ਦੇ ਫੋਲਡਰ ਦੇ ਨਾਮ ਨਾਲ ਮਿਲਾਓ।

ਅੰਤ ਵਿੱਚ, ਅਨੁਵਾਦਿਤ ਪਾਠਾਂ ਵਿੱਚ ਕਵਿਜ਼ਾਂ ਦੇ ਸਾਰੇ ਲਿੰਕ, ਜੇ ਮੌਜੂਦ ਹੋਣ, ਸੰਪਾਦਿਤ ਕਰੋ ਤਾਂ ਜੋ ਇਸ ਸਥਾਨਕੀਕਰਨ ਨੂੰ ਇੱਕ ਕਵੈਰੀ ਪੈਰਾਮੀਟਰ ਵਜੋਂ ਸ਼ਾਮਲ ਕੀਤਾ ਜਾ ਸਕੇ: `?loc=fr` ਉਦਾਹਰਨ ਲਈ।

## ਪ੍ਰੋਜੈਕਟ ਸੈੱਟਅੱਪ

Node.js 24 LTS ਵਰਤੋ। ਐਪ Vue 3 ਅਤੇ Vite ਵਰਤਦੀ ਹੈ। ਕਵਿਜ਼ ਦਾ ਟੈਕਸਟ
ਮੌਜੂਦਾ ਅਨੁਵਾਦ ਫਾਈਲਾਂ ਵਿੱਚ ਹੀ ਰਹਿੰਦਾ ਹੈ; ਇਨ੍ਹਾਂ ਫਾਈਲਾਂ ਨੂੰ ਚੁਣਨ ਲਈ Vue I18n ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

```
npm ci
```

### ਵਿਕਾਸ ਲਈ ਕੰਪਾਇਲ ਕਰਦਾ ਹੈ ਅਤੇ ਤਬਦੀਲੀਆਂ ਆਪਣੇ ਆਪ ਮੁੜ ਲੋਡ ਕਰਦਾ ਹੈ

```
npm run serve
```

### ਉਤਪਾਦਨ ਲਈ ਕੰਪਾਇਲ ਕਰਦਾ ਹੈ ਅਤੇ ਛੋਟਾ ਕਰਦਾ ਹੈ

```
npm run build
```

### ਕੋਡ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ

```
npm run lint
```

ਉਪਲਬਧ ਸੁਧਾਰ ਲਾਗੂ ਕਰਨ ਲਈ, ਚਲਾਓ `npm run lint -- --fix`.

### ਉਤਪਾਦਨ ਐਪ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ

```
npx playwright install chromium
npm run build
npm test
```

ਬ੍ਰਾਊਜ਼ਰ ਟੈਸਟਾਂ ਵਿੱਚ ਕਵਿਜ਼ ਨੈਵੀਗੇਸ਼ਨ, ਸਕੋਰਿੰਗ, ਭਾਸ਼ਾ ਚੋਣ ਅਤੇ
ਅਸਮਰਥਿਤ ਭਾਸ਼ਾ ਪੈਰਾਮੀਟਰ ਸ਼ਾਮਲ ਹਨ। ਚਲਾਓ `npm audit --audit-level=low` ਜਾਂਚ ਕਰਨ ਲਈ
ਰਨਟਾਈਮ ਅਤੇ ਵਿਕਾਸ ਦੀਆਂ ਦੋਵੇਂ ਨਿਰਭਰਤਾਵਾਂ ਵਿੱਚ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਕਮਜ਼ੋਰੀਆਂ ਹਨ ਜਾਂ ਨਹੀਂ।

### ਸੰਰਚਨਾ ਨੂੰ ਆਪਣੀ ਲੋੜ ਅਨੁਸਾਰ ਢਾਲੋ

ਵੇਖੋ [Vite ਸੰਰਚਨਾ ਹਵਾਲਾ](https://vite.dev/config/).

ਸ਼੍ਰੇਯ: ਇਸ ਕਵਿਜ਼ ਐਪ ਦੇ ਮੂਲ ਸੰਸਕਰਣ ਲਈ ਧੰਨਵਾਦ: https://github.com/arpan45/simple-quiz-vue

## Azure ਉੱਤੇ ਡਿਪਲੌਇ ਕਰਨਾ

ਸ਼ੁਰੂਆਤ ਕਰਨ ਵਿੱਚ ਮਦਦ ਲਈ ਕਦਮ-ਦਰ-ਕਦਮ ਗਾਈਡ:

1. GitHub ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਫੋਰਕ ਬਣਾਓ
ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡਾ ਸਥਿਰ ਵੈੱਬ ਐਪ ਕੋਡ ਤੁਹਾਡੀ GitHub ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਹੈ। ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਫੋਰਕ ਬਣਾਓ।

2. Azure Static Web App ਬਣਾਓ
- ਇੱਕ Azure ਖਾਤਾ ਬਣਾਓ ਅਤੇ [Azure ਖਾਤਾ](http://azure.microsoft.com)
- ਜਾਓ [Azure ਪੋਰਟਲ](https://portal.azure.com) 
- “Create a resource” ਉੱਤੇ ਕਲਿੱਕ ਕਰੋ ਅਤੇ “Static Web App” ਖੋਜੋ।
- “Create” ਉੱਤੇ ਕਲਿੱਕ ਕਰੋ।

3. Static Web App ਸੰਰਚਿਤ ਕਰੋ
- ਮੂਲ ਸੈਟਿੰਗਾਂ: ਗਾਹਕੀ: ਆਪਣੀ Azure ਗਾਹਕੀ ਚੁਣੋ।
- ਸਰੋਤ ਸਮੂਹ: ਨਵਾਂ ਸਰੋਤ ਸਮੂਹ ਬਣਾਓ ਜਾਂ ਮੌਜੂਦਾ ਸਮੂਹ ਵਰਤੋ।
- ਨਾਮ: ਆਪਣੀ ਸਥਿਰ ਵੈੱਬ ਐਪ ਲਈ ਇੱਕ ਨਾਮ ਦਿਓ।
- ਖੇਤਰ: ਆਪਣੇ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਸਭ ਤੋਂ ਨੇੜਲਾ ਖੇਤਰ ਚੁਣੋ।

- #### ਡਿਪਲੌਇਮੈਂਟ ਵੇਰਵੇ:
- ਸਰੋਤ: “GitHub” ਚੁਣੋ।
- GitHub ਖਾਤਾ: Azure ਨੂੰ ਆਪਣੇ GitHub ਖਾਤੇ ਤੱਕ ਪਹੁੰਚ ਦੀ ਇਜਾਜ਼ਤ ਦਿਓ।
- ਸੰਗਠਨ: ਆਪਣਾ GitHub ਸੰਗਠਨ ਚੁਣੋ।
- ਰਿਪੋਜ਼ਟਰੀ: ਉਹ ਰਿਪੋਜ਼ਟਰੀ ਚੁਣੋ ਜਿਸ ਵਿੱਚ ਤੁਹਾਡੀ ਸਥਿਰ ਵੈੱਬ ਐਪ ਹੈ।
- ਬ੍ਰਾਂਚ: ਉਹ ਬ੍ਰਾਂਚ ਚੁਣੋ ਜਿਸ ਤੋਂ ਤੁਸੀਂ ਡਿਪਲੌਇ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ।

- #### ਬਿਲਡ ਵੇਰਵੇ:
- ਬਿਲਡ ਪ੍ਰੀਸੈੱਟ: ਉਹ ਫਰੇਮਵਰਕ ਚੁਣੋ ਜਿਸ ਨਾਲ ਤੁਹਾਡੀ ਐਪ ਬਣਾਈ ਗਈ ਹੈ (ਜਿਵੇਂ React, Angular, Vue ਆਦਿ।).
- ਐਪ ਟਿਕਾਣਾ: ਉਹ ਫੋਲਡਰ ਦੱਸੋ ਜਿਸ ਵਿੱਚ ਤੁਹਾਡਾ ਐਪ ਕੋਡ ਹੈ (ਜਿਵੇਂ / ਜੇ ਇਹ ਰੂਟ ਵਿੱਚ ਹੈ).
- API ਟਿਕਾਣਾ: ਜੇ ਤੁਹਾਡੇ ਕੋਲ API ਹੈ, ਤਾਂ ਉਸਦਾ ਟਿਕਾਣਾ ਦੱਸੋ (ਵਿਕਲਪਿਕ).
- ਆਉਟਪੁੱਟ ਟਿਕਾਣਾ: ਉਹ ਫੋਲਡਰ ਦੱਸੋ ਜਿੱਥੇ ਬਿਲਡ ਆਉਟਪੁੱਟ ਬਣਦੀ ਹੈ (ਜਿਵੇਂ build ਜਾਂ dist).

4. ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਬਣਾਓ
ਆਪਣੀਆਂ ਸੈਟਿੰਗਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ “Create” ਉੱਤੇ ਕਲਿੱਕ ਕਰੋ। Azure ਲੋੜੀਂਦੇ ਸਰੋਤ ਸੈੱਟਅੱਪ ਕਰੇਗਾ ਅਤੇ ਤੁਹਾਡੀ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ GitHub Actions ਵਰਕਫਲੋ ਬਣਾਏਗਾ।

5. GitHub Actions ਵਰਕਫਲੋ
Azure ਤੁਹਾਡੀ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਆਪਣੇ ਆਪ ਇੱਕ GitHub Actions ਵਰਕਫਲੋ ਫਾਈਲ ਬਣਾਏਗਾ (.github/workflows/azure-static-web-apps-<name>.yml). ਇਹ ਵਰਕਫਲੋ ਬਿਲਡ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਪ੍ਰਕਿਰਿਆ ਸੰਭਾਲੇਗਾ।

6. ਡਿਪਲੌਇਮੈਂਟ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ
ਆਪਣੀ GitHub ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ “Actions” ਟੈਬ ਉੱਤੇ ਜਾਓ।
ਤੁਹਾਨੂੰ ਇੱਕ ਵਰਕਫਲੋ ਚੱਲਦਾ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ। ਇਹ ਵਰਕਫਲੋ ਤੁਹਾਡੀ ਸਥਿਰ ਵੈੱਬ ਐਪ ਨੂੰ ਬਿਲਡ ਕਰਕੇ Azure ਉੱਤੇ ਡਿਪਲੌਇ ਕਰੇਗਾ।
ਵਰਕਫਲੋ ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਤੁਹਾਡੀ ਐਪ ਦਿੱਤੇ ਗਏ Azure URL ਉੱਤੇ ਲਾਈਵ ਹੋ ਜਾਵੇਗੀ।

### ਵਰਕਫਲੋ ਫਾਈਲ ਦੀ ਉਦਾਹਰਨ

GitHub Actions ਵਰਕਫਲੋ ਫਾਈਲ ਕੁਝ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦੇ ਸਕਦੀ ਹੈ:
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

### ਹੋਰ ਸਰੋਤ
- [Azure Static Web Apps ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions ਦਸਤਾਵੇਜ਼](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->